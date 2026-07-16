#!/usr/bin/env python3
"""합성 TCP 최소 헤더를 만들고 주요 필드를 해석한다."""

import struct

FLAGS = {
    0x001: "FIN",
    0x002: "SYN",
    0x004: "RST",
    0x008: "PSH",
    0x010: "ACK",
    0x020: "URG",
    0x040: "ECE",
    0x080: "CWR",
}


def build(source: int, destination: int, sequence: int, acknowledgment: int, flags: int, window: int) -> bytes:
    data_offset_and_flags = (5 << 12) | flags
    return struct.pack(
        "!HHIIHHHH",
        source, destination, sequence, acknowledgment,
        data_offset_and_flags, window, 0, 0,
    )


def parse(header: bytes) -> None:
    source, destination, sequence, acknowledgment, offset_flags, window, checksum, urgent = struct.unpack(
        "!HHIIHHHH", header[:20]
    )
    data_offset = (offset_flags >> 12) * 4
    flags = offset_flags & 0x1FF
    names = [name for bit, name in FLAGS.items() if flags & bit]
    print("ports      :", source, "->", destination)
    print("seq/ack    :", sequence, acknowledgment)
    print("header size:", data_offset, "bytes")
    print("flags      :", names)
    print("window     :", window)
    print("checksum   :", checksum, "(합성 예제이므로 pseudo-header 체크섬 생략)")
    print("urgent ptr :", urgent)


def main() -> None:
    syn_ack = build(8080, 53000, 7000, 1001, 0x002 | 0x010, 65535)
    print("synthetic header:", syn_ack.hex(" "))
    parse(syn_ack)


if __name__ == "__main__":
    main()
