#!/usr/bin/env python3
"""raw socket 없이 합성 ICMP Echo 메시지의 체크섬을 만들고 검증한다."""

import struct

TYPE_NAMES = {0: "Echo Reply", 3: "Destination Unreachable", 8: "Echo Request", 11: "Time Exceeded"}


def checksum(data: bytes) -> int:
    if len(data) % 2:
        data += b"\x00"
    total = sum(struct.unpack(f"!{len(data) // 2}H", data))
    while total >> 16:
        total = (total & 0xFFFF) + (total >> 16)
    return (~total) & 0xFFFF


def build_echo(identifier: int, sequence: int, payload: bytes) -> bytes:
    header = struct.pack("!BBHHH", 8, 0, 0, identifier, sequence)
    value = checksum(header + payload)
    return struct.pack("!BBHHH", 8, 0, value, identifier, sequence) + payload


def parse(message: bytes) -> None:
    icmp_type, code, stored_checksum, identifier, sequence = struct.unpack("!BBHHH", message[:8])
    print("type/name :", icmp_type, TYPE_NAMES.get(icmp_type, "Unknown"))
    print("code      :", code)
    print(f"checksum  : 0x{stored_checksum:04x}, valid={checksum(message) == 0}")
    print("id/seq    :", identifier, sequence)
    print("payload   :", message[8:].decode("ascii"))


def main() -> None:
    packet = build_echo(0x1234, 1, b"offline-icmp-lab")
    print("synthetic :", packet.hex(" "))
    parse(packet)
    print("\n실제 ping 송신이나 raw socket을 사용하지 않았습니다.")
    print("ICMP는 전달 과정의 피드백을 주지만 TCP의 종단 간 신뢰성을 대신하지 않습니다.")


if __name__ == "__main__":
    main()
