def generate_index(objects, filepath):
    with open(filepath, "w") as fd:
        fd.write("Version 3\n")
        fd.write(f"{len(objects)}\n")
        for obj in objects:
            fd.write(f'{obj.name}.x "{obj.name.replace('.', '')}" coord=0.0 0.0 0.0\n')
