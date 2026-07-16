#!/usr/bin/env python3
"""준비된 독립 명령을 먼저 발행하는 비순차 실행의 이점을 시각화한다."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Instruction:
    name: str
    latency: int
    dependencies: frozenset[int] = frozenset()


def simulate(program: list[Instruction], out_of_order: bool, width: int = 2) -> tuple[list[tuple], int]:
    cycle = 0
    issued: set[int] = set()
    finished: set[int] = set()
    running: dict[int, int] = {}
    log: list[tuple] = []

    while len(finished) < len(program):
        cycle += 1
        completed = sorted(index for index, done_at in running.items() if done_at == cycle)
        for index in completed:
            finished.add(index)
            del running[index]

        ready = [
            index
            for index, instruction in enumerate(program)
            if index not in issued and instruction.dependencies <= finished
        ]
        if not out_of_order and ready:
            # 다음 프로그램 순서 명령이 준비되지 않았으면 뒤 명령도 발행하지 않는다.
            next_index = min(set(range(len(program))) - issued)
            ready = [next_index] if next_index in ready else []
        selected = ready[:width]
        for index in selected:
            issued.add(index)
            running[index] = cycle + program[index].latency
        log.append((cycle, completed, selected, sorted(running)))
    return log, cycle


def show(program: list[Instruction], out_of_order: bool) -> None:
    log, cycles = simulate(program, out_of_order)
    label = "비순차(준비된 것 우선)" if out_of_order else "순차 발행"
    print(f"\n=== {label} ===")
    for cycle, completed, issued, running in log:
        complete_names = [program[i].name for i in completed]
        issue_names = [program[i].name for i in issued]
        running_names = [program[i].name for i in running]
        print(f"cycle {cycle}: complete={complete_names}, issue={issue_names}, running={running_names}")
    print(f"execution finished at cycle {cycles}")
    print("architectural commit order:", " -> ".join(instruction.name for instruction in program))


def main() -> None:
    program = [
        Instruction("I0 LOAD R1", latency=3),
        Instruction("I1 ADD R2,R1", latency=1, dependencies=frozenset({0})),
        Instruction("I2 MUL R3", latency=2),          # I0/I1과 독립
        Instruction("I3 ADD R4,R3", latency=1, dependencies=frozenset({2})),
        Instruction("I4 ADD R5,R2,R4", latency=1, dependencies=frozenset({1, 3})),
    ]
    show(program, out_of_order=False)
    show(program, out_of_order=True)
    print("\n실행 순서는 달라도 결과 확정(commit)은 프로그램 순서를 지킨다고 가정합니다.")


if __name__ == "__main__":
    main()
