"""의도적으로 만든 읽기-수정-쓰기 경쟁과 Lock 해결을 비교한다."""

from __future__ import annotations

import threading
from dataclasses import dataclass


@dataclass
class Counter:
    value: int = 0


def unsafe_worker(counter: Counter, rounds: int, barrier: threading.Barrier) -> None:
    for _ in range(rounds):
        snapshot = counter.value
        barrier.wait()  # 두 스레드가 같은 옛 값을 읽도록 강제
        counter.value = snapshot + 1
        barrier.wait()  # 다음 반복 전에 둘 다 쓰기를 마침


def safe_worker(counter: Counter, rounds: int, lock: threading.Lock) -> None:
    for _ in range(rounds):
        with lock:
            counter.value = counter.value + 1


def main() -> None:
    rounds = 1_000
    unsafe = Counter()
    barrier = threading.Barrier(2)
    racers = [threading.Thread(target=unsafe_worker, args=(unsafe, rounds, barrier)) for _ in range(2)]
    for thread in racers:
        thread.start()
    for thread in racers:
        thread.join()
    print(f"without lock: expected={rounds * 2}, actual={unsafe.value}, lost={rounds * 2 - unsafe.value}")

    safe = Counter()
    lock = threading.Lock()
    workers = [threading.Thread(target=safe_worker, args=(safe, rounds, lock)) for _ in range(2)]
    for thread in workers:
        thread.start()
    for thread in workers:
        thread.join()
    print(f"with lock   : expected={rounds * 2}, actual={safe.value}, lost={rounds * 2 - safe.value}")


if __name__ == "__main__":
    main()
