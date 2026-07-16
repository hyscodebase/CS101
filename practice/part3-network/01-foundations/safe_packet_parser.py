#!/usr/bin/env python3
"""직접 만든 Ethernet/IPv4/UDP 바이트열만 파싱하는 안전한 패킷 실습."""

import ipaddress
import struct


def checksum(data: bytes) -> int:
    if len(data) % 2:
        data += b"\x00"
    total = sum(struct.unpack(f"!{len(data) // 2}H", data))
    while total >> 16:
        total = (total & 0xFFFF) + (total >> 16)
    return (~total) & 0xFFFF


def mac(text: str) -> bytes:
    return bytes.fromhex(text.replace(":", ""))


def build_synthetic_frame() -> bytes:
    body = b"safe-offline-demo"
    udp = struct.pack("!HHHH", 53000, 9999, 8 + len(body), 0) + body
    src_ip = ipaddress.IPv4Address("192.0.2.10").packed
    dst_ip = ipaddress.IPv4Address("198.51.100.20").packed
    ip_without_checksum = struct.pack(
        "!BBHHHBBH4s4s",
        0x45, 0, 20 + len(udp), 7, 0x4000, 64, 17, 0, src_ip, dst_ip
    )
    ipv4 = (
        ip_without_checksum[:10]
        + struct.pack("!H", checksum(ip_without_checksum))
        + ip_without_checksum[12:]
        + udp
    )
    ethernet = mac("02:00:00:00:00:02") + mac("02:00:00:00:00:01") + struct.pack("!H", 0x0800)
    return ethernet + ipv4


def format_mac(raw: bytes) -> str:
    return ":".join(f"{byte:02x}" for byte in raw)


def parse(frame: bytes) -> None:
    if len(frame) < 14 + 20:
        raise ValueError("프레임이 너무 짧습니다")
    destination, source, ether_type = struct.unpack("!6s6sH", frame[:14])
    print("Ethernet")
    print("  source:", format_mac(source))
    print("  destination:", format_mac(destination))
    print(f"  EtherType: 0x{ether_type:04x}")
    if ether_type != 0x0800:
        raise ValueError("이 예제는 IPv4만 파싱합니다")

    ipv4 = frame[14:]
    version_ihl, _, total_length, identification, flags_offset, ttl, protocol, header_sum, src, dst = struct.unpack(
        "!BBHHHBBH4s4s", ipv4[:20]
    )
    ihl = (version_ihl & 0x0F) * 4
    print("IPv4")
    print("  version/header:", version_ihl >> 4, ihl)
    print("  source/destination:", ipaddress.ip_address(src), "->", ipaddress.ip_address(dst))
    print("  length/id/TTL/protocol:", total_length, identification, ttl, protocol)
    print("  DF flag:", bool(flags_offset & 0x4000), "| checksum valid:", checksum(ipv4[:ihl]) == 0)

    if protocol == 17:
        source_port, destination_port, udp_length, _ = struct.unpack("!HHHH", ipv4[ihl:ihl + 8])
        payload = ipv4[ihl + 8:ihl + udp_length]
        print("UDP")
        print("  ports:", source_port, "->", destination_port)
        print("  payload:", payload.decode("ascii"))
    print("\n이 데이터는 프로그램이 만든 합성 프레임이며 실제 트래픽을 캡처하지 않았습니다.")


if __name__ == "__main__":
    parse(build_synthetic_frame())
