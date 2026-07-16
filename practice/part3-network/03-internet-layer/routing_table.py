#!/usr/bin/env python3
"""라우팅 테이블의 최장 프리픽스 일치와 metric 동률 해소를 재현한다."""

from dataclasses import dataclass
import ipaddress


@dataclass(frozen=True)
class Route:
    network: ipaddress.IPv4Network
    gateway: str
    interface: str
    metric: int


ROUTES = [
    Route(ipaddress.ip_network("0.0.0.0/0"), "192.168.50.1", "eth0", 100),
    Route(ipaddress.ip_network("10.0.0.0/8"), "192.168.50.2", "eth0", 50),
    Route(ipaddress.ip_network("10.1.0.0/16"), "192.168.50.3", "eth0", 30),
    Route(ipaddress.ip_network("10.1.2.0/24"), "직접 연결", "eth1", 10),
    Route(ipaddress.ip_network("10.1.2.0/24"), "192.168.50.4", "eth0", 90),
]


def select(destination_text: str) -> Route:
    destination = ipaddress.ip_address(destination_text)
    candidates = [route for route in ROUTES if destination in route.network]
    if not candidates:
        raise LookupError("일치하는 경로가 없습니다")
    return min(candidates, key=lambda route: (-route.network.prefixlen, route.metric))


def main() -> None:
    for destination in ["10.1.2.77", "10.1.9.1", "10.9.1.1", "203.0.113.5"]:
        route = select(destination)
        print(
            f"{destination:15} -> {str(route.network):15} "
            f"via {route.gateway:12} dev {route.interface} metric {route.metric}"
        )
    print("\n먼저 prefix 길이가 가장 긴 경로를 고르고, 길이가 같을 때 metric을 비교했습니다.")


if __name__ == "__main__":
    main()
