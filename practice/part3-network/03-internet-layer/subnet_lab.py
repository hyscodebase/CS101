#!/usr/bin/env python3
"""CIDR, 서브넷 분할, 주소 포함 관계를 계산한다."""

import ipaddress


def describe(network: ipaddress.IPv4Network) -> None:
    hosts = list(network.hosts())
    print(
        f"{str(network):18} mask={network.netmask} "
        f"network={network.network_address} broadcast={network.broadcast_address} "
        f"usable={len(hosts)}"
    )


def main() -> None:
    parent = ipaddress.ip_network("192.168.10.0/24")
    print("[/24를 /26으로 분할]")
    subnets = list(parent.subnets(new_prefix=26))
    for subnet in subnets:
        describe(subnet)

    interface = ipaddress.ip_interface("192.168.10.130/26")
    print("\n[호스트 주소에서 네트워크 찾기]")
    print("host       :", interface.ip)
    print("network    :", interface.network)
    print("first/last :", next(interface.network.hosts()), list(interface.network.hosts())[-1])

    candidates = ["192.168.10.129", "192.168.10.191", "192.168.10.192"]
    for candidate in candidates:
        address = ipaddress.ip_address(candidate)
        print(f"{candidate:15} in {interface.network}: {address in interface.network}")


if __name__ == "__main__":
    main()
