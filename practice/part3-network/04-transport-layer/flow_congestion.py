#!/usr/bin/env python3
"""수신 윈도우와 단순화한 Reno식 혼잡 윈도우 변화를 표로 본다."""


def main() -> None:
    receive_windows = [10, 10, 6, 6, 12, 12, 12, 12, 12, 12]
    congestion_window = 1
    slow_start_threshold = 8
    loss_at_rtt = 7

    print("RTT | rwnd | cwnd | send limit | phase/event")
    print("----+------+------+------------+----------------")
    for rtt, receive_window in enumerate(receive_windows, start=1):
        send_limit = min(receive_window, congestion_window)
        phase = "slow start" if congestion_window < slow_start_threshold else "congestion avoidance"
        if rtt == loss_at_rtt:
            phase = "3 duplicate ACK -> fast recovery"
        print(f"{rtt:3} | {receive_window:4} | {congestion_window:4} | {send_limit:10} | {phase}")

        if rtt == loss_at_rtt:
            slow_start_threshold = max(congestion_window // 2, 2)
            congestion_window = slow_start_threshold
        elif congestion_window < slow_start_threshold:
            congestion_window *= 2
        else:
            congestion_window += 1

    print("\n흐름 제어(rwnd)는 수신자의 처리 여유를, 혼잡 제어(cwnd)는 경로의 여유를 반영합니다.")
    print("실제 TCP 구현의 바이트 단위 계산과 알고리즘은 운영체제·버전에 따라 더 복잡합니다.")


if __name__ == "__main__":
    main()
