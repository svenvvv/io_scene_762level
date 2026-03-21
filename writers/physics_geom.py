from pathlib import Path


def generate_physics_geom(objects, directory):
    if len(objects) == 0:
        raise ValueError("Needs at least one physicsgeom object, none given")

    Path(directory).mkdir(parents=True, exist_ok=True)

    with open(f"{directory}/index.s3p", "w") as fd:
        fd.write("Version 3\n")
        fd.write(f"{len(objects)}\n")
        for obj in objects:
            attributes = "LEVELCAMPHYS"

            fd.write(f'{attributes} ../{obj.name}.x "{obj.name}" coord=0.0 0.0 0.0\n')
