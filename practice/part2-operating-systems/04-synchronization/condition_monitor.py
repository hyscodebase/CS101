"""공유 상태와 조건 변수를 감싼 작은 bounded-buffer 모니터."""

from __future__ import annotations

from collections import deque
import threading


class BoundedBuffer:
    def __init__(self, capacity: int) -> None:
        self._capacity = capacity
        self._items: deque[int] = deque()
        self._condition = threading.Condition()

    def put(self, item: int) -> None:
        with self._condition:
            while len(self._items) >= self._capacity:
                self._condition.wait()
            self._items.append(item)
            print(f"put {item}; size={len(self._items)}")
            self._condition.notify_all()

    def get(self) -> int:
        with self._condition:
            while not self._items:
                self._condition.wait()
            item = self._items.popleft()
            print(f"get {item}; size={len(self._items)}")
            self._condition.notify_all()
            return item


def main() -> None:
    monitor = BoundedBuffer(capacity=2)
    received: list[int] = []

    def produce() -> None:
        for item in range(5):
            monitor.put(item)

    def consume() -> None:
        for _ in range(5):
            received.append(monitor.get())

    consumer = threading.Thread(target=consume)
    producer = threading.Thread(target=produce)
    consumer.start()
    producer.start()
    producer.join(timeout=3)
    consumer.join(timeout=3)
    if producer.is_alive() or consumer.is_alive():
        raise RuntimeError("monitor example timed out")
    print(f"received={received}")
    assert received == list(range(5))


if __name__ == "__main__":
    main()
