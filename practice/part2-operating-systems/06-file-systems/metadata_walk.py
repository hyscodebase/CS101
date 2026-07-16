"""임시 트리에서 경로, 메타데이터, 하드/심볼릭 링크를 관찰한다."""

from __future__ import annotations

import os
from pathlib import Path
import stat
import tempfile


def describe(label: str, path: Path, follow: bool = True) -> None:
    info = path.stat() if follow else path.lstat()
    kind = "dir" if stat.S_ISDIR(info.st_mode) else "symlink" if stat.S_ISLNK(info.st_mode) else "file"
    print(
        f"{label:14} kind={kind:7} inode/file-id={info.st_ino} "
        f"links={info.st_nlink} size={info.st_size} mode={stat.filemode(info.st_mode)}"
    )


def main() -> None:
    with tempfile.TemporaryDirectory(prefix="cs101-fs-") as directory:
        root = Path(directory)
        notes = root / "class" / "notes"
        notes.mkdir(parents=True)
        original = notes / "os.txt"
        original.write_text("directories map names to file identity\n", encoding="utf-8")
        hard = notes / "os-hard.txt"
        os.link(original, hard)

        print(f"absolute path: {original.resolve()}")
        print(f"relative path from root: {original.relative_to(root)}")
        describe("original", original)
        describe("hard link", hard)

        symbolic = notes / "os-symbolic.txt"
        try:
            symbolic.symlink_to(original.name)
        except (OSError, NotImplementedError) as error:
            print(f"symbolic link unavailable: {error}")
        else:
            describe("symlink itself", symbolic, follow=False)
            describe("symlink target", symbolic, follow=True)
            print(f"symlink text={os.readlink(symbolic)!r}")

        print("directory entries:", sorted(path.name for path in notes.iterdir()))
    print("temporary tree cleaned up")


if __name__ == "__main__":
    main()
