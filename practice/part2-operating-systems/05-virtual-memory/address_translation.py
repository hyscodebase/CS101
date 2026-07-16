"""작은 페이지 테이블과 TLB로 가상 주소 변환을 단계별 관찰한다."""

from __future__ import annotations

from collections import OrderedDict
from dataclasses import dataclass


PAGE_SIZE = 256


@dataclass
class PageTableEntry:
    frame: int
    valid: bool = True
    writable: bool = True
    referenced: bool = False
    dirty: bool = False


class MMU:
    def __init__(self, table: dict[int, PageTableEntry], tlb_capacity: int = 2) -> None:
        self.table = table
        self.tlb_capacity = tlb_capacity
        self.tlb: OrderedDict[int, int] = OrderedDict()

    def translate(self, virtual_address: int, write: bool = False) -> tuple[int | None, str]:
        page, offset = divmod(virtual_address, PAGE_SIZE)
        if page in self.tlb:
            frame = self.tlb.pop(page)
            self.tlb[page] = frame
            source = "TLB hit"
            entry = self.table[page]
        else:
            entry = self.table.get(page)  # type: ignore[assignment]
            if entry is None or not entry.valid:
                return None, f"page={page}, offset={offset}: PAGE FAULT"
            if write and not entry.writable:
                return None, f"page={page}, offset={offset}: PROTECTION FAULT"
            frame = entry.frame
            source = "page-table walk"
            self.tlb[page] = frame
            if len(self.tlb) > self.tlb_capacity:
                self.tlb.popitem(last=False)

        if write and not entry.writable:
            return None, f"page={page}, offset={offset}: PROTECTION FAULT"
        entry.referenced = True
        if write:
            entry.dirty = True
        physical = frame * PAGE_SIZE + offset
        return physical, f"page={page} -> frame={frame}, offset={offset}, {source}"


def main() -> None:
    table = {
        0: PageTableEntry(frame=5),
        1: PageTableEntry(frame=2, writable=False),
        2: PageTableEntry(frame=9),
        3: PageTableEntry(frame=1, valid=False),
    }
    mmu = MMU(table)
    accesses = [(42, False), (300, False), (42, False), (700, True), (300, True), (900, False)]
    for virtual, write in accesses:
        physical, explanation = mmu.translate(virtual, write)
        operation = "write" if write else "read "
        print(f"{operation} VA={virtual:3} -> PA={str(physical):>4} | {explanation}")
    print("\npage-table bits after accesses:")
    for page, entry in table.items():
        print(f"page {page}: valid={entry.valid} ref={entry.referenced} dirty={entry.dirty} rw={entry.writable}")


if __name__ == "__main__":
    main()
