import re
import bpy
from bpy.types import Operator
from bpy_extras.io_utils import ImportHelper
from bpy.props import StringProperty

PLACE_TYPES = {
    "random": "Random",
    "exit": "ExitPlace",
    "defend": "DefendPlace",
    "guard": "GuardPlace",
    "sniper": "SniperPlace",
    "commander": "CommanderPlace",
    "machinegunner": "MachinegunnerPlace",
    "place": "Place",
    "car": "CarPlace",
    "skirmish": "SkirmishPlace",
    # Aliases
    "g": "GuardPlace",
    "mg": "MachinegunnerPlace",
}


class TextReader:
    def __init__(self, filename):
        self._filename = filename
        self._data = None
        self._offset = 0

    def __enter__(self):
        with open(self._filename, "r", encoding="cp1251") as fd:
            self._data = fd.read()
        return self

    def __exit__(self, exception_type, exception_value, exception_traceback):
        return

    def _read_word(self, delimiter=None):
        while self._data[self._offset].isspace():
            self._offset += 1

        # Skip comments
        while self._data[self._offset:].startswith("//"):
            while self._data[self._offset] != "\n":
                self._offset += 1
            while self._data[self._offset] == "\n":
                self._offset += 1

        start = self._offset

        if delimiter is not None:
            if self._data[self._offset] != delimiter:
                return None
            self._offset += 1

        if delimiter is None:
            while not self._data[self._offset].isspace():
                self._offset += 1
        else:
            while self._data[self._offset] != delimiter:
                self._offset += 1
            self._offset += 1

        return self._data[start:self._offset]

    def peek_string_ex(self, delimiter=None):
        off = self._offset
        w = self._read_word(delimiter=delimiter)
        count = self._offset - off
        self._offset = off
        return w, count

    def peek_string(self, delimiter=None):
        return self.peek_string_ex(delimiter=delimiter)[0]

    def advance(self, count):
        self._offset += count
        
    def read_string(self):
        w = self._read_word()
        return w

    def read_float(self):
        w = self._read_word()
        return float(w)


def _get_object_prefix(place_type: str):
    for k, v in PLACE_TYPES.items():
        if v == place_type:
            return k
    raise ValueError(f"Unsupported place type {place_type}")


def _create_empty(name, pos, radius):
    obj = bpy.data.objects.new(name, None)
    obj.location = pos
    bpy.context.collection.objects.link(obj)
    obj.empty_display_size = radius


def import_places(filepath: str):
    with TextReader(filepath) as r:
        while True:
            place_type = r.read_string()
            if place_type.lower() == "end":
                break

            prefix = _get_object_prefix(place_type)
            if prefix is None:
                raise ValueError(f"Unsupported place type: {place_type}")

            name, count = r.peek_string_ex(delimiter='"')
            if name is not None:
                r.advance(count)
                name = name[1:-1]
            else:
                name = ""

            x = r.read_float()
            z = r.read_float()
            y = r.read_float()

            radius_label = r.read_string()
            if radius_label.lower() != "radius":
                raise ValueError(f"Expected 'Radius', got: {radius_label}")

            radius = r.read_float()

            if r.peek_string().lower() != "lookat":
                _create_empty(prefix + name, (x, y, z), radius)
                continue

            # Skip lookat label
            r.read_string()

            lx = r.read_float()
            ly = r.read_float()
            lz = r.read_float()

            # TODO: import lookat
            _create_empty(prefix + name, (x, y, z), radius)


class SCENE762_OT_import_places(Operator, ImportHelper):
    bl_idname = "scene762.import_places"
    bl_label = "Import Places (.places)"
    bl_description = "Import 7.62 Hard Life place markers"
    bl_options = {"REGISTER", "UNDO"}

    filename_ext = ".places"
    filter_glob: StringProperty(default="*.places", options={"HIDDEN"})

    def execute(self, context):
        try:
            import_places(self.filepath)
        except Exception as e:
            self.report({"ERROR"}, str(e))
            return {"CANCELLED"}
        self.report({"INFO"}, "Places imported successfully")
        return {"FINISHED"}


def menu_func_import(self, context):
    self.layout.operator(
        SCENE762_OT_import_places.bl_idname, text="7.62 Places (.places)"
    )


def register():
    bpy.utils.register_class(SCENE762_OT_import_places)
    bpy.types.TOPBAR_MT_file_import.append(menu_func_import)


def unregister():
    bpy.types.TOPBAR_MT_file_import.remove(menu_func_import)
    bpy.utils.unregister_class(SCENE762_OT_import_places)
