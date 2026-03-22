import bpy
import struct
import bmesh
from mathutils import Vector


def generate_marks_output(filepath, object_name="NAVMESH", old_format=False):
    obj = bpy.data.objects.get(object_name)
    if obj is None:
        raise ValueError(f"Error: Object '{object_name}' not found in scene.")

    if obj.type != "MESH":
        raise ValueError(f"Error: Object '{object_name}' is not a mesh.")

    depsgraph = bpy.context.evaluated_depsgraph_get()
    eval_obj = obj.evaluated_get(depsgraph)
    mesh = eval_obj.to_mesh()

    world_matrix = obj.matrix_world
    normal_matrix = world_matrix.to_3x3().inverted_safe().transposed()

    bm = bmesh.new()
    bm.from_mesh(mesh)
    eval_obj.to_mesh_clear()

    bmesh.ops.triangulate(bm, faces=bm.faces[:])
    bm.verts.ensure_lookup_table()
    bm.edges.ensure_lookup_table()

    vert_count = len(bm.verts)

    vert_cos = []
    vert_normals = []
    vert_index_map = {}
    for i, v in enumerate(bm.verts):
        vert_index_map[v.index] = i
        vert_cos.append(v.co.copy())
        vert_normals.append(v.normal.copy())

    edge_links = {}
    for edge in bm.edges:
        v0 = vert_index_map[edge.verts[0].index]
        v1 = vert_index_map[edge.verts[1].index]
        edge_links.setdefault(v0, []).append(v1)
        edge_links.setdefault(v1, []).append(v0)

    bm.free()

    data = bytearray()

    # Header: magic + version string (7 bytes total)
    data += b"ACPF"
    data += b" 2 "

    # CPStdSize (-1.0 for old format, 0.5 for new)
    cp_std_size = -1.0 if old_format else 0.5
    data += struct.pack("<f", cp_std_size)

    # Control point count
    data += struct.pack("<I", vert_count)

    # Write control points
    for i in range(vert_count):
        co = world_matrix @ vert_cos[i]
        normal = vert_normals[i]
        norm1 = (normal_matrix @ normal).normalized()

        # Offset by 0.2 since the engine adds 0.2
        data += struct.pack("<fff", co.x, co.z - 0.2, co.y)
        data += struct.pack("<fff", norm1.x, norm1.y, norm1.z)
        data += struct.pack("<fff", norm1.x, norm1.y, norm1.z)
        data += struct.pack("<f", 0.0)
        data += struct.pack("<i", -1)
        data += struct.pack("<BBBB", 1, 0, 1, 0)

    # Write edges
    edge_sources = sorted(edge_links.keys())
    data += struct.pack("<I", len(edge_sources))

    for src_idx in edge_sources:
        targets = edge_links[src_idx]
        if old_format:
            data += struct.pack("<H", src_idx)
            data += struct.pack("<H", len(targets))
        else:
            data += struct.pack("<I", src_idx)
            data += struct.pack("<I", len(targets))

        for tgt_idx in targets:
            if old_format:
                data += struct.pack("<H", tgt_idx)
                data += struct.pack("<B", 0)
                data += struct.pack("<H", 0)
                data += struct.pack("<B", 0)
            else:
                data += struct.pack("<I", tgt_idx)
                data += struct.pack("<I", 0)
                data += struct.pack("<B", 0)

    with open(filepath, "wb") as f:
        f.write(data)

    print(f"Exported {vert_count} vertices, {len(edge_sources)} edges to {filepath}")
