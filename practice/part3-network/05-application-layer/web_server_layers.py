#!/usr/bin/env python3
"""정적 자원과 동적 응답을 한 localhost 서버에서 비교한다."""

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import threading
from urllib.parse import parse_qs, urlsplit
from urllib.request import urlopen


class Handler(BaseHTTPRequestHandler):
    visits = 0

    def do_GET(self) -> None:
        parsed = urlsplit(self.path)
        if parsed.path == "/static":
            body = b"<h1>Always the same page</h1>"
            content_type = "text/html; charset=utf-8"
        elif parsed.path == "/dynamic":
            Handler.visits += 1
            name = parse_qs(parsed.query).get("name", ["learner"])[0]
            body = json.dumps(
                {"hello": name, "visit": Handler.visits},
                ensure_ascii=False,
            ).encode("utf-8")
            content_type = "application/json; charset=utf-8"
        else:
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format: str, *args: object) -> None:
        pass


def fetch(url: str) -> None:
    with urlopen(url, timeout=3) as response:
        print(response.status, response.headers["Content-Type"], response.read().decode("utf-8"))


def main() -> None:
    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    base = f"http://127.0.0.1:{server.server_port}"
    try:
        fetch(base + "/static")
        fetch(base + "/dynamic?name=%EB%84%A4%ED%8A%B8%EC%9B%8C%ED%81%AC")
        fetch(base + "/dynamic?name=%EB%84%A4%ED%8A%B8%EC%9B%8C%ED%81%AC")
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=3)
    print("정적 응답은 같고, 동적 응답의 visit 값은 애플리케이션 로직에 의해 바뀝니다.")


if __name__ == "__main__":
    main()
