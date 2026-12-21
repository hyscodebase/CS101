# Part 3. 네트워크 실습

[코스 지도](../../README.md) · [네트워크 전자책](../../book/03-network.md)

이 디렉터리는 Part 3의 34개 PDF(059–092)를 읽고 핵심 개념을 직접 확인할 수 있도록 다시 설계한 초급 실습 모음입니다. 원문 문장을 옮긴 요약본이 아니라, 합성 데이터와 localhost 통신으로 원리를 재현하는 독립적인 학습 자료입니다.

## 개념

통신 한 번은 링크, 인터넷, 전송, 응용 계층의 협력으로 완성됩니다. 이 모음은 같은 데이터를 계층마다 포장하고 식별하고 전달하는 과정을 작은 프로그램으로 분리해 보여 줍니다.

## 목표

- MAC 주소, IP 주소, 포트, URI가 식별하는 대상을 구분합니다.
- 합성 헤더와 상태 모형을 직접 바꾸며 프로토콜의 형식·순서·의미를 익힙니다.
- localhost 요청 한 번을 DNS 개념부터 HTTP 캐시·쿠키·분산까지 연결합니다.
- 안전한 실습 범위와 실제 운영 환경에 추가할 보호 장치를 판단합니다.

## 안전 원칙

- 모든 소켓 서버는 127.0.0.1에만 바인딩하고 운영체제가 고른 빈 포트(포트 0)를 사용합니다.
- 서버는 필요한 요청만 처리한 뒤 자동으로 종료합니다.
- 패킷 실습은 프로그램이 직접 만든 바이트열만 해석합니다. 관리자 권한, raw socket, 패킷 캡처가 필요 없습니다.
- 타인의 네트워크를 스캔하거나 캡처하지 마세요. 실제 캡처가 필요하다면 본인이 관리하고 사전 허가를 받은 실습망에서만 수행하고, 쿠키·토큰·개인정보를 공유하기 전에 반드시 제거하세요.
- nginx 예시는 로컬 학습용 안전 기본값입니다. 인터넷에 공개하려면 TLS, 인증, 방화벽, 비밀 관리, 로그 정책을 환경에 맞게 별도로 검토해야 합니다.

## 실행

- Python 3.10 이상을 권장합니다.
- 외부 패키지는 필요하지 않습니다.
- 저장소 루트에서 각 파일을 실행합니다.

```bash
python3 practice/part3-network/01-foundations/encapsulation_lab.py
```

각 실습 안내를 읽고 출력값을 먼저 예측한 뒤, 코드를 실행해 결과와 비교하세요.

## 권장 학습 순서

1. [네트워크 기초](01-foundations/README.md): 네트워크, 프로토콜, 계층, 캡슐화, 성능, 안전한 패킷 분석
2. [링크 계층](02-link-layer/README.md): Ethernet, CSMA/CD, 학습 스위치, VLAN
3. [인터넷 계층](03-internet-layer/README.md): IPv4/IPv6, ARP, ICMP, 서브넷, 주소 분류, 라우팅
4. [전송 계층](04-transport-layer/README.md): 포트, TCP/UDP, 상태, 재전송, 흐름·혼잡 제어
5. [응용 계층](05-application-layer/README.md): DNS, URI, 웹 계층, HTTP, 캐시, 쿠키, 협상, 로드 밸런싱, nginx

## 실습 목록

| 섹션 | 실행 예제 | 무엇을 확인하는가 |
|---|---:|---|
| 01 기초 | 3 | 계층별 헤더, 처리율·손실·지연, 합성 패킷 파싱 |
| 02 링크 | 4 | Ethernet 프레임, 충돌 백오프, MAC 학습, VLAN 격리 |
| 03 인터넷 | 6 | IP 표현, CIDR, 주소 성격, ARP, ICMP, 최장 프리픽스 |
| 04 전송 | 7 | 동적 포트, TCP/UDP 왕복, 헤더, 상태, ARQ, 윈도우 |
| 05 응용 | 8 | DNS, URI, 웹 계층, HTTP, ETag, 쿠키, 협상, 분산 |

총 28개의 Python 실행 예제가 있으며 모두 독립적으로 실행됩니다.

## 원본 34개 PDF 주제 커버리지

