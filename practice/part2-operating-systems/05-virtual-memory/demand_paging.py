"""LRU 요구 페이징으로 지역성이 폴트율에 주는 영향을 비교한다."""

from __future__ import annotations


def simulate(references: list[int], capacity: int) -> tuple[int, list[str]]:
    frames: list[int] = []  # 오래 사용하지 않은 페이지가 앞
    faults = 0
    trace: list[str] = []
    for page in references:
        if page in frames:
            frames.remove(page)
            frames.append(page)
            event = "hit  "
        else:
            faults += 1
            victim = frames.pop(0) if len(frames) == capacity else None
            frames.append(page)
            event = f"fault victim={victim}"
        trace.append(f"page={page} {event:15} frames={frames}")
    return faults, trace


def main() -> None:
    cases = {
        "local working set": [1, 2, 3, 1, 2, 3, 1, 2, 3, 1, 2, 3],
        "larger scan": [1, 2, 3, 4, 5, 1, 2, 3, 4, 5, 1, 2],
    }
    capacity = 3
    for name, references in cases.items():
        faults, trace = simulate(references, capacity)
        print(f"\n[{name}] frames={capacity}")
        for line in trace:
            print(line)
        print(f"faults={faults}/{len(references)} rate={faults / len(references):.1%}")
    print("\n두 번째 참조열의 작업 집합(5)이 프레임(3)보다 커 교체가 반복된다.")


if __name__ == "__main__":
    main()
