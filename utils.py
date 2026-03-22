import bpy
import re


def sanitize_name(name: str):
    return name.replace(".", "")


def find_matching_prefix(input_str: str, prefixes):
    for prefix in prefixes:
        if input_str.lower().startswith(prefix.lower()):
            return prefix
    return None


def validate_mesh(mesh):
    for material in mesh.materials:
        if material is None:
            continue
        if not material.use_nodes:
            raise NotImplementedError("Only meshes using nodes are supported")

        found_tex = False
        for node in material.node_tree.nodes:
            if node.type == "TEX_IMAGE":
                found_tex = True
                break
        if not found_tex:
            raise NotImplementedError(
                "Only meshes using image textures for color are supported"
            )


def prepare_active_mesh_for_export():
    # Only one material with one texture supported
    # TODO: texture count check
    if len(bpy.context.view_layer.objects.active.material_slots) > 1:
        bpy.ops.object.material_slot_remove_unused()

    # Engine only renders tris, convert everything to tris
    bpy.ops.object.editmode_toggle()
    bpy.ops.mesh.quads_convert_to_tris(quad_method="BEAUTY", ngon_method="BEAUTY")
    bpy.ops.object.editmode_toggle()
