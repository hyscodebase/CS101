#!/usr/bin/env python3
"""베이스/한계와 페이지 테이블을 이용한 논리→물리 주소 변환."""

from __future__ import annotations

from dataclasses import dataclass


class ProtectionFault(Exception):
    pass


@dataclass(frozen=True)
class SegmentMMU:
    base: int
    limit: int

    def translate(self, logical: int) -> int:
        if logical < 0 or logical >= self.limit:
            raise ProtectionFault(f"logical {logical:#x} is outside [0, {self.limit:#x})")
        return self.base + logical


@dataclass(frozen=True)
class PagingMMU:
    page_size: int
    page_table: dict[int, int]  # virtual page number -> physical frame number

    def translate(self, logical: int) -> tuple[int, int, int]:
        page, offset = divmod(logical, self.page_size)
        if page not in self.page_table:
            raise ProtectionFault(f"virtual page {page} is not mapped")
        frame = self.page_table[page]
        return frame * self.page_size + offset, page, offset


def main() -> None:
    print("=== 베이스 + 한계 레지스터 ===")
    process_a = SegmentMMU(base=0x1000, limit=0x100)
    process_b = SegmentMMU(base=0x5000, limit=0x100)
    for logical in (0x00, 0x2A, 0xFF, 0x100):
        for name, mmu in (("A", process_a), ("B", process_b)):
            try:
                print(f"process {name}: logical {logical:#05x} -> physical {mmu.translate(logical):#06x}")
            except ProtectionFault as error:
                print(f"process {name}: logical {logical:#05x} -> FAULT ({error})")

    print("\n=== 페이지 기반 확장 ===")
    paged = PagingMMU(page_size=256, page_table={0: 9, 1: 3, 2: 12})
    for logical in (0x001, 0x12A, 0x2FF, 0x300):
        try:
            physical, page, offset = paged.translate(logical)
            print(
                f"logical={logical:#05x}: page={page}, offset={offset:#04x} "
                f"-> physical={physical:#06x}"
            )
        except ProtectionFault as error:
            print(f"logical={logical:#05x}: PAGE FAULT ({error})")


if __name__ == "__main__":
    main()
