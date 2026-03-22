import bpy.props
import subprocess
import shlex
import shutil
import os
from pathlib import Path
from bpy.props import StringProperty
from bpy.types import PropertyGroup, Operator, Panel

from .level_export import LevelExporter
from .azp import AzpInputFile, create_azp_archive

from .readers.places import (
    SCENE762_OT_import_places,
    menu_func_import as places_menu_func,
)

bl_info = {
    "name": "7.62 Hard Life Sector Tools",
    "author": "",
    "version": (1, 0, 0),
    "blender": (5, 0, 0),
    "location": "View3D > Tool",
    "description": "Export maps for 7.62 Hard Life",
    "category": "Import-Export",
}


class SCENE762_Properties(PropertyGroup):
    output_dir: StringProperty(
        name="Output Directory",
        description="Directory to write exported level files",
        subtype="DIR_PATH",
    )
    map_name: StringProperty(
        name="Sector Name",
        description="Name of the map being exported",
        default="untitled",
    )
    engine_binary: StringProperty(
        name="Engine Bin",
        description="Path to the game engine executable",
        subtype="FILE_PATH",
    )
    additional_build_args: StringProperty(
        name="Build Args",
        description="Extra arguments to use during build, e.g.: 'wine %command%'",
        default="",
    )
    post_package_script: StringProperty(
        name="Post-Package Script",
        description="Script to execute after the packaging is finished",
        subtype="FILE_PATH",
    )


class SCENE762_OT_export(Operator):
    bl_idname = "scene762.export"
    bl_label = "Export Sector Data"
    bl_description = "Export the current scene as a 7.62 Hard Life level"

    def execute(self, context):
        props = context.scene.scene762_props

        if not props.output_dir:
            self.report({"ERROR"}, "Output directory is not set")
            return {"CANCELLED"}

        level_name = props.map_name
        outdir = Path(props.output_dir) / "export"

        try:
            exporter = LevelExporter(outdir, level_name)
            exporter.export()
        except Exception as e:
            self.report({"ERROR"}, str(e))
            return {"CANCELLED"}

        self.report({"INFO"}, f"Level exported to {outdir}")
        return {"FINISHED"}


class SCENE762_OT_build(Operator):
    bl_idname = "scene762.build"
    bl_label = "Run Build"
    bl_description = "Run the engine with configured arguments"

    _timer = None
    _process = None

    def execute(self, context):
        props = context.scene.scene762_props

        if not props.output_dir:
            self.report({"ERROR"}, "Output directory is not set")
            return {"CANCELLED"}

        if not props.engine_binary:
            self.report({"ERROR"}, "Engine binary is not set")
            return {"CANCELLED"}

        basedir = Path(props.output_dir)

        engine_dir = str(Path(props.engine_binary).parent)

        def make_and_sanitize_path(p):
            p.mkdir(exist_ok=True)
            p = str(p)
            if p.startswith(engine_dir):
                p = p[len(engine_dir) + 1 :]
            p = p.replace("/", "\\")
            if p[-1] != "\\":
                p += "\\"
            return p

        indir = make_and_sanitize_path(basedir / "export")
        outdir = make_and_sanitize_path(basedir / "tmp")

        command = f"\"{props.engine_binary}\" -levelbuild '{indir}' '{outdir}'"

        if props.additional_build_args and len(props.additional_build_args) > 0:
            if "%command%" not in props.additional_build_args:
                self.report(
                    {"ERROR"}, "Additional build arguments must contain %command%"
                )
                return {"CANCELLED"}

            command = props.additional_build_args.replace("%command%", command)

        args = shlex.split(command)
        try:
            self._process = subprocess.Popen(args)
        except Exception as e:
            self.report({"ERROR"}, str(e))
            return {"CANCELLED"}

        wm = context.window_manager
        self._timer = wm.event_timer_add(0.5, window=context.window)
        wm.modal_handler_add(self)

        self.report({"INFO"}, f"Started: '{command}'")
        return {"RUNNING_MODAL"}

    def modal(self, context, event):
        if event.type == "TIMER":
            if self._process.poll() is not None:
                rc = self._process.returncode
                context.window_manager.event_timer_remove(self._timer)
                if rc != 0:
                    self.report({"ERROR"}, f"Process exited with code {rc}")
                else:
                    self.report({"INFO"}, "Process finished successfully")
                return {"FINISHED"}
        return {"PASS_THROUGH"}


