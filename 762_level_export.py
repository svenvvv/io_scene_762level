import bpy
import os
import shutil
import struct
import itertools
import re
from pathlib import Path
from mathutils import Vector

level_name = "de_dust2"
outdir = "/run/media/storage2/SteamLibrary/steamapps/common/7.62 Hard Life/export"

def sanitize_name(name: str):
    return name.replace(".", "")

def findMatchingPrefix(input: str, prefixes):
    for prefix in prefixes:
        if input.lower().startswith(prefix.lower()):
            return prefix
    return None

def generateGrass():
    # TODO
    with open(f"{outdir}/grass", "w") as fd:
        fd.write("Grass\n")
        fd.write("EndGrass\n")
        
def generateLevelBuild():
    # TODO
    with open(f"{outdir}/LevelBuild.cfg", "w") as fd:
        fd.write("ProcessSamples 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1\n")
        
def generateLmInfo():
    # LM looks to be Light Manager
    # This contains object lightmaps info, something to do with remapping and lightmap planes
    # TODO
    with open(f"{outdir}/lminfo", "w") as fd:
        print("todo")
        
def generateMarks(meshes):
    count = 0
    with open(f"{outdir}/marks.cp", "wb") as fd:
        # Write ?? and placeholder count, we'll seek back later and fill this in
        fd.write(struct.pack('<II', 0, 0))
        
        # Crashes, probably wrong struct size?
        return
    
        for m in meshes:
            mtx = m.matrix_world
            
            for v in m.data.vertices:
                # Calculate world coordinates
                # Mostly here for future-proofing, we currently apply all transforms
                pos = mtx @ v.co
                
                # Write vert position
                fd.write(struct.pack('<fff', pos.x, pos.z, pos.y))
                # Write padding, no idea whats here
                fd.write(bytes([0]) * (0x2c - (3 * 4)))
                # Write flag bit, -1/NaN indicates no more padding
                fd.write(struct.pack('<i', -1))
                count += 1
        
        fd.seek(4)
        fd.write(struct.pack('<I', count))
        
def generateStairEdges():
    # TODO
    with open(f"{outdir}/stairedges", "w") as fd:
        fd.write("END\n")
        
def generateTorchIni(lightObjs: list):
    # TODO
    with open(f"{outdir}/torch.ini", "w") as fd:
        fd.write("ALIF 2\n")
        fd.write(f"Count {len(lightObjs)}\n")
        
        for obj in lightObjs:
            light = obj.data
            type = None
            if light.type == "POINT":
                type = "Omni"
            else:
                raise ValueError(f"Unsupported light type {light.type}, {light.name}")
                
            pos = obj.matrix_world.translation
            range = light.shadow_soft_size
            r = light.color.r * 65535.0
            g = light.color.g * 65535.0
            b = light.color.b * 65535.0
            intensity = light.energy
            fd.write(f"{type} {pos.x} {pos.z} {pos.y} Range {range} Color {r} {g} {b} Intensity {intensity}\n")

def generateSpots():
    Path(f"{outdir}/SPOTS").mkdir(parents=True, exist_ok=True)
    # TODO
    with open(f"{outdir}/SPOTS/SPOTS.DIR", "w") as fd:
        fd.write("END\n")

# This works, just commented out
def generateVirtualTris(meshes):
    # TODO
    with open(f"{outdir}/virtualtris", "w") as fd:

        for m in meshes:
            mtx = m.matrix_world
            
            # TODO: assumes tris, should check
            d = m.data
            for poly in d.polygons:
                if len(poly.vertices) != 3:
                    raise ValueError(f"Poly is not a triangle, obj {m.name}")
                    
                # Calculate world coordinates
                # Mostly here for future-proofing, we currently apply all transforms
                apos = mtx @ d.vertices[poly.vertices[0]].co
                bpos = mtx @ d.vertices[poly.vertices[1]].co
                cpos = mtx @ d.vertices[poly.vertices[2]].co
                
                fd.write("GROUND")
                fd.write(f" {apos.x} {apos.z} {apos.y}")
                fd.write(f" {bpos.x} {bpos.z} {bpos.y}")
                fd.write(f" {cpos.x} {cpos.z} {cpos.y}")
                fd.write("\n")
        fd.write("END\n")

def generatePhysicsGeom(objects: list):
    if len(objects) == 0:
        raise ValueError("Needs at least one physicsgeom object, none given")
    
    Path(f"{outdir}/PHYSICSGEOM").mkdir(parents=True, exist_ok=True)
    
    with open(f"{outdir}/PHYSICSGEOM/index.s3p", "w") as fd:
        fd.write("Version 3\n")
        fd.write(f"{len(objects)}\n")
        for obj in objects:
            attributes = ""
            
            if "levelcamphys" in obj.name.lower():
                attributes += " LEVELCAMPHYS"
                
            # shutil.copy(f"{outdir}/{obj.name}.x", f"{outdir}/PHYSICSGEOM/{obj.name}.x")
            # bpy.ops.export_scene_sv.x(filepath=f"{outdir}/PHYSICSGEOM/{obj.name}.x", axis_forward=)
            fd.write(f'{attributes} ../{obj.name}.x "{obj.name}" coord=0.0 0.0 0.0\n')
        
