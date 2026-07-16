#!/usr/bin/env python3
"""네 부품과 시스템 버스의 협력을 사건 단위로 보여 주는 작은 모델."""

from __future__ import annotations

import argparse
from dataclasses import dataclass, field


@dataclass
class Computer:
    """정확한 특정 CPU가 아니라 부품 사이 통신을 설명하는 교육용 컴퓨터."""

    memory_latency: int = 1
    memory: list[int | tuple[str, int | None]] = field(default_factory=lambda: [0] * 16)
    accumulator: int = 0
    pc: int = 0
    ticks: int = 0
    output: list[int] = field(default_factory=list)

    def event(self, bus: str, message: str, cost: int = 0) -> None:
        self.ticks += cost
        print(f"t={self.ticks:02d} | {bus:<6} | {message}")

    def memory_read(self, address: int):
        self.event("주소", f"CPU -> RAM: address={address}")
        self.event("제어", "CPU -> RAM: READ", self.memory_latency)
        value = self.memory[address]
        self.event("데이터", f"RAM -> CPU: {value!r}")
        return value

    def memory_write(self, address: int, value: int) -> None:
        self.event("주소", f"CPU -> RAM: address={address}")
        self.event("데이터", f"CPU -> RAM: {value}")
        self.event("제어", "CPU -> RAM: WRITE", self.memory_latency)
        self.memory[address] = value

    def run(self) -> None:
        while True:
            instruction = self.memory_read(self.pc)
            self.pc += 1
            if not isinstance(instruction, tuple):
                raise TypeError(f"주소 {self.pc - 1}에 명령어가 없습니다: {instruction!r}")

            opcode, operand = instruction
            self.event("CPU", f"decode {opcode} {'' if operand is None else operand}", 1)

            if opcode == "LOAD":
                assert operand is not None
                self.accumulator = int(self.memory_read(operand))
            elif opcode == "ADD":
                assert operand is not None
                self.accumulator += int(self.memory_read(operand))
                self.event("CPU", f"ALU result -> ACC: {self.accumulator}", 1)
            elif opcode == "STORE":
                assert operand is not None
                self.memory_write(operand, self.accumulator)
            elif opcode == "OUT":
                self.event("제어", "CPU -> display: WRITE")
                self.event("데이터", f"CPU -> display: {self.accumulator}", 2)
                self.output.append(self.accumulator)
            elif opcode == "HALT":
                self.event("제어", "CPU: HALT")
                break
            else:
                raise ValueError(f"알 수 없는 opcode: {opcode}")


def main() -> None:
    parser = argparse.ArgumentParser(description="CPU/RAM/I-O 버스 사건 시뮬레이터")
    parser.add_argument("--memory-latency", type=int, default=1, help="RAM 접근당 틱")
    args = parser.parse_args()
    if args.memory_latency < 0:
        parser.error("memory latency는 0 이상이어야 합니다")

    computer = Computer(memory_latency=args.memory_latency)
    # 명령어와 데이터가 같은 메모리에 있는 간단한 폰 노이만 구조다.
    program = [("LOAD", 10), ("ADD", 11), ("STORE", 12), ("OUT", None), ("HALT", None)]
    computer.memory[: len(program)] = program
    computer.memory[10:13] = [20, 22, 0]

    print(f"=== RAM latency={args.memory_latency} tick(s) ===")
    computer.run()
    print(f"result={computer.output}, memory[12]={computer.memory[12]}, total_ticks={computer.ticks}")


if __name__ == "__main__":
    main()
