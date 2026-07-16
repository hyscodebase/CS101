#!/usr/bin/env python3
"""작은 계층 헤더를 붙였다 떼며 캡슐화를 관찰한다."""

from dataclasses import dataclass
import struct


@dataclass(frozen=True)
class Layer:
    name: str
    protocol_id: int

    def encapsulate(self, payload: bytes) -> bytes:
        # 실습 헤더: 프로토콜 ID 1바이트 + 페이로드 길이 2바이트
        return struct.pack("!BH", self.protocol_id, len(payload)) + payload

    def decapsulate(self, packet: bytes) -> bytes:
        protocol_id, payload_length = struct.unpack("!BH", packet[:3])
        payload = packet[3:]
        if protocol_id != self.protocol_id:
            raise ValueError(f"{self.name}: 프로토콜 ID가 다릅니다")
        if payload_length != len(payload):
            raise ValueError(f"{self.name}: 길이 필드가 실제 데이터와 다릅니다")
        return payload


def main() -> None:
    message = "안녕, 네트워크!".encode("utf-8")
    # 응용 데이터가 전송 -> 인터넷 -> 링크 계층 순으로 내려간다.
    layers = [
        Layer("전송(TCP 역할)", 6),
        Layer("인터넷(IPv4 역할)", 4),
        Layer("링크(Ethernet 역할)", 1),
    ]

    packet = message
    print(f"응용 데이터: {len(packet):2} bytes | {packet!r}")
    for layer in layers:
        packet = layer.encapsulate(packet)
        print(f"{layer.name:18} 캡슐화: {len(packet):2} bytes | {packet.hex(' ')}")

    print("\n목적지에서 역캡슐화")
    for layer in reversed(layers):
        packet = layer.decapsulate(packet)
        print(f"{layer.name:18} 제거 후: {len(packet):2} bytes")

    assert packet == message
    print("복원된 메시지:", packet.decode("utf-8"))


if __name__ == "__main__":
    main()
