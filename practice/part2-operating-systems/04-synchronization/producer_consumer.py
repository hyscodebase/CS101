"""유한 버퍼 Queue로 생산자-소비자와 종료 신호를 구현한다."""

from __future__ import annotations

import queue
import threading
import time


SENTINEL = object()


def producer(buffer: queue.Queue[object], count: int) -> None:
    for number in range(count):
        item = f"item-{number}"
        buffer.put(item)  # 가득 찼다면 빈칸이 생길 때까지 대기
        print(f"produce {item}; buffered={buffer.qsize()}")
        time.sleep(0.005)
    buffer.put(SENTINEL)


def consumer(buffer: queue.Queue[object], consumed: list[str]) -> None:
    while True:
        item = buffer.get()  # 비었다면 데이터가 올 때까지 대기
        try:
            if item is SENTINEL:
                return
            consumed.append(str(item))
            print(f"consume {item}; buffered={buffer.qsize()}")
            time.sleep(0.01)
        finally:
            buffer.task_done()


def main() -> None:
    buffer: queue.Queue[object] = queue.Queue(maxsize=2)
    consumed: list[str] = []
    producer_thread = threading.Thread(target=producer, args=(buffer, 6), name="producer")
    consumer_thread = threading.Thread(target=consumer, args=(buffer, consumed), name="consumer")
    consumer_thread.start()
    producer_thread.start()
    producer_thread.join(timeout=3)
    buffer.join()
    consumer_thread.join(timeout=3)
    if producer_thread.is_alive() or consumer_thread.is_alive():
        raise RuntimeError("threads did not finish")
    print(f"consumed in FIFO order: {consumed}")


if __name__ == "__main__":
    main()
