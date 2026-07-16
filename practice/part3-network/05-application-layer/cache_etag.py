#!/usr/bin/env python3
"""ETag 조건부 요청으로 200 본문과 304 무본문 응답을 비교한다."""

from hashlib import sha256
from http.server import BaseHTTPRequestHandler, HTTPServer
import threading
from urllib.error import HTTPError
from urllib.request import Request, urlopen

CONTENT = "변경되지 않은 학습 자원".encode("utf-8")
ETAG = '"' + sha256(CONTENT).hexdigest()[:16] + '"'


class Handler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        if self.headers.get("If-None-Match") == ETAG:
            self.send_response(304)
            self.send_header("ETag", ETAG)
            self.end_headers()
            return
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(CONTENT)))
        self.send_header("Cache-Control", "private, max-age=0, must-revalidate")
        self.send_header("ETag", ETAG)
        self.end_headers()
        self.wfile.write(CONTENT)

    def log_message(self, format: str, *args: object) -> None:
        pass


def main() -> None:
    server = HTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    url = f"http://127.0.0.1:{server.server_port}/resource"
    try:
        with urlopen(url, timeout=3) as first:
            body = first.read()
            etag = first.headers["ETag"]
            print("첫 요청 :", first.status, "ETag", etag, "body", body.decode("utf-8"))
        request = Request(url, headers={"If-None-Match": etag})
        try:
            with urlopen(request, timeout=3) as second:
                print("재검증   :", second.status, len(second.read()), "bytes")
        except HTTPError as response:
            if response.code != 304:
                raise
            print("재검증   :", response.code, len(response.read()), "bytes -> 저장된 사본 사용")
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=3)
    print("no-cache는 저장 금지가 아니라 사용 전 재검증을 요구합니다. 저장 금지는 no-store입니다.")


if __name__ == "__main__":
    main()
