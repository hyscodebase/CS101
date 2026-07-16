#!/usr/bin/env python3
"""I/O 동시성과 CPU 병렬성의 비용/효과를 짧게 비교한다."""

from __future__ import annotations

import concurrent.futures
import math
import os
import time


def fake_io(delay: float) -> float:
    time.sleep(delay)
    return delay


def count_primes(limit: int) -> int:
    count = 0
    for number in range(2, limit):
        is_prime = True
        for divisor in range(2, math.isqrt(number) + 1):
            if number % divisor == 0:
                is_prime = False
                break
        count += is_prime
    return count


def timed(function) -> tuple[object, float]:
    start = time.perf_counter()
    result = function()
    return result, time.perf_counter() - start


def main() -> None:
    print(f"os.cpu_count() reports {os.cpu_count()} logical processor(s)")

    delays = [0.04] * 6
    sequential_io, seq_io_time = timed(lambda: [fake_io(delay) for delay in delays])
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        threaded_io, thread_io_time = timed(lambda: list(pool.map(fake_io, delays)))
    assert sequential_io == threaded_io
    print(f"I/O wait: sequential={seq_io_time:.3f}s, 3 threads={thread_io_time:.3f}s")

    tasks = [28_000, 28_500]
    sequential_cpu, seq_cpu_time = timed(lambda: [count_primes(limit) for limit in tasks])
    workers = min(2, os.cpu_count() or 1)
    try:
        with concurrent.futures.ProcessPoolExecutor(max_workers=workers) as pool:
            parallel_cpu, process_time = timed(lambda: list(pool.map(count_primes, tasks)))
        assert sequential_cpu == parallel_cpu
        print(f"CPU work: sequential={seq_cpu_time:.3f}s, {workers} processes={process_time:.3f}s")
        print("작은 작업에서는 프로세스 생성/전송 비용이 이득보다 클 수 있습니다.")
    except (OSError, RuntimeError) as error:
        print(f"이 환경에서는 프로세스 풀을 만들 수 없어 순차 결과만 확인했습니다: {error}")
    print(f"prime counts={sequential_cpu}")


if __name__ == "__main__":
    main()
