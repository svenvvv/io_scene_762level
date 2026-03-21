def generate_virtual_tris(meshes, filepath):
    # TODO
    with open(filepath, "w") as fd:
        for m in meshes:
            mtx = m.matrix_world

            # TODO: assumes tris, should check
            d = m.data
            for poly in d.polygons:
                if len(poly.vertices) != 3:
                    raise ValueError(f"Poly is not a triangle, obj {m.name}")

                # Calculate world coordinates
                # Mostly here for future-proofing, we currently apply all transforms
                apos = mtx @ d.vertices[poly.vertices[0]].co
                bpos = mtx @ d.vertices[poly.vertices[1]].co
                cpos = mtx @ d.vertices[poly.vertices[2]].co

                fd.write("GROUND")
                fd.write(f" {apos.x} {apos.z} {apos.y}")
                fd.write(f" {bpos.x} {bpos.z} {bpos.y}")
                fd.write(f" {cpos.x} {cpos.z} {cpos.y}")
                fd.write("\n")
        fd.write("END\n")
