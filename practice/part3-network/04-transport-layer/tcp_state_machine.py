#!/usr/bin/env python3
"""TCP 연결 수립과 정상 종료의 대표 상태 전이를 추적한다."""

TRANSITIONS = {
    ("CLOSED", "PASSIVE_OPEN"): "LISTEN",
    ("CLOSED", "ACTIVE_OPEN"): "SYN_SENT",
    ("LISTEN", "RECEIVE_SYN"): "SYN_RECEIVED",
    ("SYN_SENT", "RECEIVE_SYN_ACK"): "ESTABLISHED",
    ("SYN_RECEIVED", "RECEIVE_ACK"): "ESTABLISHED",
    ("ESTABLISHED", "ACTIVE_CLOSE"): "FIN_WAIT_1",
    ("ESTABLISHED", "RECEIVE_FIN"): "CLOSE_WAIT",
    ("FIN_WAIT_1", "RECEIVE_ACK"): "FIN_WAIT_2",
    ("CLOSE_WAIT", "APP_CLOSE"): "LAST_ACK",
    ("FIN_WAIT_2", "RECEIVE_FIN"): "TIME_WAIT",
    ("LAST_ACK", "RECEIVE_ACK"): "CLOSED",
    ("TIME_WAIT", "TIMEOUT"): "CLOSED",
}


class Endpoint:
    def __init__(self, name: str) -> None:
        self.name = name
        self.state = "CLOSED"

    def event(self, event: str) -> None:
        before = self.state
        try:
            self.state = TRANSITIONS[(self.state, event)]
        except KeyError as error:
            raise ValueError(f"{self.name}: {before}에서 {event}는 허용되지 않습니다") from error
        print(f"{self.name:6}: {before:12} --{event:15}--> {self.state}")


def main() -> None:
    client, server = Endpoint("client"), Endpoint("server")
    server.event("PASSIVE_OPEN")
    client.event("ACTIVE_OPEN")
    server.event("RECEIVE_SYN")
    client.event("RECEIVE_SYN_ACK")
    server.event("RECEIVE_ACK")
    print("----- 데이터 송수신 가능 -----")
    client.event("ACTIVE_CLOSE")
    server.event("RECEIVE_FIN")
    client.event("RECEIVE_ACK")
    server.event("APP_CLOSE")
    client.event("RECEIVE_FIN")
    server.event("RECEIVE_ACK")
    client.event("TIMEOUT")
    assert client.state == server.state == "CLOSED"
    print("TIME_WAIT는 마지막 ACK 유실과 이전 연결 패킷의 혼선을 완화합니다.")


if __name__ == "__main__":
    main()
