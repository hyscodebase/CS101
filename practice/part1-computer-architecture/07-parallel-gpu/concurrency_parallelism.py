#!/usr/bin/env python3
"""동시성, 병렬성, Amdahl 법칙을 작은 실행으로 구분한다."""

from __future__ import annotations

import asyncio
import time


async def io_job(name: str, delay: float) -> str:
    await asyncio.sleep(delay)  # CPU를 쓰지 않는 동안 다른 작업이 진행된다.
    return name


async def concurrent_io(count: int, delay: float) -> list[str]:
    return await asyncio.gather(*(io_job(f"job-{index}", delay) for index in range(count)))


def sequential_wait(count: int, delay: float) -> list[str]:
    result = []
    for index in range(count):
        time.sleep(delay)
        result.append(f"job-{index}")
    return result


def amdahl_speedup(parallel_fraction: float, processors: int) -> float:
    return 1 / ((1 - parallel_fraction) + parallel_fraction / processors)


def main() -> None:
    count, delay = 5, 0.04
    start = time.perf_counter()
    sequential = sequential_wait(count, delay)
    sequential_time = time.perf_counter() - start

    start = time.perf_counter()
    concurrent = asyncio.run(concurrent_io(count, delay))
    concurrent_time = time.perf_counter() - start
    assert sequential == concurrent

    print("=== 한 스레드 이벤트 루프의 동시성 ===")
    print(f"sequential waits: {sequential_time:.3f}s")
    print(f"concurrent waits: {concurrent_time:.3f}s")
    print("기다림이 겹쳤을 뿐, CPU 계산 다섯 개가 물리적으로 동시에 실행된 것은 아닙니다.\n")

    print("=== Amdahl 법칙: 전체 중 80%만 완전 병렬화 가능 ===")
    for processors in (1, 2, 4, 8, 32, 1024):
        print(f"processors={processors:>4}: maximum speedup={amdahl_speedup(0.8, processors):.2f}x")
    print("프로세서가 무한히 많아져도 직렬 20% 때문에 최대 가속은 5배에 가까워집니다.")


if __name__ == "__main__":
    main()
