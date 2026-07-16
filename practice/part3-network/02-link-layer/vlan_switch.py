#!/usr/bin/env python3
"""access/trunk 포트가 VLAN 브로드캐스트 영역을 나누는 모습을 보인다."""

from dataclasses import dataclass
from typing import Optional, Union


@dataclass(frozen=True)
class Access:
    vlan: int


@dataclass(frozen=True)
class Trunk:
    allowed: frozenset[int]


PortMode = Union[Access, Trunk]


class VlanSwitch:
    def __init__(self, ports: dict[int, PortMode]) -> None:
        self.ports = ports

    def ingress_vlan(self, port: int, tag: Optional[int]) -> int:
        mode = self.ports[port]
        if isinstance(mode, Access):
            if tag is not None:
                raise ValueError("access 포트는 이 예제에서 태그 프레임을 거부합니다")
            return mode.vlan
        if tag is None or tag not in mode.allowed:
            raise ValueError("trunk 포트에는 허용된 VLAN 태그가 필요합니다")
        return tag

    def flood(self, in_port: int, tag: Optional[int] = None) -> list[tuple[int, Optional[int]]]:
        vlan = self.ingress_vlan(in_port, tag)
        outputs: list[tuple[int, Optional[int]]] = []
        for port, mode in self.ports.items():
            if port == in_port:
                continue
            if isinstance(mode, Access) and mode.vlan == vlan:
                outputs.append((port, None))       # access로 나갈 때 untagged
            elif isinstance(mode, Trunk) and vlan in mode.allowed:
                outputs.append((port, vlan))       # trunk로 나갈 때 tagged
        return outputs


def main() -> None:
    switch = VlanSwitch({
        1: Access(10),
        2: Access(10),
        3: Access(20),
        4: Trunk(frozenset({10, 20})),
    })
    print("port 1(VLAN 10) 브로드캐스트 ->", switch.flood(1))
    print("port 3(VLAN 20) 브로드캐스트 ->", switch.flood(3))
    print("port 4 trunk, tag 20 수신 ->", switch.flood(4, 20))
    print("VLAN 10 프레임은 VLAN 20 access 포트로 전달되지 않습니다.")


if __name__ == "__main__":
    main()
