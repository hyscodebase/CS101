"""메모리 페이지를 처음/다시 만질 때 프로세스 fault 통계 변화를 관찰한다."""

from __future__ import annotations

import os
import resource


def counters() -> tuple[int, int]:
    usage = resource.getrusage(resource.RUSAGE_SELF)
    return usage.ru_minflt, usage.ru_majflt


def main() -> None:
    try:
        page_size = os.sysconf("SC_PAGE_SIZE")
    except (AttributeError, OSError, ValueError):
        page_size = 4096
    size = 16 * 1024 * 1024
    before = counters()
    memory = bytearray(size)
    allocated = counters()
    for offset in range(0, size, page_size):
        memory[offset] = (memory[offset] + 1) % 256
    first_touch = counters()
    for offset in range(0, size, page_size):
        memory[offset] = (memory[offset] + 1) % 256
    second_touch = counters()

    def delta(left: tuple[int, int], right: tuple[int, int]) -> str:
        return f"minor={right[0] - left[0]}, major={right[1] - left[1]}"

    print(f"page_size={page_size}, allocation={size // (1024 * 1024)} MiB")
    print("construct bytearray:", delta(before, allocated))
    print("first page touch  :", delta(allocated, first_touch))
    print("second page touch :", delta(first_touch, second_touch))
    print("counts are OS/Python dependent; major faults commonly remain zero")


if __name__ == "__main__":
    main()
