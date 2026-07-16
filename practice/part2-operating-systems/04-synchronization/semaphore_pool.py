"""카운팅 세마포어로 동시에 사용하는 자원 수를 제한한다."""

from __future__ import annotations

import threading
import time


def main() -> None:
    capacity = 2
    permits = threading.Semaphore(capacity)
    state_lock = threading.Lock()
    active = 0
    peak = 0

    def use_resource(worker_id: int) -> None:
        nonlocal active, peak
        with permits:
            with state_lock:
                active += 1
                peak = max(peak, active)
                print(f"worker-{worker_id} enter; active={active}")
            time.sleep(0.02)
            with state_lock:
                active -= 1
                print(f"worker-{worker_id} leave; active={active}")

    threads = [threading.Thread(target=use_resource, args=(number,)) for number in range(6)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join(timeout=3)
    if any(thread.is_alive() for thread in threads):
        raise RuntimeError("worker did not finish")
    print(f"capacity={capacity}, observed peak={peak}")
    assert peak <= capacity


if __name__ == "__main__":
    main()
