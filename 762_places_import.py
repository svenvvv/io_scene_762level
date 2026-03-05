import re
import bpy

input = "/run/media/storage2/SteamLibrary/steamapps/common/7.62 Hard Life/Data/hla/WORLDINI/SECTORS/FORESTCAMP.INI.PLACES"

def readlineAndStrip(fd):
    line = fd.readline()
    if not line:
        raise ValueError("Failed to read")
    if line.startswith("//"):
        return readlineAndStrip(fd)
    return line.rstrip().lstrip()

PLACE_TYPES = {
    "random": "Random",                     # 0, no usages in HLA, maybe shouldn't be used?
    "exit": "ExitPlace",                    # 1
    "defend": "DefendPlace",                # 2
    "guard": "GuardPlace",                  # 3
    "sniper": "SniperPlace",                # 4
    "commander": "CommanderPlace",          # 5
    "machinegunner": "MachinegunnerPlace",  # 6
    "place": "Place",                       # 7
    "car": "CarPlace",                      # 8
    "skirmish": "SkirmishPlace",            # 9
    
    # Aliases
    "g": "GuardPlace",
    "mg": "MachinegunnerPlace",
}

def getObjectPrefix(type: str):
    for k,v in PLACE_TYPES.items():
        if v == type:
            return k
    raise ValueError(f"Unsupported place type {type}")
    
def createEmpty(name, pos, radius, lookAtPos = None):
    obj = bpy.data.objects.new(name, None)
    obj.location = pos
    bpy.context.collection.objects.link(obj)
    # TODO lookat
    obj.empty_display_size = radius
    

def importPlaces(filepath: str):
    with open(filepath, "r", encoding="cp1251") as fd:
        while (line := readlineAndStrip(fd)) is not None:
            if len(line) == 0:
                continue
            if line == "END":
                break
            
            name = ""
            name_tokens = line.split('"')
            if len(name_tokens) == 3:
                name = "." + name_tokens[1]
                line = name_tokens[0] + name_tokens[2]
            
            type, xs, zs, ys, *trest = re.split('\s+', line)
            if len(trest) > 0 and not trest[0].startswith('//'):
                raise ValueError("Got too many values, doesn't look like a comment")
            
            prefix = getObjectPrefix(type)
            
            x = float(xs)
            y = float(ys)
            z = float(zs)
            
            radius_label, radius_str = re.split('\s+', readlineAndStrip(fd))
            if radius_label != "Radius":
                raise ValueError(f"Expected Radius, got {radius_label}")
            radius = float(radius_str)
            
            if prefix == "exit" or prefix == "defend":
                print(prefix, name, (x, y, z), radius)
                createEmpty(prefix + name, (x, y, z), radius)
                continue
            
            lookat_label, lxs, lzs, lys = re.split('\s+', readlineAndStrip(fd))
            if lookat_label != "LookAt":
                raise ValueError(f"Expected LookAt, got {lookat_label}")
            
            lx = float(lxs)
            ly = float(lys)
            lz = float(lzs)
                
            print(prefix, name, (x, y, z), radius, (lx, ly, lz))
            createEmpty(prefix + name, (x, y, z), radius, (lx, ly, lz))

        
importPlaces(input)