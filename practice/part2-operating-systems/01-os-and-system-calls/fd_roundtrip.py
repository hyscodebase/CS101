"""저수준 파일 디스크립터 API로 쓰기-이동-읽기-닫기를 관찰한다."""

from __future__ import annotations

import os
import tempfile
from pathlib import Path


def main() -> None:
    with tempfile.TemporaryDirectory(prefix="cs101-fd-") as directory:
        path = Path(directory) / "message.txt"
        flags = os.O_CREAT | os.O_RDWR | os.O_TRUNC
        fd = os.open(path, flags, 0o600)
        print(f"open  path={path.name!r} -> fd={fd}")
        try:
            payload = "kernel, please store this.\n".encode()
            written = os.write(fd, payload)
            print(f"write requested={len(payload)} returned={written}")

            offset = os.lseek(fd, 0, os.SEEK_SET)
            print(f"lseek -> offset={offset}")
            restored = os.read(fd, 4096)
            print(f"read  returned={len(restored)} bytes: {restored.decode().rstrip()!r}")
            stat = os.fstat(fd)
            print(f"fstat size={stat.st_size} mode={oct(stat.st_mode & 0o777)}")
        finally:
            os.close(fd)
            print("close completed")
        print(f"temporary file exists before cleanup: {path.exists()}")


if __name__ == "__main__":
    main()
