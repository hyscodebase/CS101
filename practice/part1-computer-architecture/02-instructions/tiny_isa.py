#!/usr/bin/env python3
"""opcode, operand, 주소 지정 방식을 직접 추적하는 작은 명령어 집합."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import TypeAlias


class Mode(Enum):
    IMMEDIATE = "즉시"
    DIRECT = "직접"
    INDIRECT = "간접"
    REGISTER = "레지스터"
    REGISTER_INDIRECT = "레지스터 간접"


Value: TypeAlias = int | str
Instruction: TypeAlias = tuple


@dataclass
class TinyCPU:
    memory: list[int] = field(default_factory=lambda: [0] * 64)
    registers: dict[str, int] = field(
        default_factory=lambda: {"R0": 0, "R1": 0, "R2": 0, "PC": 0}
    )
    zero: bool = False
    memory_reads: int = 0

    def resolve(self, mode: Mode, operand: Value) -> int:
        """주소 지정 방식에 따라 최종 값을 얻는다."""
        if mode is Mode.IMMEDIATE:
            return int(operand)
        if mode is Mode.DIRECT:
            self.memory_reads += 1
            return self.memory[int(operand)]
        if mode is Mode.INDIRECT:
            self.memory_reads += 2
            effective_address = self.memory[int(operand)]
            return self.memory[effective_address]
        if mode is Mode.REGISTER:
            return self.registers[str(operand)]
        if mode is Mode.REGISTER_INDIRECT:
            self.memory_reads += 1
            effective_address = self.registers[str(operand)]
            return self.memory[effective_address]
        raise ValueError(mode)

    def execute(self, program: list[Instruction]) -> None:
        while self.registers["PC"] < len(program):
            pc = self.registers["PC"]
            instruction = program[pc]
            self.registers["PC"] += 1  # 인출 직후 다음 명령을 가리킨다.
            opcode, *operands = instruction
            before_reads = self.memory_reads

            if opcode == "MOV":
                destination, mode, source = operands
                self.registers[destination] = self.resolve(mode, source)
            elif opcode == "ADD":
                destination, mode, source = operands
                self.registers[destination] += self.resolve(mode, source)
                self.zero = self.registers[destination] == 0
            elif opcode == "STORE":
                source_register, address = operands
                self.memory[address] = self.registers[source_register]
            elif opcode == "JZ":
                (target,) = operands
                if self.zero:
                    self.registers["PC"] = target
            elif opcode == "HALT":
                print(f"PC={pc:02d} {instruction!r:<42} -> HALT")
                break
            else:
                raise ValueError(f"알 수 없는 opcode {opcode}")

            print(
                f"PC={pc:02d} {instruction!r:<42} "
                f"R0={self.registers['R0']:>2} R1={self.registers['R1']:>2} "
                f"reads=+{self.memory_reads - before_reads}"
            )


def main() -> None:
    cpu = TinyCPU()
    cpu.memory[20] = 7       # 최종 데이터
    cpu.memory[30] = 20      # 데이터의 주소를 저장한 포인터
    cpu.registers["R1"] = 20

    # 다섯 MOV는 같은 종류의 값을 각기 다른 방식으로 찾는다.
    program: list[Instruction] = [
        ("MOV", "R0", Mode.IMMEDIATE, 5),
        ("ADD", "R0", Mode.DIRECT, 20),
        ("ADD", "R0", Mode.INDIRECT, 30),
        ("ADD", "R0", Mode.REGISTER, "R1"),
        ("ADD", "R0", Mode.REGISTER_INDIRECT, "R1"),
        ("STORE", "R0", 40),
        ("ADD", "R0", Mode.IMMEDIATE, -46),  # R0=0, zero 플래그 설정
        ("JZ", 9),
        ("MOV", "R2", Mode.IMMEDIATE, 999),  # 분기 때문에 건너뛴다.
        ("HALT",),
    ]

    cpu.execute(program)
    print(f"\n최종 memory[40]={cpu.memory[40]}, 총 데이터 메모리 읽기={cpu.memory_reads}")
    print("즉시/레지스터=0회, 직접/레지스터간접=1회, 간접=2회에 주목하세요.")


if __name__ == "__main__":
    main()
