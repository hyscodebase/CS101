"""자식 프로세스의 생성-실행/대기-종료 전이를 poll로 관찰한다."""

from __future__ import annotations

import subprocess
import sys
import time


def main() -> None:
    code = "import os,time; print(f'child started pid={os.getpid()}', flush=True); time.sleep(0.25); print('child exiting', flush=True)"
    process = subprocess.Popen(
        [sys.executable, "-c", code],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    print(f"created pid={process.pid}; poll={process.poll()} (None means alive)")
    time.sleep(0.08)
    print(f"while child waits on timer; poll={process.poll()}")
    stdout, stderr = process.communicate(timeout=3)
    print(f"after wait/collection; poll={process.poll()} returncode={process.returncode}")
    print("child output:")
    print(stdout.rstrip())
    if stderr:
        print(stderr.rstrip(), file=sys.stderr)
    if process.returncode != 0:
        raise SystemExit(process.returncode)


if __name__ == "__main__":
    main()