class SCENE762_OT_package(Operator):
    bl_idname = "scene762.package"
    bl_label = "Package Sector"
    bl_description = "Compress output files into an AZP archive"

    def execute(self, context):
        props = context.scene.scene762_props

        if not props.output_dir:
            self.report({"ERROR"}, "Output directory is not set")
            return {"CANCELLED"}

        basedir = Path(props.output_dir)
        outdir = basedir / "tmp"
        if not outdir.exists():
            self.report({"ERROR"}, "Output directory does not exist")
            return {"CANCELLED"}

        builddir = basedir / "build"
        builddir.mkdir(exist_ok=True)

        level_name = props.map_name
        archive_path = builddir / f"{level_name}.azp"

        shutil.copy(outdir / "MeshBase.dat", builddir / f"{level_name}_geom.mesh")
        shutil.copy(
            outdir / "PhysicsGeom" / "MeshBase.dat",
            builddir / f"{level_name}_phys.mesh",
        )

        # Overwrite the engine-built (placeholder) with our ready-to-go marks, goes into azp
        shutil.copy(basedir / "export" / "marks.cp.export", outdir / "MARKS.CP")

        input_files = []
        for filepath in sorted(outdir.rglob("**/*")):
            if filepath.is_file():
                name = filepath.relative_to(outdir)
                name = str(name).replace("/", "\\").upper()
                input_files.append(AzpInputFile(source=filepath, name=name))

        if not input_files:
            self.report({"ERROR"}, "No files found in output directory")
            return {"CANCELLED"}

        try:
            create_azp_archive(archive_path, input_files)
        except Exception as e:
            self.report({"ERROR"}, str(e))
            return {"CANCELLED"}

        # Copy over files from export that skip the level build process
        files_to_copy = [(f"{level_name}.ini.places", f"{level_name}.ini.places")]
        for i, o in files_to_copy:
            shutil.copy(basedir / "export" / i, basedir / "build" / o)

        if props.post_package_script and len(props.post_package_script) > 0:
            subprocess.run([props.post_package_script, str(builddir), level_name])

        self.report({"INFO"}, f"Packaged {len(input_files)} files to {archive_path}")
        return {"FINISHED"}


class SCENE762_OT_settings(Operator):
    bl_idname = "scene762.settings"
    bl_label = "Settings"
    bl_description = "Configure exporter settings"

    def invoke(self, context, event):
        return context.window_manager.invoke_props_dialog(self)

    def draw(self, context):
        props = context.scene.scene762_props
        layout = self.layout

        layout.prop(props, "engine_binary")
        layout.prop(props, "additional_build_args")
        layout.prop(props, "post_package_script")

    def execute(self, context):
        return {"FINISHED"}


class SCENE762_PT_main(Panel):
    bl_label = "7.62 Sector Tools"
    bl_idname = "SCENE762_PT_main"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "Tool"

    def draw(self, context):
        layout = self.layout
        props = context.scene.scene762_props

        layout.prop(props, "output_dir")
        layout.prop(props, "map_name")
        layout.separator()
        layout.operator("scene762.export")
        layout.operator("scene762.build")
        layout.operator("scene762.package")
        layout.separator()
        layout.operator("scene762.settings", icon="PREFERENCES")


classes = (
    SCENE762_Properties,
    SCENE762_OT_export,
    SCENE762_OT_build,
    SCENE762_OT_package,
    SCENE762_OT_settings,
    SCENE762_PT_main,
    SCENE762_OT_import_places,
)


def register():
    for cls in classes:
        bpy.utils.register_class(cls)
    bpy.types.Scene.scene762_props = bpy.props.PointerProperty(type=SCENE762_Properties)
    bpy.types.TOPBAR_MT_file_import.append(places_menu_func)


def unregister():
    bpy.types.TOPBAR_MT_file_import.remove(places_menu_func)
    del bpy.types.Scene.scene762_props
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)


if __name__ == "__main__":
    register()
