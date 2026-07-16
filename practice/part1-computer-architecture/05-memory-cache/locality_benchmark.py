#!/usr/bin/env python3
"""같은 데이터를 다른 순서로 읽어 지역성의 성능 방향을 관찰한다."""

from __future__ import annotations

import statistics
import time


def sequential(data: bytearray) -> int:
    total = 0
    for value in data:
        total += value
    return total


def strided(data: bytearray, stride: int) -> int:
    total = 0
    # 모든 요소를 한 번씩 읽되, 서로 먼 주소를 먼저 방문한다.
    for offset in range(stride):
        for index in range(offset, len(data), stride):
            total += data[index]
    return total


def benchmark(function, repeats: int = 5) -> tuple[int, float, float]:
    samples: list[float] = []
    answer = 0
    for _ in range(repeats):
        start = time.perf_counter()
        answer = function()
        samples.append(time.perf_counter() - start)
    return answer, min(samples), statistics.median(samples)


def main() -> None:
    data = bytearray((index * 17) & 0xFF for index in range(600_000))
    seq_answer, seq_best, seq_median = benchmark(lambda: sequential(data))
    stride_answer, stride_best, stride_median = benchmark(lambda: strided(data, 64))
    assert seq_answer == stride_answer
    print(f"elements={len(data):,}, checksum={seq_answer}")
    print(f"sequential : best={seq_best:.5f}s median={seq_median:.5f}s")
    print(f"stride=64  : best={stride_best:.5f}s median={stride_median:.5f}s")
    print(f"median ratio(stride/sequential)={stride_median / seq_median:.2f}x")
    print("Python 반복문 비용과 시스템 잡음도 포함됩니다. 방향과 반복 측정에 주목하세요.")


if __name__ == "__main__":
    main()
