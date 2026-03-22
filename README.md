# 7.62 High Calibre/Hard Life Sector Tools

Mostly just a proof-of-concept, don't expect too much. Still lots of things missing or not 100% correctly implemented.

![Screenshot](/img/shot1.jpg)

## Usage

1. Install [this .X model exporter plugin](https://github.com/svenvvv/io_scene_directx);
2. Download this add-on (green "Code" button -> "Download ZIP");
3. Install this add-on into Blender
4. Create a level scene (see below);
5. Configure the exporter (3D-View -> Tools -> 7.62 Sector Tools);
6. Click "Export Sector Data" (can take a while on larger scenes);
7. Click "Run Build";
8. Click "Package Sector";
9. The resulting map files will be in the input directory under "build".

You can import `.places` files from base game sectors using the `File -> Import -> 7.62 Places` option.

Also see the example Blender sector scene in [GitHub Releases](https://github.com/svenvvv/io_scene_762level/releases).

## Configuring the add-on

Main panel configuration properties:

| Property         | Description                                                             |
|------------------|-------------------------------------------------------------------------|
| Output directory | Directory that the exported files and temporary files will be stored in |

Settings:

| Setting             | Description                                                                                |
|---------------------|--------------------------------------------------------------------------------------------|
| Engine bin          | Engine binary (the .exe file), e.g. HLA.exe or E6.exe                                      |
| Build args          | Build arguments. Leave empty unless you know why you need it. `%command%`                  |
|                     | `%command%` will be replaced with build command.  Useful for running the build under Wine. |
| Post-Package Script | Script to execute after packaging. Called with the sector name and export dir as arguments.|
|                     | You can use it to automate copying over files to their locations in game data.             |

## Creating the Blender scene

Since this is WIP then I'll just give a quick overview:

* Create meshes, unwrap and assign materials with textures;
* Each mesh may have only one material with one texture;
* Draw a box around the world with the object name prefix `LEVELCAMPHYS`, the camera will be contained in this box;
* Create a couple of empties with circle shapes and prefix them `exit`, the level entry-exit points will be placed there.

## Using the sector archives

**Since a lot of the gameplay depends on the E6 script VM having sectors registered then the new sectors will be a more barebones in terms of gameplay.**

All paths given are relative to the game virtual filesystem mounts (e.g. `$GAMEDIR/Data`, or `$GAMEDIR/Mods/$MODNAME/Data`).

1. Create a new file in `WorldINI/Sectors/$SECTOR.ini`;
2. Copy the add-on generated `.places` file over to `WorldINI/Sectors/$SECTOR.ini.places`;
3. Register the sector in-game using a Lua script;
4. (optional) Copy your loading screen images to `BMP/LOADSECTOR/$SECTOR/$I.jpg`;
4. (optional) Register the loading screen images in `INI/sectorpictures`.

### Creating a new visible sector

For a normally-enterable sector you MUST set:
* `Pos $X $Y`;
* `Visible 1`.

E.g.: 
```
Sector
Name "The Classic Map From CS"
Pack "de_dust2"
Desc "Write your free-form sector description here"
Pos 406 323
Visible 1
```

### Creating a new random sector

For a random sector you MUST:
* set `Pos Random`;
* set `Visible 0`;
* name the pack file with the prefix `Random_` (**case matters**, e.g. ini name `Random_de_dust2.ini`);
* add your sector to `WorldINI/randpatterns.ini` **in uppercase**.

E.g. INI:
```
Sector
Name "The Classic Map From CS"
Pack "Random_de_dust2"
Desc "Write your free-form sector description here"
Pos Random
Visible 0
```

E.g. randpatterns:
```
Count 2

Color 255 255 255	Sectors Count 1 "RANDOM_DE_DUST2"
Color 0 255 0	Sectors Count 1 "RANDOM_DE_DUST2"
```

### Registering the sector

Since the sector registration is handled in the E6 script VM our custom sectors won't be registered.
To work around that we can manually load in our mercs, this does break the entry point selection.

Write the Lua script to `HARDLIFE/lua/main.lua`:

```lua
local function InitCustom()
    local custom_sectors = {"Random_de_dust2.ini"}

    for _, v in ipairs(custom_sectors) do
        -- Use Windows path separators here for RegisterSector ('\') to match 
        -- the original style. This value is converted to uppercase and used 
        -- for the sectorpictures hashtable lookup. If you use Unix path 
        -- separators then you'll have to use those in sectorpictures too.
        -- RegisterSector("WorldINI\\SECTORS\\de_dust2.ini")
        local sector = RegisterSector("WorldINI\\SECTORS\\" .. v)
        print("Registered custom sector " .. sector)
    end
end

local function OnSectorLoad()
    -- This is a bit ugly. I think the original game sets these up for vanilla 
    -- sectors in the E6 scripts. When loading into a custom sector then it 
    -- doesn't have any mercs or enemies, so you can only pan the camera around.
    -- So we manually check if we have a current merc, if not then assume we have
    -- no mercs and just try loading them all in. Sounds pretty bug prone tbh.
    --
    -- TODO: do we have any way to control which exit place they actually get 
    -- spawned at? The player selects an exit place, but that's ignored now.
    if GetCurrentMerc() == nil then
        local team = GetPlayerSquadMembers()
        for _, monster in ipairs(team) do
            local ini = monster:GetINI()
            print("Creating missing merc", ini, monster:GetName())
            CreateGlobalMonster(ini)
            LoadGlobalMonster(ini, "exit place")
        end
    end

    RebuildSides()
end

print("Setting up custom maps handler...")

AddLoadGameHandler(InitCustom)
AddNewGameHandler(InitCustom)

AddEventListener("Sector loaded", OnSectorLoad)
```
