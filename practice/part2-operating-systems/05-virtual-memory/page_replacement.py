"""FIFO, 2차 기회, LRU, OPT 페이지 교체 알고리즘 비교."""

from __future__ import annotations

import argparse
from collections import deque


DEFAULT_REFERENCES = [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]


def fifo(refs: list[int], capacity: int) -> tuple[int, list[list[int]]]:
    frames: deque[int] = deque()
    faults = 0
    trace: list[list[int]] = []
    for page in refs:
        if page not in frames:
            faults += 1
            if len(frames) == capacity:
                frames.popleft()
            frames.append(page)
        trace.append(list(frames))
    return faults, trace


def second_chance(refs: list[int], capacity: int) -> tuple[int, list[list[int]]]:
    frames: deque[int] = deque()
    referenced: dict[int, int] = {}
    faults = 0
    trace: list[list[int]] = []
    for page in refs:
        if page in frames:
            referenced[page] = 1
        else:
            faults += 1
            if len(frames) == capacity:
                while referenced[frames[0]] == 1:
                    candidate = frames.popleft()
                    referenced[candidate] = 0
                    frames.append(candidate)
                victim = frames.popleft()
                referenced.pop(victim)
            frames.append(page)
            referenced[page] = 1
        trace.append(list(frames))
    return faults, trace


def lru(refs: list[int], capacity: int) -> tuple[int, list[list[int]]]:
    recency: list[int] = []
    faults = 0
    trace: list[list[int]] = []
    for page in refs:
        if page in recency:
            recency.remove(page)
        else:
            faults += 1
            if len(recency) == capacity:
                recency.pop(0)
        recency.append(page)
        trace.append(recency.copy())
    return faults, trace


def optimal(refs: list[int], capacity: int) -> tuple[int, list[list[int]]]:
    frames: list[int] = []
    faults = 0
    trace: list[list[int]] = []
    for index, page in enumerate(refs):
        if page not in frames:
            faults += 1
            if len(frames) == capacity:
                future = refs[index + 1 :]
                distances = {
                    resident: future.index(resident) if resident in future else float("inf")
                    for resident in frames
                }
                victim = max(frames, key=lambda resident: distances[resident])
                frames.remove(victim)
            frames.append(page)
        trace.append(frames.copy())
    return faults, trace


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--frames", type=int, default=3)
    parser.add_argument("--references", default=",".join(map(str, DEFAULT_REFERENCES)))
    args = parser.parse_args()
    if args.frames <= 0:
        parser.error("--frames must be positive")
    refs = [int(value.strip()) for value in args.references.split(",") if value.strip()]
    if not refs:
        parser.error("--references must not be empty")

    print(f"references={refs}, capacity={args.frames}")
    algorithms = (("FIFO", fifo), ("Second chance", second_chance), ("LRU", lru), ("OPT", optimal))
    for name, algorithm in algorithms:
        faults, trace = algorithm(refs, args.frames)
        snapshots = " ".join("[" + ",".join(map(str, frame)) + "]" for frame in trace)
        print(f"{name:13}: faults={faults:2} {snapshots}")


if __name__ == "__main__":
    main()
