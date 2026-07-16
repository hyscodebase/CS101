#!/usr/bin/env python3
"""Accept와 Accept-Language의 q값을 읽어 서버 표현을 고른다."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Preference:
    pattern: str
    quality: float
    order: int


def parse(header: str) -> list[Preference]:
    preferences: list[Preference] = []
    for order, item in enumerate(header.split(",")):
        sections = [section.strip() for section in item.split(";")]
        quality = 1.0
        for parameter in sections[1:]:
            if parameter.startswith("q="):
                quality = float(parameter[2:])
        if not 0 <= quality <= 1:
            raise ValueError("q는 0과 1 사이여야 합니다")
        preferences.append(Preference(sections[0].lower(), quality, order))
    return preferences


def media_matches(pattern: str, offer: str) -> bool:
    if pattern == "*/*" or pattern == offer:
        return True
    return pattern.endswith("/*") and offer.startswith(pattern[:-1])


def language_matches(pattern: str, offer: str) -> bool:
    return pattern == "*" or offer == pattern or offer.startswith(pattern + "-")


def choose(header: str, offers: list[str], language: bool = False) -> str:
    matcher = language_matches if language else media_matches
    preferences = parse(header)
    ranked: list[tuple[float, int, int, str]] = []
    for offer_index, offer in enumerate(offers):
        matches = [pref for pref in preferences if matcher(pref.pattern, offer.lower())]
        if matches:
            best = max(matches, key=lambda pref: (pref.quality, -pref.order))
            if best.quality > 0:
                ranked.append((best.quality, -best.order, -offer_index, offer))
    if not ranked:
        raise LookupError("허용 가능한 표현이 없어 406 Not Acceptable 대상입니다")
    return max(ranked)[3]


def main() -> None:
    accept = "application/json, text/html;q=0.8, text/*;q=0.5, */*;q=0.1"
    language = "ko-KR, ko;q=0.9, en;q=0.5, ja;q=0"
    print("Accept         :", accept)
    print("available      :", ["text/plain", "text/html", "application/json"])
    print("selected media :", choose(accept, ["text/plain", "text/html", "application/json"]))
    print()
    print("Accept-Language:", language)
    print("available      :", ["en", "ko-KR", "ja"])
    print("selected lang  :", choose(language, ["en", "ko-KR", "ja"], language=True))
    print("서버는 실제 응답에 Vary: Accept, Accept-Language를 넣어 캐시 오염을 막아야 합니다.")


if __name__ == "__main__":
    main()
