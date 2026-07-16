"""strace가 없어도 Python 수준에서 파일 관련 감사 이벤트를 관찰한다."""

from __future__ import annotations

import os
import sys
import tempfile
from pathlib import Path


EVENTS: list[tuple[str, tuple[object, ...]]] = []


def audit(event: str, args: tuple[object, ...]) -> None:
    if event in {"open", "os.remove", "os.rename", "os.listdir"}:
        EVENTS.append((event, args))


def main() -> None:
    sys.addaudithook(audit)
    with tempfile.TemporaryDirectory(prefix="cs101-audit-") as directory:
        path = Path(directory) / "note.txt"
        path.write_text("user call -> runtime -> kernel service\n", encoding="utf-8")
        text = path.read_text(encoding="utf-8")
        names = os.listdir(directory)
        print(f"application result: {text.strip()!r}, entries={names}")

    print("\nobserved Python audit events:")
    for number, (event, args) in enumerate(EVENTS, 1):
        safe_args = tuple(Path(arg).name if isinstance(arg, str) and "/" in arg else arg for arg in args)
        print(f"{number:02}: {event:10} {safe_args}")
    print("\n주의: 감사 이벤트는 실제 커널 시스템 콜의 완전한 목록이 아닙니다.")


if __name__ == "__main__":
    main()
