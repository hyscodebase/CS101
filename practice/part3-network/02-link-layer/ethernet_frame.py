#!/usr/bin/env python3
"""Ethernet II 프레임의 핵심 필드를 만들고 읽는다(FCS 제외)."""

import struct

ETHER_TYPES = {0x0800: "IPv4", 0x0806: "ARP", 0x86DD: "IPv6"}


def mac_bytes(address: str) -> bytes:
    raw = bytes.fromhex(address.replace(":", ""))
    if len(raw) != 6:
        raise ValueError("MAC 주소는 6바이트여야 합니다")
    return raw


def mac_text(raw: bytes) -> str:
    return ":".join(f"{value:02x}" for value in raw)


def build(destination: str, source: str, ether_type: int, payload: bytes) -> bytes:
    if len(payload) > 1500:
        raise ValueError("이 기초 예제의 payload는 1500바이트 이하여야 합니다")
    return struct.pack("!6s6sH", mac_bytes(destination), mac_bytes(source), ether_type) + payload


def parse(frame: bytes) -> dict[str, object]:
    if len(frame) < 14:
        raise ValueError("Ethernet 헤더보다 짧습니다")
    destination, source, ether_type = struct.unpack("!6s6sH", frame[:14])
    return {
        "destination": mac_text(destination),
        "source": mac_text(source),
        "ether_type": ether_type,
        "protocol": ETHER_TYPES.get(ether_type, "알 수 없음"),
        "payload": frame[14:],
    }


def main() -> None:
    frame = build(
        "ff:ff:ff:ff:ff:ff",
        "02:00:00:00:00:01",
        0x0806,
        b"synthetic ARP payload",
    )
    fields = parse(frame)
    for key, value in fields.items():
        print(f"{key:12}: {value!r}")
    print("프리앰블과 FCS는 보통 NIC가 처리하므로 이 합성 바이트열에는 포함하지 않았습니다.")


if __name__ == "__main__":
    main()
