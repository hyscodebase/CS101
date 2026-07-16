#!/usr/bin/env python3
"""HDD 지연 요소와 플래시의 읽기/쓰기/삭제 단위를 숫자로 비교한다."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class HardDisk:
    rpm: int = 7200
    average_seek_ms: float = 8.0
    transfer_mb_s: float = 150.0

    def expected_access_ms(self, byte_count: int, seeks: int = 1) -> tuple[float, float, float, float]:
        seek = self.average_seek_ms * seeks
        # 평균적으로 반 바퀴가 돌아오기를 기다린다.
        rotation = (60_000 / self.rpm / 2) * seeks
        transfer = byte_count / (self.transfer_mb_s * 1_000_000) * 1000
        return seek, rotation, transfer, seek + rotation + transfer


def show(label: str, disk: HardDisk, byte_count: int, seeks: int) -> None:
    seek, rotate, transfer, total = disk.expected_access_ms(byte_count, seeks)
    print(
        f"{label:<22} seek={seek:8.2f}ms rotation={rotate:8.2f}ms "
        f"transfer={transfer:8.2f}ms total={total:8.2f}ms"
    )


def main() -> None:
    disk = HardDisk()
    print(f"=== HDD model: {disk.rpm} RPM, seek={disk.average_seek_ms}ms, {disk.transfer_mb_s} MB/s ===")
    show("1 MiB sequential", disk, 1024 * 1024, seeks=1)
    show("256 x 4 KiB random", disk, 1024 * 1024, seeks=256)
    print("같은 1 MiB라도 작은 임의 요청은 탐색·회전 지연을 여러 번 냅니다.\n")

    print("=== NAND flash 단위 예시 ===")
    page_kib, pages_per_block = 16, 256
    block_kib = page_kib * pages_per_block
    print(f"read/write page = {page_kib} KiB")
    print(f"erase block      = {block_kib} KiB ({pages_per_block} pages)")
    print("한 페이지를 덮어쓰려 해도 기존 블록의 유효 페이지 이동과 블록 삭제가 필요할 수 있습니다.")
    print("컨트롤러의 FTL, 가비지 컬렉션, wear leveling이 이 복잡성을 감춥니다.")


if __name__ == "__main__":
    main()