| ID | 원본 주제 | 연결 학습 자료와 실습 |
|---:|---|---|
| 059 | 네트워크 개관 | 전자책 1절, 01 README |
| 060 | 프로토콜과 캡슐화 | [`encapsulation_lab.py`](01-foundations/encapsulation_lab.py) |
| 061 | Wireshark | [`safe_packet_parser.py`](01-foundations/safe_packet_parser.py), 안전 원칙 |
| 062 | 네트워크 성능 | [`performance_lab.py`](01-foundations/performance_lab.py) |
| 063 | Ethernet | [`ethernet_frame.py`](02-link-layer/ethernet_frame.py) |
| 064 | 허브와 CSMA/CD | [`csma_cd_sim.py`](02-link-layer/csma_cd_sim.py) |
| 065 | 스위치와 VLAN | [`learning_switch.py`](02-link-layer/learning_switch.py), [`vlan_switch.py`](02-link-layer/vlan_switch.py) |
| 066 | IPv4와 IPv6 | [`ip_address_lab.py`](03-internet-layer/ip_address_lab.py) |
| 067 | ARP | [`arp_cache.py`](03-internet-layer/arp_cache.py) |
| 068 | ICMP | [`icmp_packet.py`](03-internet-layer/icmp_packet.py) |
| 069 | IP·ARP·ICMP 패킷 분석 | [`safe_packet_parser.py`](01-foundations/safe_packet_parser.py), [`icmp_packet.py`](03-internet-layer/icmp_packet.py) |
| 070 | IP 주소와 CIDR | [`subnet_lab.py`](03-internet-layer/subnet_lab.py) |
| 071 | IP 주소 분류 | [`address_classification.py`](03-internet-layer/address_classification.py) |
| 072 | 라우팅 | [`routing_table.py`](03-internet-layer/routing_table.py) |
| 073 | 포트 | [`ports_lab.py`](04-transport-layer/ports_lab.py) |
| 074 | 포트 확인 | [`ports_lab.py`](04-transport-layer/ports_lab.py)의 실제 동적 포트 관찰 |
| 075 | TCP와 UDP | [`tcp_roundtrip.py`](04-transport-layer/tcp_roundtrip.py), [`udp_roundtrip.py`](04-transport-layer/udp_roundtrip.py) |
| 076 | TCP·UDP 패킷 분석 | [`tcp_header.py`](04-transport-layer/tcp_header.py), [`safe_packet_parser.py`](01-foundations/safe_packet_parser.py) |
| 077 | TCP 연결 | [`tcp_roundtrip.py`](04-transport-layer/tcp_roundtrip.py), [`tcp_state_machine.py`](04-transport-layer/tcp_state_machine.py) |
| 078 | TCP 상태 | [`tcp_state_machine.py`](04-transport-layer/tcp_state_machine.py) |
| 079 | TCP 재전송 | [`retransmission_lab.py`](04-transport-layer/retransmission_lab.py) |
| 080 | 흐름·혼잡 제어 | [`flow_congestion.py`](04-transport-layer/flow_congestion.py) |
| 081 | DNS | [`dns_lab.py`](05-application-layer/dns_lab.py) |
| 082 | URI·URL·URN | [`uri_lab.py`](05-application-layer/uri_lab.py) |
| 083 | 웹 서버와 애플리케이션 서버 | [`web_server_layers.py`](05-application-layer/web_server_layers.py) |
| 084 | HTTP 특성 | [`web_server_layers.py`](05-application-layer/web_server_layers.py), 전자책 5절 |
| 085 | HTTP 메시지 | [`http_message.py`](05-application-layer/http_message.py) |
| 086 | HTTP 헤더 | [`http_message.py`](05-application-layer/http_message.py) |
| 087 | HTTP 요청·응답 관찰 | [`web_server_layers.py`](05-application-layer/web_server_layers.py) |
| 088 | HTTP 캐시 | [`cache_etag.py`](05-application-layer/cache_etag.py) |
| 089 | 쿠키와 세션 | [`cookie_session.py`](05-application-layer/cookie_session.py) |
| 090 | 콘텐츠 협상 | [`content_negotiation.py`](05-application-layer/content_negotiation.py) |
| 091 | 로드 밸런싱 | [`load_balancer.py`](05-application-layer/load_balancer.py) |
| 092 | nginx 로드 밸런싱 | [`nginx-safe.conf`](05-application-layer/nginx-safe.conf), 05 README |

## 관찰

각 프로그램은 결과만 보여 주지 않고 중간 헤더, 상태, 테이블 또는 선택 근거를 출력합니다. 실행 전에 다음 출력 한 줄을 예측하고, 예상이 틀렸다면 어느 계층의 규칙을 놓쳤는지 하위 README와 전자책에서 찾으세요.

## 변형

처음에는 상수 하나만 바꾸세요. 주소·프리픽스·포트·손실 위치·HTTP 헤더를 하나씩 바꾼 뒤 출력 차이를 기록합니다. 그다음 각 README의 확장 과제처럼 캐시 만료, 비정상 백엔드, 잘못된 길이 필드 등 실패 조건을 추가하세요.

## 자가점검

- [ ] 캡슐화와 역캡슐화를 계층 이름 없이도 설명할 수 있다.
- [ ] MAC 주소, IP 주소, 포트가 각각 무엇을 식별하는지 구분한다.
- [ ] CIDR과 최장 프리픽스 일치 결과를 손으로 계산할 수 있다.
- [ ] TCP의 신뢰성과 UDP의 단순성을 요구사항에 맞춰 선택할 수 있다.
- [ ] HTTP 메시지의 시작줄, 헤더, 빈 줄, 본문을 구분한다.
- [ ] 캐시, 쿠키, 로드 밸런싱이 해결하는 문제가 서로 다름을 설명한다.
- [ ] 패킷 분석과 서버 공개 전에 필요한 허가·개인정보·바인딩 범위를 확인한다.
