from ..constants import LIGHT_TYPE_MAP, LIGHT_COLOR_SCALE


def generate_torch_ini(light_objs, filepath):
    # TODO
    with open(filepath, "w") as fd:
        fd.write("ALIF 2\n")
        fd.write(f"Count {len(light_objs)}\n")

        for obj in light_objs:
            light = obj.data
            light_type = LIGHT_TYPE_MAP.get(light.type)
            if light_type is None:
                raise ValueError(f"Unsupported light type {light.type}, {light.name}")

            pos = obj.matrix_world.translation
            light_range = light.shadow_soft_size
            r = light.color.r * LIGHT_COLOR_SCALE
            g = light.color.g * LIGHT_COLOR_SCALE
            b = light.color.b * LIGHT_COLOR_SCALE
            intensity = light.energy
            fd.write(
                f"{light_type} {pos.x} {pos.z} {pos.y} Range {light_range} Color {r} {g} {b} Intensity {intensity}\n"
            )
