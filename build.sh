#!/bin/sh
#
# 7.62 High Caliber level builder script
#

set -e
# set -x

LOGFILE="levelbuild.log"

# Directory where the Blender script output the scene files
SOURCE_DIR="export"
# Directory where the HLA-built level data should be output into
BUILD_DIR="out"

TARGET_PACK="forestcamp"
# TARGET_PACK="de_dust2"
# TARGET_PACK="random_01"
TARGET_DIR="Data"
# TARGET_DIR="Mods/${TARGET_PACK}"

echo "Starting build for ${TARGET_PACK}, destination directory ${TARGET_DIR}"
echo "Level data source ${SOURCE_DIR}, build directory ${BUILD_DIR}"

echo "$(date)" > "$LOGFILE"

mkdir -p "${BUILD_DIR}"

# Copy minimap as-is to build dir
if [ -f "${SOURCE_DIR}/MINIMAP.TGA" ]; then
	cp "${SOURCE_DIR}/MINIMAP.TGA" "${BUILD_DIR}/MINIMAP.TGA"
fi

echo "Building level..."

proton-ge run HLA.exe -levelbuild "${SOURCE_DIR}\\" "${BUILD_DIR}\\" 2>> "$LOGFILE"

if [ ! -f "${BUILD_DIR}/MeshBase.dat" ] || [ ! -s "${BUILD_DIR}/MeshBase.dat" ]; then
	echo "Geometry MeshBase.dat missing, build probably failed"
	exit 1
fi
if [ ! -f "${BUILD_DIR}/PhysicsGeom/MeshBase.dat" ] || [ ! -s "${BUILD_DIR}/PhysicsGeom/MeshBase.dat" ]; then
	echo "Physics MeshBase.dat missing, build probably failed"
	exit 1
fi

echo "Copying geometry and physics meshes..."

# Move geometry meshes as-is, they don't get packed inside the AZP archive
mv "${BUILD_DIR}/MeshBase.dat" "${TARGET_DIR}/Media.pack/${TARGET_PACK}_geom.mesh"
mv "${BUILD_DIR}/PhysicsGeom/MeshBase.dat" "${TARGET_DIR}/Media.pack/${TARGET_PACK}_phys.mesh"

# If the Blender script also created a places file then move that as well
if [ -f "${SOURCE_DIR}/${TARGET_PACK}.places" ]; then
	mkdir -p "${TARGET_DIR}/Worldini/Sectors"
	mv "${SOURCE_DIR}/${TARGET_PACK}.places" "${TARGET_DIR}/Worldini/Sectors/${TARGET_PACK}.places" 
fi

echo "Compressing level data AZP archive..."

# Pack everything left in build dir into the AZP archive and move
python ~/Downloads/azp.py -p "${BUILD_DIR}" >> "$LOGFILE"
cp "${BUILD_DIR}.azp" "${TARGET_DIR}/Media.pack/${TARGET_PACK}.azp"

# Delete build dir leftovers
# rm -r "${BUILD_DIR}"

echo "All done!"
