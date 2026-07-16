#!/usr/bin/env python3
"""동일 링크의 다음 홉 IPv4를 MAC 주소로 해석하는 ARP 캐시 모형."""

from dataclasses import dataclass
import ipaddress


@dataclass
class Entry:
    mac: str
    expires_at: int


class ArpLab:
    def __init__(self) -> None:
        self.local_network = ipaddress.ip_network("192.168.50.0/24")
        self.gateway = ipaddress.ip_address("192.168.50.1")
        self.cache: dict[ipaddress.IPv4Address, Entry] = {}
        self.known = {
            ipaddress.ip_address("192.168.50.1"): "02:00:00:00:00:01",
            ipaddress.ip_address("192.168.50.20"): "02:00:00:00:00:20",
        }

    def next_hop(self, destination: ipaddress.IPv4Address) -> ipaddress.IPv4Address:
        return destination if destination in self.local_network else self.gateway

    def resolve(self, destination_text: str, now: int) -> str:
        destination = ipaddress.ip_address(destination_text)
        hop = self.next_hop(destination)
        cached = self.cache.get(hop)
        if cached and cached.expires_at > now:
            print(f"cache hit: {hop} -> {cached.mac}")
            return cached.mac

        print(f"ARP request(broadcast): 누가 {hop}을 사용합니까?")
        if hop not in self.known:
            raise LookupError(f"{hop}의 합성 ARP 응답이 없습니다")
        result = self.known[hop]
        print(f"ARP reply(unicast): {hop}은 {result}입니다")
        self.cache[hop] = Entry(result, now + 30)
        return result


def main() -> None:
    lab = ArpLab()
    print("같은 LAN 목적지:", lab.resolve("192.168.50.20", now=0))
    print("같은 목적지 재요청:", lab.resolve("192.168.50.20", now=5))
    print("원격 IP 목적지:", lab.resolve("203.0.113.9", now=6))
    print("캐시 만료 뒤:", lab.resolve("192.168.50.20", now=40))
    print("\n원격 호스트의 MAC이 아니라 현재 링크의 기본 게이트웨이 MAC을 사용합니다.")


if __name__ == "__main__":
    main()
