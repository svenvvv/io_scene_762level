"""
Copyright (C) 2017 Stanislav Bobovych, svenvvv
This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.
This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
GNU General Public License for more details.
You should have received a copy of the GNU General Public License
along with this program. If not, see <http://www.gnu.org/licenses/>.

Sourced from https://github.com/sbobovyc/GameTools/blob/master/762_HighCalibre/azp.py.
Modified for the 7.62 Map Tools project.
"""

import struct
import zlib
import os
from dataclasses import dataclass
from pathlib import Path
from typing import List

CIPHER_KEY = 0xF69DA025


@dataclass
class AzpInputFile:
    source: Path
    name: str


@dataclass
class AZP_Data:
    name: str
    offset: int
    uncompressed_size: int
    compressed_size: int
    compressed_data: bytes


def symmetric_cipher(input_data, length, key):
    output_data = bytearray(length)

    # xor eax,eax
    # xor edx,edx
    eax = 0
    edx = 0
    # pop dx
    edx = 0x0000FFFF & key
    eax = 0x0000FFFF & (key >> 16)
    for i in range(0, length):
        # print(hex(edx), hex(eax))
        # mul dx
        temp = eax * edx
        eax = 0x0000FFFF & temp
        edx = 0x0000FFFF & (temp >> 16)
        # print(hex(eax), hex(edx))
        # dec ax
        eax -= 1
        # print(hex(eax))
        # xor eax,edx
        eax = eax ^ edx
        # print(hex(eax))
        # mov edx,FF
        edx = 0xFF
        # and edx,eax
        edx = edx & eax
        # print(hex(edx))
        # mov al,byte ptr ds:[edi]
        # print("ciph", ciphered_data)
        eax = (eax & 0x0000FF00) | input_data[i]
        # print(hex(eax))
        # xor edx,eax
        edx = edx ^ eax
        # print(hex(edx))
        # mov byte ptr ds:[edi],dl ; save clear data
        output_data[i] = edx & 0x000000FF
        # print("++++++++++++++")
    # shl eax,10
    eax = eax << 0x10
    # print(hex(eax))
    # or ax,dx
    eax = eax | edx
    # print(hex(eax))
    next_key = eax
    return output_data, next_key


def create_azp_archive(output_file: Path, input_files: List[AzpInputFile]):
    header = []

    for file in input_files:
        data = None
        with open(file.source, "rb") as f:
            data = f.read()

        entry = AZP_Data(file.name, 0, len(data), 0, zlib.compress(data))
        entry.compressed_size = len(entry.compressed_data)
        print(entry.name, entry.uncompressed_size, entry.compressed_size)
        header.append(entry)

    compressed_data = b""

    header_total_size = 0
    for entry in header:
        header_total_size += 4 + len(entry.name) + 4 + 4 + 4

    current_data_offset = 16 + header_total_size

    # create header
    with open(output_file, "wb") as f:
        f.write(
            struct.pack(
                "3sbIII",
                "AZP".encode("ascii"),
                0x1,
                current_data_offset,
                0x6,
                len(header),
            )
        )

        # create table of contents
        next_key = CIPHER_KEY
        for entry in header:
            clear_data = struct.pack("I", len(entry.name))
            print(entry.name)
            ciphered_data, next_key = symmetric_cipher(
                clear_data, len(clear_data), next_key
            )
            f.write(ciphered_data)

            pack_name = entry.name.upper().replace("/", "\\")
            clear_data = struct.pack(
                "%is" % len(entry.name), pack_name.encode("latin-1")
            )
            ciphered_data, next_key = symmetric_cipher(
                clear_data, len(clear_data), next_key
            )
            f.write(ciphered_data)

            clear_data = struct.pack("I", current_data_offset)
            ciphered_data, next_key = symmetric_cipher(clear_data, 4, next_key)
            f.write(ciphered_data)

            clear_data = struct.pack("I", entry.compressed_size)
            ciphered_data, next_key = symmetric_cipher(clear_data, 4, next_key)
            f.write(ciphered_data)

            clear_data = struct.pack("I", entry.uncompressed_size)
            ciphered_data, next_key = symmetric_cipher(clear_data, 4, next_key)
            f.write(ciphered_data)

            current_data_offset += entry.compressed_size
        for entry in header:
            f.write(entry.compressed_data)
