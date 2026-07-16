"""CPU/IO 버스트를 이용해 준비 큐와 대기 큐의 상태 전이를 흉내 낸다."""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass, field


@dataclass
class Task:
    name: str
    bursts: deque[tuple[str, int]]
    remaining: int = field(init=False)

    def __post_init__(self) -> None:
        self.remaining = self.bursts[0][1]


def main() -> None:
    tasks = [
        Task("editor", deque((("CPU", 2), ("IO", 2), ("CPU", 1)))),
        Task("compiler", deque((("CPU", 4),))),
        Task("music", deque((("CPU", 1), ("IO", 3), ("CPU", 1)))),
    ]
    ready = deque(tasks)
    waiting: list[Task] = []
    finished: list[str] = []
    tick = 0

    print("policy: Round Robin, quantum=1 tick")
    while ready or waiting:
        # I/O 장치는 CPU와 병행하여 한 틱 진행한다고 단순화한다.
        awakened: list[Task] = []
        for task in waiting:
            task.remaining -= 1
            if task.remaining == 0:
                task.bursts.popleft()
                task.remaining = task.bursts[0][1]
                awakened.append(task)
        for task in awakened:
            waiting.remove(task)
            ready.append(task)

        running = ready.popleft() if ready else None
        before_ready = [task.name for task in ready]
        before_wait = [task.name for task in waiting]
        if running:
            running.remaining -= 1
            action = f"run {running.name}"
            if running.remaining == 0:
                running.bursts.popleft()
                if not running.bursts:
                    finished.append(running.name)
                else:
                    running.remaining = running.bursts[0][1]
                    waiting.append(running)
            else:
                ready.append(running)
        else:
            action = "CPU idle"
        print(
            f"t={tick}: {action:12} | ready(before)={before_ready} "
            f"wait(before)={before_wait} awakened={[task.name for task in awakened]}"
        )
        tick += 1

    print(f"finished order={finished}, elapsed ticks={tick}")


if __name__ == "__main__":
    main()
