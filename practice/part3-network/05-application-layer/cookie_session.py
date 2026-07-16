#!/usr/bin/env python3
"""CookieJar로 Set-Cookie 저장과 다음 Cookie 요청을 localhost에서 확인한다."""

from http.cookiejar import CookieJar
from http.server import BaseHTTPRequestHandler, HTTPServer
import threading
from urllib.request import HTTPCookieProcessor, build_opener

SESSION_ID = "demo-session-123"


class Handler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        received = self.headers.get("Cookie", "(없음)")
        body = f"server가 받은 Cookie: {received}".encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        if "session_id=" not in received:
            self.send_header(
                "Set-Cookie",
                f"session_id={SESSION_ID}; Path=/; Max-Age=60; HttpOnly; SameSite=Lax",
            )
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format: str, *args: object) -> None:
        pass


def main() -> None:
    server = HTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    jar = CookieJar()
    opener = build_opener(HTTPCookieProcessor(jar))
    url = f"http://127.0.0.1:{server.server_port}/profile"
    try:
        for number in [1, 2]:
            with opener.open(url, timeout=3) as response:
                print(f"{number}번째 요청:", response.read().decode("utf-8"))
        for cookie in jar:
            print(
                "저장 쿠키:",
                cookie.name, cookie.value,
                "path=", cookie.path,
                "HttpOnly=", "HttpOnly" in cookie._rest,
                "SameSite=", cookie._rest.get("SameSite"),
            )
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=3)
    print("로컬 HTTP 실습이라 Secure를 생략했습니다. 실제 HTTPS 세션 쿠키에는 Secure도 적용하세요.")
    print("쿠키에는 비밀번호나 민감정보 원문 대신 추측하기 어려운 세션 식별자를 사용합니다.")


if __name__ == "__main__":
    main()
