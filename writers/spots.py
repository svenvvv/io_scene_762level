from pathlib import Path


def generate_spots(directory):
    Path(directory).mkdir(parents=True, exist_ok=True)
    # TODO
    with open(f"{directory}/SPOTS.DIR", "w") as fd:
        fd.write("END\n")
