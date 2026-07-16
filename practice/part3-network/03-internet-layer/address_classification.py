#!/usr/bin/env python3
"""주소가 어느 특별 대역에 속하는지 명시적인 네트워크로 분류한다."""

import ipaddress

RANGES = [
    ("IPv4 loopback", ipaddress.ip_network("127.0.0.0/8")),
    ("IPv4 link-local", ipaddress.ip_network("169.254.0.0/16")),
    ("RFC1918 private", ipaddress.ip_network("10.0.0.0/8")),
    ("RFC1918 private", ipaddress.ip_network("172.16.0.0/12")),
    ("RFC1918 private", ipaddress.ip_network("192.168.0.0/16")),
    ("IPv4 multicast", ipaddress.ip_network("224.0.0.0/4")),
    ("문서용 TEST-NET-1", ipaddress.ip_network("192.0.2.0/24")),
    ("문서용 TEST-NET-2", ipaddress.ip_network("198.51.100.0/24")),
    ("문서용 TEST-NET-3", ipaddress.ip_network("203.0.113.0/24")),
    ("IPv6 loopback", ipaddress.ip_network("::1/128")),
    ("IPv6 link-local", ipaddress.ip_network("fe80::/10")),
    ("IPv6 unique-local", ipaddress.ip_network("fc00::/7")),
    ("IPv6 multicast", ipaddress.ip_network("ff00::/8")),
    ("IPv6 문서용", ipaddress.ip_network("2001:db8::/32")),
]


def classify(text: str) -> str:
    address = ipaddress.ip_address(text)
    for label, network in RANGES:
        if address.version == network.version and address in network:
            return label
    return "특별 대역 목록에 없음(실제 공인 사용 가능 여부는 할당 정책 확인 필요)"


def main() -> None:
    samples = [
        "127.0.0.1", "10.20.30.40", "172.31.1.2", "192.168.1.9",
        "169.254.10.2", "224.0.0.1", "203.0.113.8", "8.8.8.8",
        "::1", "fe80::1", "fd00::10", "2001:db8::99",
    ]
    for sample in samples:
        print(f"{sample:20} -> {classify(sample)}")
    print("\nNAT는 흔히 RFC1918 사설 주소와 공인 주소/포트를 변환합니다.")
    print("DHCP는 주소, 프리픽스, 게이트웨이, DNS 정보 등을 일정 기간 임대할 수 있습니다.")


if __name__ == "__main__":
    main()
