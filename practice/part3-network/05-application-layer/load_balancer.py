#!/usr/bin/env python3
"""라운드 로빈, 최소 연결, 가중 라운드 로빈 선택을 비교한다."""

from dataclasses import dataclass
from itertools import cycle


@dataclass
class Backend:
    name: str
    weight: int = 1
    connections: int = 0
    healthy: bool = True


def healthy(backends: list[Backend]) -> list[Backend]:
    result = [backend for backend in backends if backend.healthy]
    if not result:
        raise RuntimeError("사용 가능한 백엔드가 없습니다")
    return result


def round_robin(backends: list[Backend], count: int) -> list[str]:
    iterator = cycle(healthy(backends))
    return [next(iterator).name for _ in range(count)]


def least_connections(backends: list[Backend]) -> str:
    return min(healthy(backends), key=lambda backend: (backend.connections, backend.name)).name


def weighted_round_robin(backends: list[Backend], count: int) -> list[str]:
    pool = [
        backend
        for backend in healthy(backends)
        for _ in range(backend.weight)
    ]
    iterator = cycle(pool)
    return [next(iterator).name for _ in range(count)]


def main() -> None:
    backends = [
        Backend("app1", weight=4, connections=7),
        Backend("app2", weight=2, connections=1),
        Backend("app3", weight=1, connections=3),
        Backend("app4", weight=9, connections=0, healthy=False),
    ]
    print("round robin (7) :", round_robin(backends, 7))
    print("least connection:", least_connections(backends))
    weighted = weighted_round_robin(backends, 14)
    print("weighted 4:2:1  :", weighted)
    print("distribution    :", {name: weighted.count(name) for name in sorted(set(weighted))})
    print("\n비정상 app4는 선택에서 제외했습니다. 실제 시스템은 능동/수동 health check가 필요합니다.")
    print("L4는 IP·포트 등을, L7은 URI·헤더·쿠키 같은 응용 정보를 분배 기준으로 쓸 수 있습니다.")


if __name__ == "__main__":
    main()