def generateIndex(objects: list):
    with open(f"{outdir}/index.s3p", "w") as fd:
        fd.write("Version 3\n")
        fd.write(f"{len(objects)}\n")
        for obj in objects:
            fd.write(f'{obj.name}.x "{obj.name}" coord=0.0 0.0 0.0\n')

def validateMesh(mesh):
    for material in mesh.materials:
        if not material.use_nodes:
            raise NotImplementedError("Only meshes using nodes are supported")
                
        found_tex = False
        for node in material.node_tree.nodes:
            if node.type == 'TEX_IMAGE':
                found_tex = True
                break
        if not found_tex:
            raise NotImplementedError("Only meshes using image textures for color are supported")
            

def prepareActiveMeshForExport():
    # Only one material with one texture supported
    # TODO: texture count check
    if len(bpy.context.view_layer.objects.active.material_slots) > 1:
        bpy.ops.object.material_slot_remove_unused()
        
    # Engine only renders tris, convert everything to tris
    bpy.ops.object.editmode_toggle()
    bpy.ops.mesh.quads_convert_to_tris(quad_method='BEAUTY', ngon_method='BEAUTY')
    bpy.ops.object.editmode_toggle()
    
    # TODO: should transform them in exporter instead of mutating the scene
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)


    
def getPlaceRadiusFromEmpty(obj):
    if obj.empty_display_type == "CIRCLE":
        return obj.empty_display_size
    return 2.0

def getPlaceLookAtFromEmpty(obj):
    if obj.empty_display_type == "SINGLE_ARROW":
        return obj.matrix_world @ Vector((0, 0, -obj.empty_display_size))
    return None

# TODO: LookAt not implemented
def getPlaceInfoFromObject(obj):
    if obj.type != "EMPTY":
        raise ValueError(f"Expected empty for place info, {obj.name}")
        
    # Enum values in comments, in case those are needed somewhere
    placeTypes = {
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
    # Place types that should have names written into the places file
    namedPlaces = ["Place"]
    # Place types that don't have "LookAt" properties
    noLookAtPlaces = ["ExitPlace"]
    
    type = findMatchingPrefix(obj.name, placeTypes)
    if type is None:
        raise ValueError(f"Failed to decode place type from name {name}")
    type = placeTypes[type]
        
    if type in namedPlaces:
        objname = sanitize_name(obj.name[len(type):])
        # Remove numbering, if present
        if re.match(r".*\.\d+$", objname):
            objname = objname[:objname.rfind(".")]
        name = f'{type} "{objname}"'
    else:
        name = type
    
    lookAtPos = None
    if type not in noLookAtPlaces:
        lookAtPos = getPlaceLookAtFromEmpty(obj)

    return (name, getPlaceRadiusFromEmpty(obj), lookAtPos)


def generatePlaces(empties: list):
    with open(f"{outdir}/{level_name}.places", "w") as fd:
        for obj in empties:
            type, r, lookAtPos = getPlaceInfoFromObject(obj)
            pos = obj.matrix_world.to_translation()
            fd.write(f"{type} {pos.x} {pos.z} {pos.y}\n")
            fd.write(f"Radius {r}\n")
            if lookAtPos is not None:
                fd.write(f"LookAt {lookAtPos.x} {lookAtPos.z} {lookAtPos.y}\n")
        fd.write("END\n")
        

def exportScene():
    Path(outdir).mkdir(parents=True, exist_ok=True)
    
    generateGrass()
    generateLevelBuild()
    generateLmInfo()
    generateStairEdges()
    generateSpots()
    
    # Only for physics prefixes, objects starting with these names won't be rendered
    phys_prefixes = ["PHYS", "LEVELCAMPHYS"]
    
    meshes = []
    phys_meshes = []
    nav_meshes = []
    virtual_meshes = []
    lights = []
    empties = []
    
    # Dump all meshes to disk as .x models
    for obj in bpy.data.objects:
        print(f"Exporting {obj.name}")
        
        if obj.type != 'MESH':
            if obj.type == 'LIGHT':
                lights.append(obj)
            elif obj.type == 'EMPTY':
                empties.append(obj)
            continue
        
        bpy.ops.object.select_all(action='DESELECT')
        obj.select_set(True)
        bpy.context.view_layer.objects.active = obj
        
        if obj.name.lower().startswith("phys"):
            phys_meshes.append(obj)
            bpy.ops.export_scene_sv.x(filepath=f"{outdir}/{obj.name}.x")
            continue
        if obj.name.lower().startswith("virt"):
            virtual_meshes.append(obj)
            continue
        
        if obj.name.lower().startswith("nav") and len(nav_meshes) == 0:
            nav_meshes.append(obj)
        
        validateMesh(obj.data)

        with bpy.context.temp_override(active_object=obj, selected_editable_objects=[obj]):
            prepareActiveMeshForExport()

            if len(bpy.context.view_layer.objects.active.material_slots) > 1:
                raise ValueError(f"Mesh {obj.name} has multiple materials, only one material per object is supported")

            bpy.ops.export_scene_sv.x(filepath=f"{outdir}/{obj.name}.x")
            
            if findMatchingPrefix(obj.name, phys_prefixes) is not None:
                phys_meshes.append(obj)
            else:
                meshes.append(obj)
    
    generateIndex(meshes)
    generateMarks(nav_meshes)
    generateVirtualTris(virtual_meshes)
    generatePhysicsGeom(meshes + phys_meshes)
    generateTorchIni(lights)
    
    generatePlaces(empties)
            
exportScene()
