#!/usr/bin/env python3
"""URI를 구성 요소로 분해하고 서버에 전달되는 request-target을 만든다."""

from urllib.parse import parse_qs, unquote, urlsplit


def main() -> None:
    uri = (
        "https://student@example.test:8443/lessons/network%20basics"
        "?level=beginner&tag=http&tag=dns#quiz-2"
    )
    parts = urlsplit(uri)
    request_target = parts.path + (f"?{parts.query}" if parts.query else "")

    print("scheme   :", parts.scheme)
    print("username :", parts.username)
    print("hostname :", parts.hostname)
    print("port     :", parts.port)
    print("path     :", unquote(parts.path))
    print("query    :", parse_qs(parts.query))
    print("fragment :", parts.fragment)
    print("target   :", request_target)
    print("\nfragment는 일반적인 HTTP 요청 대상에 포함되지 않고 클라이언트가 사용합니다.")
    print("URI에 사용자정보를 넣을 수는 있지만 비밀번호·토큰을 URL에 넣지 마세요.")


if __name__ == "__main__":
    main()
