"""Copy-on-write의 공유-쓰기-복사를 작은 물리 페이지 모형으로 표현한다."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class PhysicalPage:
    page_id: int
    value: str
    references: int = 1


class ProcessMemory:
    next_page_id = 3

    def __init__(self, name: str, pages: list[PhysicalPage]) -> None:
        self.name = name
        self.pages = pages

    def fork(self, child_name: str) -> "ProcessMemory":
        for page in self.pages:
            page.references += 1
        return ProcessMemory(child_name, self.pages.copy())

    def write(self, index: int, value: str) -> None:
        page = self.pages[index]
        if page.references > 1:
            page.references -= 1
            copied = PhysicalPage(self.next_page_id, page.value)
            ProcessMemory.next_page_id += 1
            self.pages[index] = copied
            page = copied
            print(f"{self.name}: CoW copied logical page {index} to physical page {page.page_id}")
        page.value = value

    def describe(self) -> str:
        return ", ".join(
            f"L{index}->P{page.page_id}({page.value!r}, refs={page.references})"
            for index, page in enumerate(self.pages)
        )


def main() -> None:
    parent = ProcessMemory("parent", [PhysicalPage(1, "code"), PhysicalPage(2, "data")])
    child = parent.fork("child")
    print("after fork")
    print(" parent:", parent.describe())
    print(" child :", child.describe())

    child.write(1, "child data")
    print("after child writes logical page 1")
    print(" parent:", parent.describe())
    print(" child :", child.describe())
    assert parent.pages[1] is not child.pages[1]
    assert parent.pages[0] is child.pages[0]


if __name__ == "__main__":
    main()
