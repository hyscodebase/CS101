#!/usr/bin/env python3
"""HTTP/1.1 텍스트 메시지의 시작줄, 헤더, 본문을 분리한다."""

from dataclasses import dataclass


@dataclass
class Message:
    start_line: str
    headers: dict[str, str]
    body: bytes


def parse(raw: bytes) -> Message:
    try:
        head, body = raw.split(b"\r\n\r\n", 1)
    except ValueError as error:
        raise ValueError("헤더와 본문 사이의 빈 줄이 없습니다") from error
    lines = head.decode("iso-8859-1").split("\r\n")
    headers: dict[str, str] = {}
    for line in lines[1:]:
        name, separator, value = line.partition(":")
        if not separator:
            raise ValueError(f"잘못된 헤더: {line}")
        headers[name.strip().lower()] = value.strip()
    length = int(headers.get("content-length", len(body)))
    if length != len(body):
        raise ValueError("Content-Length와 실제 본문 길이가 다릅니다")
    return Message(lines[0], headers, body)


def show(label: str, raw: bytes) -> None:
    message = parse(raw)
    print(f"[{label}]")
    print("start-line:", message.start_line)
    print("headers   :", message.headers)
    print("body      :", message.body.decode("utf-8") or "(없음)")


def main() -> None:
    body = '{"topic":"HTTP"}'.encode("utf-8")
    request = (
        b"POST /notes HTTP/1.1\r\n"
        b"Host: example.test\r\n"
        b"Content-Type: application/json\r\n"
        + f"Content-Length: {len(body)}\r\n".encode("ascii")
        + b"\r\n"
        + body
    )
    response_body = "생성됨".encode("utf-8")
    response = (
        b"HTTP/1.1 201 Created\r\n"
        b"Content-Type: text/plain; charset=utf-8\r\n"
        + f"Content-Length: {len(response_body)}\r\n".encode("ascii")
        + b"\r\n"
        + response_body
    )
    show("request", request)
    print()
    show("response", response)
    print("\n헤더 이름은 대소문자를 구분하지 않지만, 이 단순 파서는 중복 헤더를 합치지 않습니다.")


if __name__ == "__main__":
    main()
