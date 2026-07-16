#!/usr/bin/env python3
"""진법, 고정 폭 정수, 2의 보수와 오버플로를 관찰한다."""

from __future__ import annotations

import argparse


def encode_twos_complement(value: int, bits: int) -> int:
    minimum, maximum = -(1 << (bits - 1)), (1 << (bits - 1)) - 1
    if not minimum <= value <= maximum:
        raise ValueError(f"{value}는 {bits}비트 부호 있는 범위 [{minimum}, {maximum}] 밖입니다")
    return value & ((1 << bits) - 1)


def decode_twos_complement(pattern: int, bits: int) -> int:
    mask = (1 << bits) - 1
    pattern &= mask
    sign_bit = 1 << (bits - 1)
    return pattern - (1 << bits) if pattern & sign_bit else pattern


def wrapped_add(left: int, right: int, bits: int) -> tuple[int, int, bool]:
    """비트 패턴, 부호 있는 결과, signed overflow 여부를 반환한다."""
    mask = (1 << bits) - 1
    pattern = (left + right) & mask
    result = decode_twos_complement(pattern, bits)
    overflow = (left >= 0 and right >= 0 and result < 0) or (
        left < 0 and right < 0 and result >= 0
    )
    return pattern, result, overflow


def main() -> None:
    parser = argparse.ArgumentParser(description="2의 보수 실습")
    parser.add_argument("--bits", type=int, default=8)
    parser.add_argument("--value", type=int, default=-5)
    args = parser.parse_args()
    if args.bits < 2:
        parser.error("bits는 2 이상이어야 합니다")

    try:
        pattern = encode_twos_complement(args.value, args.bits)
    except ValueError as error:
        parser.error(str(error))
    width = (args.bits + 3) // 4
    print(f"value={args.value}, width={args.bits} bits")
    print(f"binary={pattern:0{args.bits}b}")
    print(f"hex=0x{pattern:0{width}X}")
    print(f"unsigned interpretation={pattern}")
    print(f"signed interpretation={decode_twos_complement(pattern, args.bits)}")

    maximum = (1 << (args.bits - 1)) - 1
    wrapped, signed, overflow = wrapped_add(maximum, 1, args.bits)
    print(f"\n{maximum} + 1 -> bits={wrapped:0{args.bits}b}, signed={signed}, overflow={overflow}")

    print("\n십진수 0..15의 2진/16진 대응")
    for value in range(16):
        print(f"{value:2d} -> {value:04b} -> {value:X}")


if __name__ == "__main__":
    main()
