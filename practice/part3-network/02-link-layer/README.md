# 02. 네트워크 액세스 계층

[네트워크 실습 목록](../README.md) · [전자책](../../../book/03-network.md)

## 개념

Ethernet 프레임은 같은 LAN에서 데이터를 운반합니다. 허브 기반 반이중 환경에서는 여러 장치가 하나의 충돌 도메인을 공유해 CSMA/CD가 필요했지만, 현대의 스위치 기반 전이중 Ethernet에서는 충돌이 일반적으로 발생하지 않습니다. 스위치는 들어온 프레임의 출발지 MAC과 포트를 학습하고 목적지를 알면 해당 포트에만 전달합니다. VLAN은 한 물리 스위치를 논리적으로 분리된 브로드캐스트 도메인처럼 사용하게 합니다.

## 목표

- Ethernet 헤더의 MAC 주소와 EtherType을 읽는다.
- 이진 지수 백오프가 충돌 후 대기 범위를 늘리는 이유를 설명한다.
- 플러딩, 포워딩, 필터링, 에이징을 재현한다.
- access 포트와 trunk 포트의 역할을 구분한다.

## 실행

```bash
python3 practice/part3-network/02-link-layer/ethernet_frame.py
python3 practice/part3-network/02-link-layer/csma_cd_sim.py
python3 practice/part3-network/02-link-layer/learning_switch.py
python3 practice/part3-network/02-link-layer/vlan_switch.py
```

## 관찰

- 0x0800, 0x86DD, 0x0806은 각각 IPv4, IPv6, ARP를 나타냅니다.
- 목적지 MAC을 모를 때는 입력 포트를 제외한 같은 영역으로 플러딩합니다.
- 서로 다른 VLAN의 access 포트는 같은 MAC 테이블이 있어도 직접 전달되지 않습니다.

## 변형

- EtherType을 IPv6로 바꾸세요.
- CSMA/CD 시드와 호스트 수를 바꾸고 충돌 횟수를 비교하세요.
- 학습 스위치의 AGE_LIMIT을 줄여 항목이 더 빨리 사라지게 하세요.
- trunk 허용 VLAN 목록에서 VLAN 20을 제거해 보세요.

## 자가점검

1. 허브와 스위치가 목적지 프레임을 다루는 방식은 어떻게 다른가요?
2. 브로드캐스트 도메인과 충돌 도메인은 같은 개념인가요?
3. VLAN 간 통신에 네트워크 계층 장비가 필요한 이유는?

---

[← 네트워크 기초](../01-foundations/README.md) · [인터넷 계층 →](../03-internet-layer/README.md)
