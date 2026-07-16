#!/usr/bin/env python3
"""localhost UDP 데이터그램 1회 왕복 후 자동 종료."""

import socket
import threading


def serve_once(server: socket.socket) -> None:
    server.settimeout(3)
    message, address = server.recvfrom(4096)
    print(f"server datagram: {message!r} from {address}")
    server.sendto(b"ACK:" + message, address)


def main() -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as server:
        server.bind(("127.0.0.1", 0))
        port = int(server.getsockname()[1])
        worker = threading.Thread(target=serve_once, args=(server,), daemon=True)
        worker.start()

        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as client:
            client.settimeout(3)
            payload = "UDP는 메시지 경계를 보존".encode("utf-8")
            client.sendto(payload, ("127.0.0.1", port))
            response, address = client.recvfrom(4096)
            print("client response:", response.decode("utf-8"), "from", address)

        worker.join(timeout=3)
        if worker.is_alive():
            raise RuntimeError("서버 스레드가 종료되지 않았습니다")
    print("한 데이터그램을 처리하고 UDP 서버를 종료했습니다.")


if __name__ == "__main__":
    main()
