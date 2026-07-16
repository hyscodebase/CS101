#!/usr/bin/env python3
"""같은 단일 손실에서 세 ARQ 전략의 재전송 범위를 비교한다."""

TOTAL = 6
LOST = 2
WINDOW = 4


def stop_and_wait() -> list[int]:
    transmissions: list[int] = []
    lost_once = False
    for sequence in range(TOTAL):
        transmissions.append(sequence)
        if sequence == LOST and not lost_once:
            lost_once = True
            print(f"Stop-and-Wait: {sequence} timeout -> 같은 패킷 재전송")
            transmissions.append(sequence)
    return transmissions


def go_back_n() -> list[int]:
    transmissions: list[int] = []
    base = 0
    loss_happened = False
    while base < TOTAL:
        batch = list(range(base, min(base + WINDOW, TOTAL)))
        transmissions.extend(batch)
        if LOST in batch and not loss_happened:
            loss_happened = True
            print(f"Go-Back-N    : {LOST} 손실 -> 뒤의 out-of-order 패킷도 버리고 {LOST}부터 재전송")
            base = LOST
        else:
            base += len(batch)
    return transmissions


def selective_repeat() -> list[int]:
    first_window = list(range(min(WINDOW, TOTAL)))
    second_window = list(range(WINDOW, TOTAL))
    transmissions = first_window + [LOST] + second_window
    print(f"Selective Rep: {LOST}만 timeout -> 누락된 패킷만 재전송")
    return transmissions


def show(name: str, transmissions: list[int]) -> None:
    print(f"{name:16} sends={transmissions} (총 {len(transmissions)}회)")


def main() -> None:
    print(f"패킷 0..{TOTAL - 1}, 최초 {LOST}번 패킷만 한 번 손실된 모형\n")
    show("Stop-and-Wait", stop_and_wait())
    show("Go-Back-N", go_back_n())
    show("Selective Repeat", selective_repeat())
    print("\n실제 TCP는 누적 ACK, 중복 ACK, 타이머, SACK 등 여러 기법을 조합합니다.")


if __name__ == "__main__":
    main()
