#!/usr/bin/env python3
"""같은 정수를 리틀/빅 엔디안 바이트 배열로 관찰한다."""

from __future__ import annotations

import socket
import struct
import sys


def memory_map(data: bytes, start: int = 0x1000) -> None:
    for offset, byte in enumerate(data):
        print(f"  0x{start + offset:04X}: 0x{byte:02X}")


def main() -> None:
    value = 0x12345678
    little = value.to_bytes(4, "little")
    big = value.to_bytes(4, "big")
    print(f"host byte order: {sys.byteorder}")
    print(f"value: 0x{value:08X}\n")

    print("little endian (낮은 주소에 최하위 바이트):")
    memory_map(little)
    print("big endian (낮은 주소에 최상위 바이트):")
    memory_map(big)

    print("\n올바른 규칙으로 되읽기:")
    print(f"  little -> {int.from_bytes(little, 'little'):#010x}")
    print(f"  big    -> {int.from_bytes(big, 'big'):#010x}")
    print(f"  잘못 읽기: little bytes as big -> {int.from_bytes(little, 'big'):#010x}")

    print("\n네트워크 바이트 순서(big endian):")
    packet = struct.pack("!I", value)
    print(f"  struct.pack('!I', value) = {packet.hex(' ')}")
    print(f"  socket.htonl(value) on this host = {socket.htonl(value):#010x}")


if __name__ == "__main__":
    main()
