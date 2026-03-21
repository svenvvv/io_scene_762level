# 7.62 High Calibre/Hard Life Sector Tools

WIP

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

All paths given are relative to the game virtual filesystem mounts (e.g. `$GAMEDIR/Data`, or `$GAMEDIR/Mods/$MODNAME/Data`).

1. Create a new file in `WorldINI/Sectors/$SECTOR.ini`;
2. Copy the add-on generated `.places` file over to `WorldINI/Sectors/$SECTOR.ini.places`.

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
