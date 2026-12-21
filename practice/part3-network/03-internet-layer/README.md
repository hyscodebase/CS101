# 03. 인터넷 계층

[네트워크 실습 목록](../README.md) · [전자책](../../../book/03-network.md)

## 개념

IP는 서로 다른 LAN 사이에서 패킷을 전달할 논리 주소와 경로 선택의 기반을 제공합니다. IPv4는 32비트, IPv6는 128비트 주소를 사용합니다. CIDR의 프리픽스 길이는 네트워크 부분의 비트 수입니다. ARP는 같은 IPv4 링크에서 다음 홉의 IP를 MAC에 대응시키며, ICMP는 전달 오류나 진단 정보를 알립니다. 라우터는 일치하는 경로 중 가장 긴 프리픽스를 선택합니다.

## 목표

- IPv4/IPv6 주소를 정수·압축·확장 표기로 다룬다.
- 서브넷 범위와 포함 관계를 계산한다.
- private, loopback, link-local, multicast 등의 성격을 분류한다.
- ARP 캐시와 기본 게이트웨이의 관계를 설명한다.
- 권한 없는 raw socket 없이 ICMP 체크섬과 헤더를 이해한다.
- 최장 프리픽스 일치와 기본 경로를 재현한다.

## 실행

```bash
python3 practice/part3-network/03-internet-layer/ip_address_lab.py
python3 practice/part3-network/03-internet-layer/subnet_lab.py
python3 practice/part3-network/03-internet-layer/address_classification.py
python3 practice/part3-network/03-internet-layer/arp_cache.py
python3 practice/part3-network/03-internet-layer/icmp_packet.py
python3 practice/part3-network/03-internet-layer/routing_table.py
```

## 관찰

- ipaddress 모듈은 주소와 네트워크를 구분합니다. strict=False는 호스트 비트를 마스킹해 네트워크를 만듭니다.
- 원격 목적지에 보낼 Ethernet 프레임의 목적지 MAC은 원격 호스트가 아니라 현재 링크의 게이트웨이 MAC입니다.
- 기본 경로 0.0.0.0/0은 어떤 IPv4 주소와도 일치하지만 가장 덜 구체적입니다.

## 변형

- /24를 /26 네 개로 나누고 각 범위를 기록하세요.
- IPv6 문서용 대역 2001:db8::/32 안의 주소를 추가하세요.
- ARP 캐시 수명을 1초로 바꾸고 논리 시간을 진행하세요.
- 같은 프리픽스 길이에 서로 다른 metric을 넣어 선택을 확인하세요.

## 자가점검

1. IP와 MAC 주소가 해결하는 범위가 왜 다른가요?
2. 192.168.10.130/26의 네트워크 주소는 무엇인가요?
3. ICMP가 TCP처럼 전달 성공을 보장하지는 않는 이유는?
4. 최장 프리픽스 일치가 단순히 가장 낮은 metric 선택과 다른 점은?

---

[← 링크 계층](../02-link-layer/README.md) · [전송 계층 →](../04-transport-layer/README.md)
