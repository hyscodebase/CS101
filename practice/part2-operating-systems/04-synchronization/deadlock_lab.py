"""영구 정지 없이 원형 대기를 재현하고 순서화로 예방한다."""

from __future__ import annotations

import threading


def timeout_demo() -> list[str]:
    left = threading.Lock()
    right = threading.Lock()
    barrier = threading.Barrier(2)
    results: list[str] = []
    results_lock = threading.Lock()

    def worker(name: str, first: threading.Lock, second: threading.Lock) -> None:
        with first:
            barrier.wait(timeout=1)
            acquired = second.acquire(timeout=0.1)
            if acquired:
                second.release()
            with results_lock:
                results.append(f"{name}:{'acquired' if acquired else 'timeout/recover'}")

    threads = [
        threading.Thread(target=worker, args=("A", left, right)),
        threading.Thread(target=worker, args=("B", right, left)),
    ]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join(timeout=2)
    if any(thread.is_alive() for thread in threads):
        raise RuntimeError("timeout recovery failed")
    return sorted(results)


def ordered_demo() -> list[str]:
    resources = {1: threading.Lock(), 2: threading.Lock()}
    completed: list[str] = []

    def worker(name: str, wanted: tuple[int, int]) -> None:
        first, second = sorted(wanted)  # 전역 자원 번호 순서: 원형 대기 제거
        with resources[first]:
            with resources[second]:
                completed.append(name)

    threads = [
        threading.Thread(target=worker, args=("A", (1, 2))),
        threading.Thread(target=worker, args=("B", (2, 1))),
    ]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join(timeout=2)
    if any(thread.is_alive() for thread in threads):
        raise RuntimeError("ordered locking unexpectedly stalled")
    return completed


def main() -> None:
    print("opposite lock order + timeout detection:", timeout_demo())
    print("global lock order prevention, completed:", ordered_demo())
    print("prevention broke the circular-wait condition")


if __name__ == "__main__":
    main()
