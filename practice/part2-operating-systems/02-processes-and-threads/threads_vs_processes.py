"""스레드의 공유와 프로세스의 격리를 작은 실험으로 비교한다."""

from __future__ import annotations

import multiprocessing as mp
import os
import threading


def thread_worker(shared: list[str]) -> None:
    shared.append(f"thread:{threading.get_ident()}")


def process_worker(copied: list[str], result_queue: mp.Queue) -> None:  # type: ignore[type-arg]
    copied.append(f"process:{os.getpid()}")
    result_queue.put((os.getpid(), copied))


def main() -> None:
    thread_list = ["parent"]
    threads = [threading.Thread(target=thread_worker, args=(thread_list,)) for _ in range(3)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    print(f"after threads, parent list has {len(thread_list)} entries: {thread_list}")

    context = mp.get_context("spawn")
    process_list = ["parent"]
    result_queue = context.Queue()
    process = context.Process(target=process_worker, args=(process_list, result_queue))
    process.start()
    child_pid, child_copy = result_queue.get(timeout=3)
    process.join(timeout=3)
    result_queue.close()
    if process.exitcode != 0:
        raise RuntimeError(f"child failed: {process.exitcode}")
    print(f"child {child_pid} saw its list as: {child_copy}")
    print(f"after process, parent list remains: {process_list}")
    print("Queue was explicit IPC; the ordinary list was copied/serialized for spawn")


if __name__ == "__main__":
    main()
