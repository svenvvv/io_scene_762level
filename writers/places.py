import re

from mathutils import Vector

from ..constants import (
    PLACE_TYPES,
    NAMED_PLACES,
    NO_LOOKAT_PLACES,
    DEFAULT_PLACE_RADIUS,
)
from ..utils import sanitize_name, find_matching_prefix


def _get_place_radius_from_empty(obj):
    if obj.empty_display_type == "CIRCLE":
        return obj.empty_display_size
    return DEFAULT_PLACE_RADIUS


def _get_place_look_at_from_empty(obj):
    if obj.empty_display_type == "SINGLE_ARROW":
        return obj.matrix_world @ Vector((0, 0, -obj.empty_display_size))
    return None


def _get_place_info_from_object(obj):
    if obj.type != "EMPTY":
        raise ValueError(f"Expected empty for place info, {obj.name}")

    prefix = find_matching_prefix(obj.name, PLACE_TYPES)
    if prefix is None:
        raise ValueError(f"Failed to decode place type from name {obj.name}")
    place_type = PLACE_TYPES[prefix]

    if place_type in NAMED_PLACES:
        objname = sanitize_name(obj.name[len(place_type) :])
        # Remove numbering, if present
        if re.match(r".*\.\d+$", objname):
            objname = objname[: objname.rfind(".")]
        name = f'{place_type} "{objname}"'
    else:
        name = place_type

    look_at_pos = None
    if place_type not in NO_LOOKAT_PLACES:
        look_at_pos = _get_place_look_at_from_empty(obj)

    return (name, _get_place_radius_from_empty(obj), look_at_pos)


def generate_places(empties, filepath):
    with open(filepath, "w") as fd:
        for obj in empties:
            place_type, radius, look_at_pos = _get_place_info_from_object(obj)
            pos = obj.matrix_world.to_translation()
            fd.write(f"{place_type} {pos.x} {pos.z} {pos.y}\n")
            fd.write(f"Radius {radius}\n")
            if look_at_pos is not None:
                fd.write(f"LookAt {look_at_pos.x} {look_at_pos.z} {look_at_pos.y}\n")
        fd.write("END\n")
