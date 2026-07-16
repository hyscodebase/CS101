#!/usr/bin/env python3
"""Python 소스가 CPython 바이트코드로 컴파일되는 모습을 관찰한다."""

from __future__ import annotations

import dis
import platform
import types


def sum_squares(values: list[int]) -> int:
    total = 0
    for value in values:
        total += value * value
    return total


def folded_constant() -> int:
    # CPython 컴파일러는 이런 상수식을 실행 전에 접을 수 있다.
    return 10 * 20 + 3


def show(function: types.FunctionType) -> None:
    print(f"\n=== {function.__name__} ===")
    instructions = list(dis.get_instructions(function))
    for inst in instructions:
        print(f"{inst.offset:>3}  {inst.opname:<24} {inst.argrepr}")
    code = function.__code__
    print(f"instruction_count={len(instructions)}")
    print(f"raw_bytecode={code.co_code.hex(' ')}")
    print(f"constants={code.co_consts}")
    print(f"local_names={code.co_varnames}")


def main() -> None:
    print(f"Python implementation={platform.python_implementation()} {platform.python_version()}")
    print("바이트코드 형식은 Python 버전에 따라 달라질 수 있습니다.")
    show(sum_squares)
    show(folded_constant)
    print(f"\n실행 결과: sum_squares([1, 2, 3, 4])={sum_squares([1, 2, 3, 4])}")
    print(f"상수 접기 결과: folded_constant()={folded_constant()}")


if __name__ == "__main__":
    main()
