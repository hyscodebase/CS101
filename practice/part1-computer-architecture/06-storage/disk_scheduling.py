#!/usr/bin/env python3
"""여섯 가지 디스크 스케줄링 정책의 경로와 헤드 이동을 비교한다."""

from __future__ import annotations

import argparse
from collections.abc import Callable


def movement(head: int, path: list[int]) -> int:
    positions = [head, *path]
    return sum(abs(right - left) for left, right in zip(positions, positions[1:]))


def fcfs(requests: list[int], head: int, maximum: int, direction: str) -> list[int]:
    return requests.copy()


def sstf(requests: list[int], head: int, maximum: int, direction: str) -> list[int]:
    remaining = requests.copy()
    path: list[int] = []
    current = head
    while remaining:
        target = min(remaining, key=lambda request: (abs(request - current), request))
        remaining.remove(target)
        path.append(target)
        current = target
    return path


def split(requests: list[int], head: int) -> tuple[list[int], list[int]]:
    lower = sorted((request for request in requests if request < head))
    upper = sorted((request for request in requests if request >= head))
    return lower, upper


def scan(requests: list[int], head: int, maximum: int, direction: str) -> list[int]:
    lower, upper = split(requests, head)
    if direction == "up":
        return upper + ([] if upper and upper[-1] == maximum else [maximum]) + list(reversed(lower))
    return list(reversed(lower)) + ([] if lower and lower[0] == 0 else [0]) + upper


def cscan(requests: list[int], head: int, maximum: int, direction: str) -> list[int]:
    lower, upper = split(requests, head)
    if direction == "up":
        boundary = ([] if upper and upper[-1] == maximum else [maximum]) + [0]
        return upper + boundary + lower
    boundary = ([] if lower and lower[0] == 0 else [0]) + [maximum]
    return list(reversed(lower)) + boundary + list(reversed(upper))


def look(requests: list[int], head: int, maximum: int, direction: str) -> list[int]:
    lower, upper = split(requests, head)
    return upper + list(reversed(lower)) if direction == "up" else list(reversed(lower)) + upper


def clook(requests: list[int], head: int, maximum: int, direction: str) -> list[int]:
    lower, upper = split(requests, head)
    return upper + lower if direction == "up" else list(reversed(lower)) + list(reversed(upper))


def main() -> None:
    parser = argparse.ArgumentParser(description="디스크 헤드 스케줄링 비교")
    parser.add_argument("--head", type=int, default=50)
    parser.add_argument("--max-track", type=int, default=199)
    parser.add_argument("--direction", choices=("up", "down"), default="up")
    parser.add_argument("--requests", type=int, nargs="+", default=[95, 180, 34, 119, 11, 123, 62, 64])
    args = parser.parse_args()
    if not 0 <= args.head <= args.max_track:
        parser.error("head는 트랙 범위 안이어야 합니다")
    if any(request < 0 or request > args.max_track for request in args.requests):
        parser.error("모든 요청은 트랙 범위 안이어야 합니다")

    algorithms: list[tuple[str, Callable[[list[int], int, int, str], list[int]]]] = [
        ("FCFS", fcfs),
        ("SSTF", sstf),
        ("SCAN", scan),
        ("C-SCAN", cscan),
        ("LOOK", look),
        ("C-LOOK", clook),
    ]
    print(f"head={args.head}, tracks=0..{args.max_track}, direction={args.direction}")
    print(f"requests={args.requests}\n")
    for name, algorithm in algorithms:
        path = algorithm(args.requests, args.head, args.max_track, args.direction)
        print(f"{name:<6} movement={movement(args.head, path):>4} path: {args.head} -> " + " -> ".join(map(str, path)))
    print("\nSCAN/C-SCAN 경로에는 물리적 끝과 순환 점프도 포함되어 이동량에 계산됩니다.")


if __name__ == "__main__":
    main()
