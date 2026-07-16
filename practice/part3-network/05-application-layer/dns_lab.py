#!/usr/bin/env python3
"""외부 질의 없이 DNS 레코드, CNAME, TTL 캐시를 재현한다."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Record:
    name: str
    kind: str
    value: str
    ttl: int


ZONE = {
    ("learn.test", "NS"): Record("learn.test", "NS", "ns1.learn.test", 300),
    ("learn.test", "SOA"): Record("learn.test", "SOA", "ns1.learn.test admin.learn.test", 300),
    ("www.learn.test", "CNAME"): Record("www.learn.test", "CNAME", "app.learn.test", 60),
    ("app.learn.test", "A"): Record("app.learn.test", "A", "192.0.2.80", 30),
    ("app.learn.test", "AAAA"): Record("app.learn.test", "AAAA", "2001:db8::80", 30),
}


class Resolver:
    def __init__(self) -> None:
        self.cache: dict[tuple[str, str], tuple[Record, int]] = {}

    def _lookup(self, name: str, kind: str, now: int) -> Record:
        key = (name, kind)
        cached = self.cache.get(key)
        if cached and cached[1] > now:
            print(f"cache hit : {name} {kind} (남은 TTL {cached[1] - now}s)")
            return cached[0]
        print(f"cache miss: resolver -> root -> .test TLD -> learn.test authoritative")
        record = ZONE.get(key)
        if record is None:
            raise LookupError(f"{name} {kind} 레코드가 없습니다")
        self.cache[key] = (record, now + record.ttl)
        return record

    def resolve(self, name: str, kind: str, now: int) -> Record:
        try:
            return self._lookup(name, kind, now)
        except LookupError:
            alias = self._lookup(name, "CNAME", now)
            print(f"CNAME     : {alias.name} -> {alias.value}")
            return self._lookup(alias.value, kind, now)


def main() -> None:
    resolver = Resolver()
    for now in [0, 10, 40, 70]:
        result = resolver.resolve("www.learn.test", "A", now)
        print(f"t={now:2}: {result.name} {result.kind} {result.value} TTL={result.ttl}\n")
    print("NS :", ZONE[("learn.test", "NS")].value)
    print("SOA:", ZONE[("learn.test", "SOA")].value)
    print("\n.test와 사용한 주소는 예제용이며 실제 인터넷 DNS에 질의하지 않았습니다.")


if __name__ == "__main__":
    main()
