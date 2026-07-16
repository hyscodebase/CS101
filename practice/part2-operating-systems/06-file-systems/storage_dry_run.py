"""파티션-포맷-마운트 학습 순서를 출력만 하는 비파괴 dry-run."""

from __future__ import annotations


def main() -> None:
    device = "/dev/EXAMPLE_DEVICE"  # 절대로 실제 장치로 자동 치환하지 않는다.
    partition = f"{device}1"
    mountpoint = "/mnt/EXAMPLE_MOUNTPOINT"
    plan = [
        ("inspect", "lsblk -f", "장치와 기존 파일 시스템을 사람이 식별"),
        ("partition", f"sudo fdisk {device}", "영역 구획; 기존 데이터 손실 가능"),
        ("format", f"sudo mkfs.ext4 {partition}", "파일 시스템 자료구조 생성; 데이터 손실"),
        ("mountpoint", f"sudo mkdir -p {mountpoint}", "접근할 빈 디렉터리 준비"),
        ("mount", f"sudo mount {partition} {mountpoint}", "디렉터리 트리에 연결"),
        ("verify", "findmnt", "연결 결과 확인"),
        ("unmount", f"sudo umount {mountpoint}", "사용 종료 후 분리"),
    ]
    print("DRY RUN ONLY - commands below were NOT executed")
    for number, (stage, command, meaning) in enumerate(plan, 1):
        print(f"{number}. [{stage:10}] {command}")
        print(f"   purpose: {meaning}")
    print("\n안전 규칙: 백업, 장치 식별 이중 확인, 마운트 해제, 승인 없이는 실제 실행 금지")


if __name__ == "__main__":
    main()
