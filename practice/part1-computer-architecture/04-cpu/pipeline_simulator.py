#!/usr/bin/env python3
"""5단계 파이프라인의 겹침과 대표 위험을 표로 보여 준다."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Instruction:
    name: str
    reads: frozenset[str] = frozenset()
    writes: str | None = None
    memory: bool = False
    branch: bool = False


def schedule(program: list[Instruction], forwarding: bool) -> list[dict[str, int]]:
    """간단한 정적 시간표: IF-ID-EX-MEM-WB 사이클을 계산한다."""
    rows: list[dict[str, int]] = []
    producer: dict[str, tuple[Instruction, dict[str, int]]] = {}
    previous_if = 0
    previous_id = 0
    previous_ex = 0
    control_block_until = 0

    for instruction in program:
        # 앞 명령이 ID로 이동해야 IF 자리가 비고 다음 명령을 가져올 수 있다.
        fetch = max(previous_if + 1, previous_id, control_block_until + 1)
        fetch_before_structure_check = fetch
        # 명령 메모리와 데이터 메모리를 공유한다고 가정한 구조적 위험.
        occupied_memory_cycles = {row["MEM"] for old, row in zip(program, rows) if old.memory}
        while fetch in occupied_memory_cycles:
            fetch += 1
        # 순차 파이프라인: 앞 명령이 EX로 이동해야 ID 자리가 빈다.
        decode = max(fetch + 1, previous_ex)
        execute = max(decode + 1, previous_ex + 1)

        for register in instruction.reads:
            if register not in producer:
                continue
            old, old_row = producer[register]
            if forwarding:
                # ALU 결과는 EX 다음, LOAD 결과는 MEM 다음 사이클에 사용 가능하다.
                ready = old_row["MEM"] + 1 if old.memory else old_row["EX"] + 1
            else:
                ready = old_row["WB"] + 1
            execute = max(execute, ready)

        row = {
            "IF": fetch,
            "ID": decode,
            "EX": execute,
            "MEM": execute + 1,
            "WB": execute + 2,
            "STRUCT": fetch - fetch_before_structure_check,
        }
        rows.append(row)
        previous_if = fetch
        previous_id = decode
        previous_ex = execute
        if instruction.writes:
            producer[instruction.writes] = (instruction, row)
        if instruction.branch:
            # 분기 결과를 EX에서 안다고 가정해 뒤의 인출에 2사이클 제약을 준다.
            control_block_until = max(control_block_until, row["EX"])
    return rows


def print_timeline(program: list[Instruction], rows: list[dict[str, int]], title: str) -> None:
    last_cycle = max(row["WB"] for row in rows)
    print(f"\n=== {title}: total={last_cycle} cycles ===")
    print("instruction".ljust(16) + " ".join(f"{cycle:>3}" for cycle in range(1, last_cycle + 1)))
    for instruction, row in zip(program, rows):
        cells = []
        inverse = {row[stage]: stage for stage in ("IF", "ID", "EX", "MEM", "WB")}
        for cycle in range(1, last_cycle + 1):
            # IF/ID 레지스터 또는 ID 단계에서 기다린 사이클도 함께 표시한다.
            stage = inverse.get(cycle, ".")
            if row["IF"] < cycle < row["ID"]:
                stage = "FW"
            if row["ID"] < cycle < row["EX"]:
                stage = "ST"
            cells.append(f"{stage:>3}")
        print(instruction.name.ljust(16) + " ".join(cells))

    for index, (instruction, row) in enumerate(zip(program, rows)):
        nominal_ex = row["ID"] + 1
        if row["EX"] > nominal_ex:
            print(f"  hazard: I{index} {instruction.name}가 데이터 준비를 {row['EX'] - nominal_ex} cycle 대기")
        if row["STRUCT"]:
            print(f"  hazard: I{index} {instruction.name} 인출이 공용 메모리 충돌로 {row['STRUCT']} cycle 대기")
        if instruction.branch:
            print(f"  hazard: I{index} {instruction.name}는 PC를 바꾸는 제어 위험")
        if instruction.memory:
            print(f"  resource: I{index} {instruction.name}는 MEM 단계에서 공용 메모리 사용")


def main() -> None:
    program = [
        Instruction("I0 LOAD R1,[A]", writes="R1", memory=True),
        Instruction("I1 ADD R6,R7", reads=frozenset({"R7"}), writes="R6"),
        Instruction("I2 ADD R2,R1", reads=frozenset({"R1"}), writes="R2"),  # RAW
        Instruction("I3 STORE [B],R2", reads=frozenset({"R2"}), memory=True),
        Instruction("I4 JNZ target", reads=frozenset({"R2"}), branch=True),
        Instruction("I5 ADD R4,R5", reads=frozenset({"R5"}), writes="R4"),
    ]
    print_timeline(program, schedule(program, forwarding=False), "forwarding 없음")
    print_timeline(program, schedule(program, forwarding=True), "forwarding 있음")
    print("\nFW는 앞 ID가 빌 때까지의 대기, ST는 데이터 대기, 점(.)은 미점유를 뜻합니다.")


if __name__ == "__main__":
    main()
