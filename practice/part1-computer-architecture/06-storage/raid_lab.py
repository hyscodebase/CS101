#!/usr/bin/env python3
"""RAID 레벨의 절충과 XOR 패리티 한 조각 복구를 관찰한다."""

from __future__ import annotations

from functools import reduce
from operator import xor


def xor_blocks(*blocks: bytes) -> bytes:
    if not blocks or len({len(block) for block in blocks}) != 1:
        raise ValueError("길이가 같은 블록이 하나 이상 필요합니다")
    return bytes(reduce(xor, column) for column in zip(*blocks))


def raid_rows(drives: int, size_tb: float) -> list[tuple[str, str, float, str]]:
    return [
        ("RAID 0", "striping", drives * size_tb, "0"),
        ("RAID 1", "mirrored pairs", (drives // 2) * size_tb, "각 mirror 쌍에서 1개"),
        ("RAID 4", "dedicated parity", (drives - 1) * size_tb, "1"),
        ("RAID 5", "distributed parity", (drives - 1) * size_tb, "1"),
        ("RAID 6", "dual parity", (drives - 2) * size_tb, "2"),
        ("RAID 10", "mirror + stripe", (drives // 2) * size_tb, "배치에 따라 여러 개"),
    ]


def main() -> None:
    drives, size_tb = 6, 2.0
    print(f"=== {drives} drives x {size_tb:g} TB (단순 용량 모델) ===")
    print(f"{'level':<8} {'layout':<20} {'usable':>8} {'fault tolerance'}")
    for level, layout, usable, tolerance in raid_rows(drives, size_tb):
        print(f"{level:<8} {layout:<20} {usable:>6.1f}TB  {tolerance}")

    print("\n=== RAID 4/5의 XOR 원리: 한 조각 복구 ===")
    data = [b"CAT!", b"DOG?", b"BIRD"]
    parity = xor_blocks(*data)
    missing_index = 1
    survivors = [block for index, block in enumerate(data) if index != missing_index]
    recovered = xor_blocks(parity, *survivors)
    print("data   :", [block.hex(" ") for block in data])
    print("parity :", parity.hex(" "))
    print(f"missing data[{missing_index}] -> recovered={recovered!r}")
    assert recovered == data[missing_index]

    print("\nRAID는 가용성을 높이지만 실수로 삭제한 파일, 랜섬웨어, 전체 장비 손실의 백업은 아닙니다.")


if __name__ == "__main__":
    main()
