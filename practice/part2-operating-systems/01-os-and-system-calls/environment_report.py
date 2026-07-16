"""VM/Linux 실습 전, 변경 없이 실행 환경의 단서만 보고한다."""

from __future__ import annotations

import os
import platform
import shutil
import sys
from pathlib import Path


def read_if_present(path: Path) -> str | None:
    try:
        return path.read_text(encoding="utf-8", errors="replace").strip()
    except (OSError, PermissionError):
        return None


def main() -> None:
    print("[기본 환경]")
    print(f"OS          : {platform.system()} {platform.release()}")
    print(f"machine     : {platform.machine()}")
    print(f"CPU logical : {os.cpu_count()}")
    print(f"Python      : {platform.python_version()}")
    print(f"executable  : {sys.executable}")

    print("\n[도구 존재 여부]")
    for command in ("strace", "cc", "docker", "podman"):
        print(f"{command:7} : {shutil.which(command) or 'not found'}")

    print("\n[격리 환경 단서 - 확정 판정이 아님]")
    clues: list[str] = []
    cgroup = read_if_present(Path("/proc/1/cgroup"))
    if cgroup and any(word in cgroup.lower() for word in ("docker", "container", "kubepods")):
        clues.append("/proc/1/cgroup에 컨테이너 관련 문자열이 있음")
    if Path("/.dockerenv").exists():
        clues.append("/.dockerenv가 있음")
    if os.environ.get("container"):
        clues.append("container 환경 변수가 있음")
    if not clues:
        clues.append("뚜렷한 컨테이너 단서를 찾지 못함")
    for clue in clues:
        print(f"- {clue}")
    print("\n이 프로그램은 설치·설정·파일 변경을 수행하지 않았습니다.")


if __name__ == "__main__":
    main()
