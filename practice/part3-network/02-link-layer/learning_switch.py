#!/usr/bin/env python3
"""MAC 학습, 플러딩, 포워딩, 필터링, 에이징을 재현한다."""

from dataclasses import dataclass, field

BROADCAST = "ff:ff:ff:ff:ff:ff"


@dataclass
class LearningSwitch:
    ports: tuple[int, ...]
    age_limit: int = 30
    table: dict[str, tuple[int, int]] = field(default_factory=dict)

    def age(self, now: int) -> None:
        expired = [mac for mac, (_, seen) in self.table.items() if now - seen >= self.age_limit]
        for mac in expired:
            del self.table[mac]

    def receive(self, now: int, in_port: int, source: str, destination: str) -> tuple[str, list[int]]:
        self.age(now)
        self.table[source] = (in_port, now)
        if destination == BROADCAST or destination not in self.table:
            return "플러딩", [port for port in self.ports if port != in_port]
        out_port, _ = self.table[destination]
        if out_port == in_port:
            return "필터링", []
        return "포워딩", [out_port]


def send(switch: LearningSwitch, now: int, port: int, source: str, destination: str) -> None:
    action, outputs = switch.receive(now, port, source, destination)
    print(f"t={now:2} port {port} | {source} -> {destination} | {action}: {outputs}")
    print("   table:", switch.table)


def main() -> None:
    switch = LearningSwitch((1, 2, 3, 4))
    a = "02:00:00:00:00:0a"
    b = "02:00:00:00:00:0b"
    send(switch, 0, 1, a, b)       # B를 몰라 플러딩, A 학습
    send(switch, 2, 3, b, a)       # A를 알아 포트 1로 포워딩, B 학습
    send(switch, 4, 1, a, b)       # B를 알아 포트 3으로 포워딩
    send(switch, 5, 1, a, a)       # 같은 입력 포트이므로 필터링
    send(switch, 40, 2, "02:00:00:00:00:0c", a)  # 기존 항목 에이징 후 플러딩


if __name__ == "__main__":
    main()
