"""부모-자식 프로세스의 PID/PPID와 IPC 파이프를 관찰한다."""

from __future__ import annotations

import multiprocessing as mp
import os


def child(label: str, connection: object) -> None:
    message = {
        "label": label,
        "pid": os.getpid(),
        "ppid": os.getppid(),
    }
    connection.send(message)  # type: ignore[attr-defined]
    connection.close()  # type: ignore[attr-defined]


def main() -> None:
    context = mp.get_context("spawn")
    children: list[mp.Process] = []
    receivers: list[object] = []
    print(f"parent pid={os.getpid()} ppid={os.getppid()}")

    for number in range(3):
        receiver, sender = context.Pipe(duplex=False)
        process = context.Process(target=child, args=(f"child-{number}", sender))
        process.start()
        sender.close()
        children.append(process)
        receivers.append(receiver)

    messages = [receiver.recv() for receiver in receivers]  # type: ignore[attr-defined]
    for process, receiver in zip(children, receivers):
        receiver.close()  # type: ignore[attr-defined]
        process.join(timeout=5)
        if process.exitcode != 0:
            raise RuntimeError(f"child {process.pid} failed: {process.exitcode}")

    for message in sorted(messages, key=lambda item: item["label"]):
        relation = "matches parent" if message["ppid"] == os.getpid() else "launcher differs"
        print(f"{message['label']}: pid={message['pid']} ppid={message['ppid']} ({relation})")
    print("messages crossed a Pipe; ordinary process memory was not shared")


if __name__ == "__main__":
    main()
