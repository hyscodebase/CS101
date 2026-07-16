"""JSON 파일 하나 안에 superblock/inode/block을 만드는 사용자 공간 모형."""

from __future__ import annotations

import json
from pathlib import Path
import tempfile


class TinyFileSystem:
    def __init__(self, block_size: int = 8, block_count: int = 16) -> None:
        self.block_size = block_size
        self.blocks: list[str | None] = [None] * block_count
        self.inodes: dict[int, dict[str, object]] = {0: {"type": "dir", "entries": {}}}
        self.next_inode = 1

    def mkdir(self, name: str) -> int:
        return self._new_entry(name, "dir", entries={})

    def write_file(self, name: str, text: str) -> int:
        encoded = text.encode("utf-8")
        chunks = [encoded[index : index + self.block_size] for index in range(0, len(encoded), self.block_size)]
        free = [index for index, value in enumerate(self.blocks) if value is None]
        if len(free) < len(chunks):
            raise RuntimeError("not enough free blocks")
        allocated = free[: len(chunks)]
        for index, chunk in zip(allocated, chunks):
            self.blocks[index] = chunk.hex()
        return self._new_entry(name, "file", size=len(encoded), blocks=allocated)

    def _new_entry(self, name: str, kind: str, **metadata: object) -> int:
        entries = self.inodes[0]["entries"]
        if not isinstance(entries, dict):
            raise RuntimeError("root directory corrupted")
        if name in entries:
            raise ValueError(f"duplicate name: {name}")
        inode = self.next_inode
        self.next_inode += 1
        self.inodes[inode] = {"type": kind, **metadata}
        entries[name] = inode
        return inode

    def read_file(self, name: str) -> str:
        entries = self.inodes[0]["entries"]
        if not isinstance(entries, dict):
            raise RuntimeError("root directory corrupted")
        inode = self.inodes[int(entries[name])]
        if inode["type"] != "file":
            raise IsADirectoryError(name)
        data = b"".join(bytes.fromhex(self.blocks[index] or "") for index in inode["blocks"])  # type: ignore[union-attr]
        return data[: int(inode["size"])].decode("utf-8")

    def save_image(self, path: Path) -> None:
        image = {
            "superblock": {"magic": "CS101FS", "block_size": self.block_size, "block_count": len(self.blocks)},
            "inodes": self.inodes,
            "blocks": self.blocks,
        }
        path.write_text(json.dumps(image, ensure_ascii=False, indent=2), encoding="utf-8")


def main() -> None:
    filesystem = TinyFileSystem()
    filesystem.mkdir("empty-directory")
    inode = filesystem.write_file("hello.txt", "small blocks make a file")
    with tempfile.TemporaryDirectory(prefix="cs101-tinyfs-") as directory:
        image_path = Path(directory) / "disk-image.json"
        filesystem.save_image(image_path)
        print(f"formatted user-space image: {image_path.name}, bytes={image_path.stat().st_size}")
        print(f"root entries={filesystem.inodes[0]['entries']}")
        print(f"hello.txt inode={inode}: {filesystem.inodes[inode]}")
        print(f"read hello.txt -> {filesystem.read_file('hello.txt')!r}")
        print(f"allocated blocks={[(i, block) for i, block in enumerate(filesystem.blocks) if block is not None]}")
    print("no real device, partition, filesystem, or mount was changed")


if __name__ == "__main__":
    main()
