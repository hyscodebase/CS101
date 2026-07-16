"""FCFS, SJF, Round Robin을 같은 작업 집합으로 비교한다."""

from __future__ import annotations

import argparse
from collections import deque
from dataclasses import dataclass


@dataclass(frozen=True)
class Job:
    name: str
    burst: int


JOBS = [Job("A", 6), Job("B", 2), Job("C", 4), Job("D", 1)]


def non_preemptive(jobs: list[Job], shortest_first: bool) -> list[tuple[str, int, int]]:
    order = sorted(jobs, key=lambda job: job.burst) if shortest_first else jobs
    now = 0
    timeline: list[tuple[str, int, int]] = []
    for job in order:
        timeline.append((job.name, now, now + job.burst))
        now += job.burst
    return timeline


def round_robin(jobs: list[Job], quantum: int) -> list[tuple[str, int, int]]:
    if quantum <= 0:
        raise ValueError("quantum must be positive")
    queue = deque((job.name, job.burst) for job in jobs)
    timeline: list[tuple[str, int, int]] = []
    now = 0
    while queue:
        name, remaining = queue.popleft()
        used = min(remaining, quantum)
        timeline.append((name, now, now + used))
        now += used
        if remaining > used:
            queue.append((name, remaining - used))
    return timeline


def show(title: str, jobs: list[Job], timeline: list[tuple[str, int, int]]) -> None:
    completion: dict[str, int] = {}
    first_run: dict[str, int] = {}
    for name, start, end in timeline:
        first_run.setdefault(name, start)
        completion[name] = end
    print(f"\n[{title}]")
    print("timeline:", " | ".join(f"{name}:{start}-{end}" for name, start, end in timeline))
    waits: list[int] = []
    for job in jobs:
        turnaround = completion[job.name]  # 모든 작업은 시각 0에 도착
        waiting = turnaround - job.burst
        waits.append(waiting)
        print(
            f"{job.name}: response={first_run[job.name]:2}, "
            f"waiting={waiting:2}, turnaround={turnaround:2}"
        )
    print(f"average waiting={sum(waits) / len(waits):.2f}; slices={len(timeline)}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--algorithm", choices=("all", "fcfs", "sjf", "rr"), default="all")
    parser.add_argument("--quantum", type=int, default=2)
    args = parser.parse_args()

    if args.algorithm in ("all", "fcfs"):
        show("FCFS", JOBS, non_preemptive(JOBS, shortest_first=False))
    if args.algorithm in ("all", "sjf"):
        show("SJF", JOBS, non_preemptive(JOBS, shortest_first=True))
    if args.algorithm in ("all", "rr"):
        show(f"RR quantum={args.quantum}", JOBS, round_robin(JOBS, args.quantum))


if __name__ == "__main__":
    main()
