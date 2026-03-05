# 7.62 High Calibre/Hard Life level export scripts

Still WIP, just a pile of hacky and ugly scripts and not actual Blender plugins:

* `762_level_export.py` --- script that exports the current scene as 7.62 level builder input;
* `762_places_import.py` --- script that imports a `.places` file into the current scene;
* `build.sh` --- script that I used to assemble and copy the map archive.

Finicky and crashes upon load, but it does get ingame if you swap out the vanilla levels with ones generated using the process described in this file.

## Usage

1. Install [this .X model exporter plugin](https://github.com/svenvvv/io_scene_directx)
2. Fetch this repo;
3. Create a level scene (see below);
4. Open the script in Blender script editor;
5. Edit the `outdir` to contain an absolute path where the files will be exported (e.g. in 7.62 game dir, in a subdir);
6. Run the level builder: `./HLA.exe -levelbuild 'in\' 'out\'`;
7. Package the level into AZP and copy to game dir (see `build.sh`).

## Creating the level

Since this is WIP then I'll just give a quick overview:

* Create meshes, unwrap and assign materials with textures;
* Each mesh may have only one material with one texture;
* Draw a box around the world with the object name prefix `LEVELCAMPHYS`, the camera will be contained in this box;
* Create a couple of empties with circle shapes and prefix them `exit`, the level entry-exit points will be placed there.
