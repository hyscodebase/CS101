#!/usr/bin/env python3
"""Python float(IEEE 754 binary64)의 필드와 반올림 오차를 관찰한다."""

from __future__ import annotations

import math
import struct
from decimal import Decimal
from fractions import Fraction


def binary64_fields(value: float) -> tuple[int, int, int, str]:
    bits = int.from_bytes(struct.pack(">d", value), "big")
    sign = (bits >> 63) & 1
    exponent = (bits >> 52) & 0x7FF
    fraction = bits & ((1 << 52) - 1)
    return sign, exponent, fraction, f"{bits:064b}"


def show(value: float) -> None:
    sign, exponent, fraction, bits = binary64_fields(value)
    unbiased = exponent - 1023 if 0 < exponent < 0x7FF else None
    print(f"value={value!r}")
    print(f"  bits={bits[0]} {bits[1:12]} {bits[12:]}")
    print(f"  sign={sign}, stored_exponent={exponent}, exponent={unbiased}")
    print(f"  fraction=0x{fraction:013x}, exact_ratio={value.as_integer_ratio()}")


def main() -> None:
    for value in (0.1, 0.2, 0.3, 1.5, -2.25):
        show(value)

    left = 0.1 + 0.2
    right = 0.3
    print("\n=== 비교 ===")
    print(f"0.1 + 0.2 = {left:.17f}")
    print(f"0.3       = {right:.17f}")
    print(f"== : {left == right}")
    print(f"math.isclose: {math.isclose(left, right)}")
    print(f"absolute error: {abs(left - right):.20g}")

    print("\n=== 목적에 맞는 표현 ===")
    print(f"Decimal from strings: {Decimal('0.1') + Decimal('0.2')}")
    print(f"Fraction exact: {Fraction(1, 10) + Fraction(2, 10)}")
    print("float는 틀린 자료형이 아니라 빠르고 넓은 범위를 위한 근삿값 표현입니다.")


if __name__ == "__main__":
    main()
