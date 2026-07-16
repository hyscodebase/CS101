"""A minimal in-process Pub/Sub channel using thread-safe queues."""

from __future__ import annotations

from collections import defaultdict
from queue import Queue
from threading import Thread


class PubSub:
    def __init__(self) -> None:
        self.subscribers: dict[str, list[Queue[str]]] = defaultdict(list)

    def subscribe(self, channel: str) -> Queue[str]:
        inbox: Queue[str] = Queue()
        self.subscribers[channel].append(inbox)
        return inbox

    def publish(self, channel: str, message: str) -> int:
        for inbox in self.subscribers[channel]:
            inbox.put(message)
        return len(self.subscribers[channel])


def main() -> None:
    bus = PubSub()
    inbox = bus.subscribe("cs101:events")
    received: list[str] = []

    def subscriber() -> None:
        for _ in range(3):
            received.append(inbox.get(timeout=1))

    worker = Thread(target=subscriber)
    worker.start()
    for message in ("lab-started", "answer-checked", "lab-finished"):
        delivered = bus.publish("cs101:events", message)
        print(f"published {message!r} to {delivered} subscriber(s)")
    worker.join(timeout=2)

    print("received in order:", received)
    assert received == ["lab-started", "answer-checked", "lab-finished"]


if __name__ == "__main__":
    main()
