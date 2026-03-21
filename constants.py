# Physics object prefixes - objects starting with these names won't be rendered
PHYS_PREFIXES = ["PHYS", "LEVELCAMPHYS"]

# Blender light type -> engine light type mapping
LIGHT_TYPE_MAP = {
    "POINT": "Omni",
}

# Color multiplier for light values
LIGHT_COLOR_SCALE = 65535.0

# Place type definitions
# Random=0 (no usages in HLA, maybe shouldn't be used?)
# ExitPlace=1, DefendPlace=2, GuardPlace=3, SniperPlace=4,
# CommanderPlace=5, MachinegunnerPlace=6, Place=7, CarPlace=8, SkirmishPlace=9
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

# Place types that should have names written into the places file
NAMED_PLACES = ["Place"]

# Place types that don't have "LookAt" properties
NO_LOOKAT_PLACES = ["ExitPlace"]

# Default place radius when not a circle empty
DEFAULT_PLACE_RADIUS = 2.0
