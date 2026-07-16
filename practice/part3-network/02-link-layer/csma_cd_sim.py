#!/usr/bin/env python3
"""공유 반이중 Ethernet의 CSMA/CD와 이진 지수 백오프 모형."""

from dataclasses import dataclass
import random


@dataclass
class Host:
    name: str
    ready_at: int = 0
    attempts: int = 0
    sent: bool = False


def simulate(host_count: int = 4, seed: int = 7) -> None:
    rng = random.Random(seed)
    hosts = [Host(chr(ord("A") + index)) for index in range(host_count)]
    slot = 0
    collisions = 0

    while not all(host.sent for host in hosts):
        contenders = [host for host in hosts if not host.sent and host.ready_at <= slot]
        if len(contenders) == 1:
            host = contenders[0]
            host.sent = True
            print(f"slot {slot:2}: {host.name} 전송 성공 (시도 {host.attempts + 1})")
        elif len(contenders) > 1:
            collisions += 1
            names = ", ".join(host.name for host in contenders)
            print(f"slot {slot:2}: 충돌 [{names}] -> jam 후 백오프")
            for host in contenders:
                host.attempts += 1
                exponent = min(host.attempts, 10)
                wait_slots = rng.randrange(0, 2**exponent)
                host.ready_at = slot + 1 + wait_slots
                print(f"          {host.name}: {wait_slots}개 슬롯 대기")
        else:
            print(f"slot {slot:2}: 매체 유휴")
        slot += 1
        if slot > 100:
            raise RuntimeError("시뮬레이션이 예상보다 오래 걸립니다")

    print(f"완료: {slot}개 슬롯, 충돌 {collisions}회")
    print("주의: 현대 스위치 기반 전이중 Ethernet에서는 CSMA/CD를 일반적으로 사용하지 않습니다.")


if __name__ == "__main__":
    simulate()
