#!/usr/bin/env python3
"""대역폭, 처리율, goodput, 지연, 손실을 숫자로 비교한다."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Transfer:
    packets: int
    payload_bytes: int
    header_bytes: int
    capacity_bps: int
    round_trip_seconds: float
    loss_rate: float

    def report(self) -> dict[str, float]:
        packet_bytes = self.payload_bytes + self.header_bytes
        offered_bits = self.packets * packet_bytes * 8
        serialization = offered_bits / self.capacity_bps
        elapsed = serialization + self.round_trip_seconds
        delivered_packets = self.packets - round(self.packets * self.loss_rate)
        wire_throughput = offered_bits / elapsed
        useful_bits = delivered_packets * self.payload_bytes * 8
        goodput = useful_bits / elapsed
        return {
            "elapsed_s": elapsed,
            "delivered": float(delivered_packets),
            "wire_mbps": wire_throughput / 1_000_000,
            "goodput_mbps": goodput / 1_000_000,
            "loss_percent": 100 * (self.packets - delivered_packets) / self.packets,
            "utilization_percent": 100 * wire_throughput / self.capacity_bps,
        }


def show(name: str, transfer: Transfer) -> None:
    report = transfer.report()
    print(f"\n[{name}] 명목 대역폭: {transfer.capacity_bps / 1_000_000:.1f} Mbps")
    print(f"전달/송신 패킷: {int(report['delivered'])}/{transfer.packets}")
    print(f"전체 경과: {report['elapsed_s']:.4f} s")
    print(f"선로 처리율: {report['wire_mbps']:.2f} Mbps")
    print(f"응용 goodput: {report['goodput_mbps']:.2f} Mbps")
    print(f"손실률: {report['loss_percent']:.1f}%")
    print(f"링크 이용률: {report['utilization_percent']:.1f}%")


def main() -> None:
    baseline = Transfer(1000, 1200, 64, 100_000_000, 0.040, 0.02)
    long_delay = Transfer(1000, 1200, 64, 100_000_000, 0.300, 0.02)
    more_headers = Transfer(1000, 1200, 300, 100_000_000, 0.040, 0.02)

    show("기준", baseline)
    show("같은 대역폭, 더 긴 RTT", long_delay)
    show("같은 payload, 더 큰 헤더", more_headers)
    print("\n핵심: bandwidth는 용량, throughput은 실제 전송률, goodput은 유용한 payload 전송률이다.")


if __name__ == "__main__":
    main()
