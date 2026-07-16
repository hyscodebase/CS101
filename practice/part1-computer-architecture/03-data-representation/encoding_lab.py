#!/usr/bin/env python3
"""문자, Unicode 코드 포인트, 인코딩된 바이트를 분리해 본다."""

from __future__ import annotations


def describe(text: str) -> None:
    print(f"\ntext={text!r}, characters={len(text)}")
    print("code points:", " ".join(f"U+{ord(char):04X}" for char in text))
    for encoding in ("utf-8", "utf-16-le", "utf-16-be", "utf-32-le"):
        encoded = text.encode(encoding)
        print(f"  {encoding:<9} {len(encoded):>2} bytes: {encoded.hex(' ')}")


def main() -> None:
    for sample in ("A", "한", "A한🙂"):
        describe(sample)

    print("\n=== 서로 다른 규칙으로 디코딩하면 ===")
    original = "한글"
    utf8 = original.encode("utf-8")
    print(f"UTF-8 bytes: {utf8.hex(' ')}")
    print(f"correct decode: {utf8.decode('utf-8')}")
    try:
        print(utf8.decode("ascii"))
    except UnicodeDecodeError as error:
        print(f"ASCII decode failed safely: {error.reason}")

    replaced = utf8.decode("ascii", errors="replace")
    print(f"errors='replace': {replaced!r} (원문 복구에는 사용할 수 없음)")


if __name__ == "__main__":
    main()
