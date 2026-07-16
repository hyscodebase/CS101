#!/usr/bin/env python3
"""집합 연관 캐시로 라인, 태그, 히트율과 지역성을 관찰한다."""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass, field


@dataclass
class SetAssociativeCache:
    sets: int
    ways: int
    line_size: int
    lines: list[deque[int]] = field(init=False)
    hits: int = 0
    misses: int = 0

    def __post_init__(self) -> None:
        if min(self.sets, self.ways, self.line_size) <= 0:
            raise ValueError("sets, ways, line_size는 양수여야 합니다")
        self.lines = [deque() for _ in range(self.sets)]

    def access(self, address: int) -> tuple[bool, int, int]:
        block = address // self.line_size
        set_index = block % self.sets
        tag = block // self.sets
        cache_set = self.lines[set_index]
        if tag in cache_set:
            self.hits += 1
            cache_set.remove(tag)
            cache_set.append(tag)  # 가장 최근 사용한 태그를 오른쪽에 둔다.
            return True, set_index, tag

        self.misses += 1
        if len(cache_set) == self.ways:
            cache_set.popleft()  # LRU 교체
        cache_set.append(tag)
        return False, set_index, tag

    @property
    def hit_rate(self) -> float:
        total = self.hits + self.misses
        return self.hits / total if total else 0.0


def run_trace(name: str, addresses: list[int]) -> None:
    cache = SetAssociativeCache(sets=4, ways=2, line_size=4)
    print(f"\n=== {name} ===")
    for address in addresses:
        hit, set_index, tag = cache.access(address)
        print(f"address={address:>2} block={address // 4:>2} set={set_index} tag={tag} -> {'HIT' if hit else 'MISS'}")
    print(f"hits={cache.hits}, misses={cache.misses}, hit_rate={cache.hit_rate:.1%}")


def main() -> None:
    # 한 라인은 4바이트: 0을 가져오면 1,2,3도 같이 들어왔다고 가정한다.
    run_trace("공간 지역성: 인접 주소", list(range(16)))
    run_trace("시간 지역성: 같은 작은 구간 반복", [0, 1, 2, 3] * 4)
    run_trace("큰 보폭과 충돌", [0, 16, 32, 48] * 3)


if __name__ == "__main__":
    main()
