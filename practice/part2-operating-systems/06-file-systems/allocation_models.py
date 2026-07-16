"""연속 할당, FAT 연결, inode 포인터를 같은 블록들로 비교한다."""

from __future__ import annotations


def contiguous(free_blocks: list[int], needed: int) -> list[int] | None:
    for start in range(len(free_blocks) - needed + 1):
        candidate = free_blocks[start : start + needed]
        if candidate[-1] - candidate[0] == needed - 1:
            return candidate
    return None


def fat_chain(blocks: list[int]) -> dict[int, int | None]:
    return {block: blocks[index + 1] if index + 1 < len(blocks) else None for index, block in enumerate(blocks)}


def inode_index(blocks: list[int], direct_slots: int = 2) -> dict[str, object]:
    return {
        "direct": blocks[:direct_slots],
        "single_indirect_block": blocks[direct_slots:] or None,
    }


def main() -> None:
    free = [2, 4, 6, 8, 9]
    needed = 3
    print(f"free blocks={free}, file needs={needed}")
    print("contiguous allocation:", contiguous(free, needed))
    chosen = free[:needed]
    table = fat_chain(chosen)
    print("FAT chain:", " -> ".join(map(str, chosen)), "-> EOF", table)
    print("inode index:", inode_index(chosen))
    print("total space was sufficient, but contiguous space was not")


if __name__ == "__main__":
    main()
