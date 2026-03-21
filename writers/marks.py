import struct


def generate_marks(meshes, filepath):
    count = 0
    with open(filepath, "wb") as fd:
        fd.write(struct.pack('<I', 0))
        fd.write(struct.pack('<I', 0))
        fd.write(struct.pack('<I', 0))
        fd.write(struct.pack('<I', 0))
        fd.write(struct.pack('<I', 0))
        fd.write(struct.pack('<I', 0))
        
        return
