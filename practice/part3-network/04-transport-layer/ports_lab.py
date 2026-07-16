#!/usr/bin/env python3
"""localhost에서 포트 0을 사용해 충돌 없는 임시 포트를 관찰한다."""

import socket


def category(port: int) -> str:
    if not 0 <= port <= 65535:
        raise ValueError("포트 범위는 0..65535입니다")
    if port <= 1023:
        return "well-known/system"
    if port <= 49151:
        return "registered/user"
    return "dynamic/private"


def assigned_port(sock_type: int) -> int:
    with socket.socket(socket.AF_INET, sock_type) as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


def main() -> None:
    for port in [22, 53, 80, 443, 3306, 8080, 55000]:
        print(f"{port:5}: {category(port)}")

    tcp_port = assigned_port(socket.SOCK_STREAM)
    udp_port = assigned_port(socket.SOCK_DGRAM)
    print(f"\n운영체제가 고른 TCP 임시 포트: {tcp_port} ({category(tcp_port)})")
    print(f"운영체제가 고른 UDP 임시 포트: {udp_port} ({category(udp_port)})")
    print("포트 숫자가 같더라도 TCP와 UDP의 소켓 공간은 구분됩니다.")
    print("이 실습은 다른 포트를 스캔하지 않고 자신이 연 소켓만 확인합니다.")


if __name__ == "__main__":
    main()
