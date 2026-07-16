#!/usr/bin/env python3
"""표준 라이브러리 ipaddress로 IPv4와 IPv6 표현을 비교한다."""

import ipaddress


def bits(raw: bytes) -> str:
    return ".".join(f"{byte:08b}" for byte in raw)


def main() -> None:
    ipv4 = ipaddress.IPv4Address("192.0.2.34")
    ipv6 = ipaddress.IPv6Address("2001:db8:0:0:0:ff00:42:8329")

    print("[IPv4]")
    print("text       :", ipv4)
    print("integer    :", int(ipv4))
    print("packed     :", ipv4.packed.hex(" "))
    print("32 bits    :", bits(ipv4.packed))
    print("version/max:", ipv4.version, ipv4.max_prefixlen)

    print("\n[IPv6]")
    print("compressed :", ipv6.compressed)
    print("exploded   :", ipv6.exploded)
    print("packed len :", len(ipv6.packed), "bytes")
    print("version/max:", ipv6.version, ipv6.max_prefixlen)

    restored4 = ipaddress.ip_address(ipv4.packed)
    restored6 = ipaddress.ip_address(ipv6.packed)
    assert restored4 == ipv4 and restored6 == ipv6
    print("\n네트워크 바이트에서 두 주소를 원래대로 복원했습니다.")
    print("192.0.2.0/24와 2001:db8::/32는 문서·예제용 대역입니다.")


if __name__ == "__main__":
    main()
