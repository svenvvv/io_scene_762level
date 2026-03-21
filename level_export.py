import bpy
from pathlib import Path

import io_scene_directx.export_x as exporter
from .constants import PHYS_PREFIXES
from .utils import find_matching_prefix, validate_mesh, prepare_active_mesh_for_export
from .writers import (
    generate_grass,
    generate_index,
    generate_level_build,
    generate_lm_info,
    generate_marks,
    generate_marks_output,
    generate_physics_geom,
    generate_places,
    generate_spots,
    generate_stair_edges,
    generate_torch_ini,
    generate_virtual_tris,
)


class LevelExporter:
    def __init__(self, outdir, level_name):
        self.outdir = Path(outdir)
        self.level_name = level_name

    def export(self):
        self.outdir.mkdir(parents=True, exist_ok=True)

        generate_grass(self.outdir / "grass")
        generate_level_build(self.outdir / "LevelBuild.cfg")
        generate_lm_info(self.outdir / "lminfo")
        generate_stair_edges(self.outdir / "stairedges")
        generate_spots(self.outdir / "SPOTS")

        meshes = []
        phys_meshes = []
        nav_meshes = []
        virtual_meshes = []
        lights = []
        empties = []

        # Dump all meshes to disk as .x models
        for obj in bpy.data.objects:
            if obj.hide_render:
                print(f"Skipping {obj.name}, hidden from render")
                continue

            print(f"Exporting {obj.name}")

            was_hidden = obj.hide_get()
            # Unhide, we won't get exported meshes otherwise
            obj.hide_set(False)

            if obj.type != "MESH":
                if obj.type == "LIGHT":
                    lights.append(obj)
                elif obj.type == "EMPTY":
                    empties.append(obj)
                continue

            bpy.ops.object.select_all(action="DESELECT")
            obj.select_set(True)
            bpy.context.view_layer.objects.active = obj

            if obj.name.lower().startswith("phys"):
                phys_meshes.append(obj)
                exporter.ExportFile(str(self.outdir / f"{obj.name}.x"), apply_transforms=True)
                continue

            if obj.name.lower().startswith("virt"):
                virtual_meshes.append(obj)
                continue

            if obj.name.lower().startswith("nav") and len(nav_meshes) == 0:
                nav_meshes.append(obj)

            validate_mesh(obj.data)

            with bpy.context.temp_override(
                active_object=obj, selected_editable_objects=[obj]
            ):
                prepare_active_mesh_for_export()

                if len(bpy.context.view_layer.objects.active.material_slots) > 1:
                    raise ValueError(
                        f"Mesh {obj.name} has multiple materials, only one material per object is supported"
                    )

                exporter.ExportFile(str(self.outdir / f"{obj.name}.x"))

                if find_matching_prefix(obj.name, PHYS_PREFIXES) is not None:
                    phys_meshes.append(obj)
                else:
                    meshes.append(obj)

            # Restore hidden state to previous, let's not be annoying :)
            obj.hide_set(was_hidden)

        generate_index(meshes, self.outdir / "index.s3p")
        # Placeholder marks file just so that the engine runs the level build successfully.
        # This was an annoying format to reverse and I got stuck on the input format.
        generate_marks(nav_meshes, self.outdir / "marks.cp")
        # The ready-to-go marks format, this doesn't have to be processed by the level build
        # process. It is already in the format that the engine can read.
        generate_marks_output(self.outdir / "marks.cp.export")
        generate_virtual_tris(virtual_meshes, self.outdir / "virtualtris")
        generate_physics_geom(meshes + phys_meshes, self.outdir / "PHYSICSGEOM")
        generate_torch_ini(lights, self.outdir / "torch.ini")
        generate_places(empties, self.outdir / f"{self.level_name}.ini.places")


