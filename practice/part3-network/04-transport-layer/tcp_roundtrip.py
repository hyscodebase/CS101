#!/usr/bin/env python3
"""길이 프레이밍을 사용한 localhost TCP 1회 왕복 후 자동 종료."""

import socket
import struct
import threading


def receive_exact(sock: socket.socket, size: int) -> bytes:
    parts: list[bytes] = []
    remaining = size
    while remaining:
        part = sock.recv(remaining)
        if not part:
            raise ConnectionError("예상보다 일찍 연결이 닫혔습니다")
        parts.append(part)
        remaining -= len(part)
    return b"".join(parts)


def receive_message(sock: socket.socket) -> bytes:
    length = struct.unpack("!I", receive_exact(sock, 4))[0]
    if length > 1_000_000:
        raise ValueError("메시지가 실습 한도보다 큽니다")
    return receive_exact(sock, length)


def send_message(sock: socket.socket, message: bytes) -> None:
    sock.sendall(struct.pack("!I", len(message)) + message)


def serve_once(server: socket.socket) -> None:
    server.settimeout(3)
    connection, address = server.accept()
    with connection:
        connection.settimeout(3)
        request = receive_message(connection)
        print(f"server: {address[0]}의 동적 포트에서 {request!r} 수신")
        send_message(connection, request.upper())


def main() -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.bind(("127.0.0.1", 0))
        server.listen(1)
        port = int(server.getsockname()[1])
        worker = threading.Thread(target=serve_once, args=(server,), daemon=True)
        worker.start()

        with socket.create_connection(("127.0.0.1", port), timeout=3) as client:
            print("client local endpoint :", client.getsockname())
            print("client remote endpoint:", client.getpeername())
            send_message(client, "tcp는 바이트 스트림".encode("utf-8"))
            response = receive_message(client)
            print("client response:", response.decode("utf-8"))

        worker.join(timeout=3)
        if worker.is_alive():
            raise RuntimeError("서버 스레드가 종료되지 않았습니다")
    print("한 요청을 처리하고 TCP 서버를 종료했습니다.")


if __name__ == "__main__":
    main()
