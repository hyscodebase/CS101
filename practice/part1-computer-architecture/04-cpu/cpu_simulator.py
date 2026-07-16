#!/usr/bin/env python3
"""레지스터, 명령어 사이클, 플래그와 하드웨어 인터럽트 교육용 모델."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import TypeAlias


Instruction: TypeAlias = tuple[str, ...] | tuple[str, str, int] | tuple[str, str, str] | tuple[str, int]


@dataclass
class CPU:
    program: list[tuple]
    registers: dict[str, int] = field(
        default_factory=lambda: {"PC": 0, "IR": 0, "R0": 0, "R1": 0, "R2": 0, "SP": 0xFF}
    )
    flags: dict[str, bool] = field(
        default_factory=lambda: {"Z": False, "N": False, "C": False, "V": False, "I": True}
    )
    stack: list[int] = field(default_factory=list)
    cycle: int = 0
    interrupt_pending: bool = False
    halted: bool = False

    def set_result_flags(self, raw: int, left: int, right: int, operation: str) -> int:
        """8비트 ALU 결과와 주요 플래그를 계산한다."""
        result = raw & 0xFF
        self.flags["Z"] = result == 0
        self.flags["N"] = bool(result & 0x80)
        self.flags["C"] = raw < 0 or raw > 0xFF
        if operation == "ADD":
            self.flags["V"] = bool((~(left ^ right) & (left ^ result) & 0x80))
        else:  # SUB
            self.flags["V"] = bool(((left ^ right) & (left ^ result) & 0x80))
        return result

    def request_interrupt(self) -> None:
        self.interrupt_pending = True
        print("      [장치] 입력 완료: 인터럽트 요청 신호 발생")

    def service_interrupt(self) -> None:
        """실제 CPU의 벡터/문맥 저장을 간단히 재현한다."""
        print(f"      [INT] PC={self.registers['PC']}를 스택에 백업")
        self.stack.append(self.registers["PC"])
        self.registers["SP"] -= 1
        self.flags["I"] = False  # 처리 중 같은 종류 인터럽트를 잠시 막는다.
        print("      [ISR] 입력 처리: R2를 1 증가")
        self.registers["R2"] = (self.registers["R2"] + 1) & 0xFF
        self.registers["PC"] = self.stack.pop()
        self.registers["SP"] += 1
        self.flags["I"] = True
        self.interrupt_pending = False
        print(f"      [IRET] PC={self.registers['PC']} 복구, 원래 프로그램 재개")

    def fetch(self) -> tuple:
        pc = self.registers["PC"]
        instruction = self.program[pc]
        self.registers["IR"] = pc  # 실제 IR은 명령 비트를 담지만 여기서는 표 인덱스를 담는다.
        self.registers["PC"] += 1
        print(f"{self.cycle:02d} FETCH   PC={pc} -> IR={instruction}")
        return instruction

    def execute(self, instruction: tuple) -> None:
        opcode, *args = instruction
        print(f"   DECODE  opcode={opcode}, operands={args}")
        if opcode == "LDI":
            register, immediate = args
            self.registers[register] = immediate & 0xFF
        elif opcode in {"ADD", "SUB"}:
            destination, source = args
            left, right = self.registers[destination], self.registers[source]
            raw = left + right if opcode == "ADD" else left - right
            self.registers[destination] = self.set_result_flags(raw, left, right, opcode)
        elif opcode == "JNZ":
            (target,) = args
            if not self.flags["Z"]:
                self.registers["PC"] = target
        elif opcode == "HALT":
            self.halted = True
        else:
            raise ValueError(opcode)
        visible = {name: self.registers[name] for name in ("PC", "R0", "R1", "R2", "SP")}
        print(f"   EXECUTE registers={visible}, flags={self.flags}")

    def run(self) -> None:
        while not self.halted:
            self.cycle += 1
            # 장치 완료 시점은 CPU 명령 경계와 독립적이라는 것을 흉내 낸다.
            if self.cycle == 3:
                self.request_interrupt()
            if self.interrupt_pending and self.flags["I"]:
                self.service_interrupt()
            instruction = self.fetch()
            self.execute(instruction)


def main() -> None:
    # R0을 3부터 0까지 감소시키는 동안 장치 인터럽트가 한 번 들어온다.
    program = [
        ("LDI", "R0", 3),
        ("LDI", "R1", 1),
        ("SUB", "R0", "R1"),
        ("JNZ", 2),
        ("HALT",),
    ]
    cpu = CPU(program)
    cpu.run()
    print(f"\n완료: cycles={cpu.cycle}, R0={cpu.registers['R0']}, interrupts={cpu.registers['R2']}")


if __name__ == "__main__":
    main()
