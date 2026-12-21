# 3부. 네트워크: 주소에서 웹 응답까지

[전자책 목차](README.md) · [네트워크 실습](../practice/part3-network/README.md)

네트워크를 공부할 때 가장 어려운 점은 용어가 많다는 사실보다, 같은 데이터가 계층마다 다른 이름과 주소를 가진다는 사실이다. 브라우저에서 주소를 입력하면 HTTP 메시지는 TCP 또는 QUIC에 실리고, IP 패킷이 되고, 현재 링크에서는 Ethernet 프레임이 된다. 목적지에서는 이 포장을 반대로 벗긴다.

이 장에서는 34개 자료에서 다룬 네트워크 개념을 패킷 분석과 로컬 통신 실습으로 확인한다.

## 이 장을 공부하는 법

한 절을 읽은 뒤 연결된 코드를 실행하고 다음 세 문장을 직접 완성한다.

1. 이 계층이 식별하는 대상은 〔빈칸〕이다.
2. 이 계층의 헤더에서 꼭 보고 싶은 값은 〔빈칸〕이다.
3. 이 계층에서 문제가 생기면 관찰할 현상은 〔빈칸〕이다.

네트워크는 암기 과목처럼 보이지만 실제로는 “누가, 누구에게, 어떤 규칙으로, 어느 경로를 통해, 얼마나 확실하게”를 반복해서 묻는 과목이다.

---

## 1. 전체 그림

### 1.1 노드, 링크, 메시지

컴퓨터 네트워크는 여러 장치가 정보를 주고받는 통신 구조다.

- 노드: 노트북, 휴대전화, 서버, 스위치, 라우터처럼 통신에 참여하는 장치
- 링크: 구리선, 광섬유, 무선처럼 신호가 지나가는 연결
- 메시지: 문서, 이미지, JSON, 음성처럼 전달하려는 정보

호스트는 메시지를 만들거나 소비하는 종단 시스템을 주로 뜻한다. 라우터와 스위치는 중간에서 전달을 돕지만, 한 장치가 언제나 한 역할만 하는 것은 아니다. 가정용 공유기 하나가 라우터, 스위치, 무선 AP, DHCP 서버, NAT 장치 역할을 함께 할 수도 있다.

LAN은 한정된 지역의 네트워크이고 WAN은 떨어진 LAN들을 잇는다. 인터넷은 한 회사의 단일 네트워크가 아니라 수많은 네트워크가 합의된 프로토콜로 연결된 “네트워크의 네트워크”다.

클라이언트와 서버도 장치의 영구 신분이 아니라 상호작용 속 역할이다. 요청을 보내는 쪽이 클라이언트, 그 요청에 응답하는 쪽이 서버다. 한 백엔드가 다른 API를 호출하면 첫 요청에는 서버였던 프로세스가 다음 요청에는 클라이언트가 된다.

### 1.2 패킷 교환

큰 데이터를 작은 단위로 나누어 여러 통신이 링크를 나눠 쓰게 하는 방식을 패킷 교환이라 한다. 패킷에는 보통 다음 요소가 있다.

- header: 전달과 해석에 필요한 부가 정보
- payload: 현재 계층이 운반하는 내용
- trailer: 뒤에 붙는 오류 검출 정보 등, 프로토콜에 따라 존재

전용 회선을 먼저 확보하는 회선 교환은 자원과 전송률을 예측하기 쉽지만, 아무 데이터도 보내지 않는 동안에도 회선을 점유할 수 있다. 패킷 교환은 링크를 효율적으로 공유하지만 큐 대기, 지연 변화, 손실이 생길 수 있다.

### 1.3 프로토콜은 대화의 계약

프로토콜은 단순한 파일 형식이 아니다.

- syntax: 비트와 필드가 어떻게 배치되는가
- semantics: 각 값이 무엇을 뜻하는가
- timing/order: 언제 무엇을 보내고 어떤 순서를 지키는가

예를 들어 “첫 4바이트는 본문 길이이며, 그 길이만큼 UTF-8 데이터를 보낸 후 응답을 기다린다”는 작은 응용 프로토콜이 될 수 있다. 양쪽이 길이의 바이트 순서나 문자 인코딩에 합의하지 않으면 같은 바이트를 다르게 해석한다.

### 1.4 계층 모델과 캡슐화

OSI 7계층은 개념을 세밀하게 나누고, TCP/IP 모델은 실제 인터넷 프로토콜 묶음을 설명할 때 자주 쓴다.

| TCP/IP 관점 | 주된 질문 | 예 |
|---|---|---|
| 응용 | 애플리케이션이 어떤 의미의 메시지를 교환하는가? | HTTP, DNS |
| 전송 | 어느 프로세스까지, 어떤 전달 성질로 보낼까? | TCP, UDP |
| 인터넷 | 다른 네트워크의 어느 인터페이스까지 갈까? | IPv4, IPv6, ICMP |
| 네트워크 액세스 | 현재 링크에서 어느 장치로 보낼까? | Ethernet, Wi-Fi |

송신 측에서 응용 데이터에 TCP 헤더, IP 헤더, Ethernet 헤더가 차례로 붙는 것이 캡슐화다. 수신 측은 Ethernet 헤더를 읽고 벗긴 뒤 IP, TCP, 응용 데이터 순으로 올린다. 이를 역캡슐화라 한다.

```text
응용 데이터
  -> [TCP header | 응용 데이터]
  -> [IP header | TCP header | 응용 데이터]
  -> [Ethernet header | IP header | TCP header | 응용 데이터 | FCS]
```

“패킷”은 넓은 뜻의 데이터 단위로 흔히 쓰인다. 엄밀히 구분할 때는 Ethernet frame, IP packet 또는 datagram, TCP segment, UDP datagram이라고 부른다.

실습: [`encapsulation_lab.py`](../practice/part3-network/01-foundations/encapsulation_lab.py)

### 1.5 속도를 한 숫자로 말할 수 없는 이유

네트워크 상품의 100 Mbps는 초당 100 megabit의 명목 용량이지, 100 MB 파일이 1초에 도착한다는 뜻이 아니다. 8 bit가 1 byte이고 헤더, 경쟁 트래픽, 서버 처리, 지연, 손실과 재전송이 있다.

- bandwidth: 링크가 수용할 수 있는 이론적 또는 설정상 용량
- throughput: 일정 시간에 실제로 전달한 전체 비트
- goodput: 그중 헤더와 재전송을 뺀 유용한 응용 데이터
- latency: 데이터가 목적지에 도착하는 데 걸린 시간
- RTT: 보내고 응답을 받기까지의 왕복 시간
- packet loss: 보낸 패킷 중 목적지에 도달하지 못한 비율
- jitter: 지연이 시간에 따라 달라지는 정도

지연은 전파 지연, 전송 지연, 장비 처리 지연, 큐 대기 지연으로 나누어 생각할 수 있다. 대역폭을 늘려도 멀리 떨어진 두 지점의 전파 시간은 사라지지 않는다. 반대로 RTT가 짧아도 링크 용량이 작으면 큰 파일은 오래 걸린다.

실습: [`performance_lab.py`](../practice/part3-network/01-foundations/performance_lab.py)

### 1.6 패킷 분석의 안전선

패킷 분석 도구는 문제의 계층과 실제 헤더를 찾는 데 유용하다. 하지만 캡처 파일에는 세션 쿠키, 토큰, 내부 IP, DNS 이름, 개인 메시지가 들어갈 수 있다.

안전한 순서는 다음과 같다.

1. 본인이 관리하거나 명시적 허가를 받은 네트워크인지 확인한다.
2. 가능한 한 localhost와 합성 패킷으로 먼저 재현한다.
3. 목적에 필요한 인터페이스, 호스트, 포트, 시간만 필터링한다.
4. 공유 전에 payload와 식별 정보를 삭제하거나 익명화한다.
5. 캡처 파일을 비밀 자료처럼 저장하고 필요가 끝나면 정책에 따라 폐기한다.

와이어샤크 설치 자체가 다른 사람의 통신을 열람할 권한을 주는 것은 아니다. 이 저장소는 raw socket이나 실트래픽 캡처 없이 바이트 파싱을 연습한다.

실습: [`safe_packet_parser.py`](../practice/part3-network/01-foundations/safe_packet_parser.py)

---

## 2. 네트워크 액세스 계층

### 2.1 Ethernet과 프레임

Ethernet은 유선 LAN에서 널리 쓰이는 기술군이며 IEEE 802.3 계열 표준으로 발전해 왔다. 표기에서 1000BASE-T는 대략 1 Gbps, baseband, twisted-pair 매체를 뜻한다. 표준 이름은 속도뿐 아니라 케이블, 거리, 인코딩 같은 조건도 포함하므로 이름만 보고 모든 특성을 추측해서는 안 된다.

Ethernet II 프레임에서 초급자가 먼저 볼 필드는 다음과 같다.

| 필드 | 역할 |
|---|---|
| destination MAC | 현재 LAN에서 받을 인터페이스 |
| source MAC | 보낸 인터페이스 |
| EtherType | payload가 IPv4, IPv6, ARP 중 무엇인지 |
| payload | 상위 계층 데이터 |
| FCS | 전송 중 오류를 검출하는 CRC |

대표 EtherType은 IPv4 0x0800, ARP 0x0806, IPv6 0x86DD다. MAC 주소는 48비트가 일반적이다. “물리 주소”라고 부르지만 소프트웨어로 변경되거나 가상 인터페이스에 만들어질 수 있으므로 절대 변하지 않는 신분증으로 이해하면 곤란하다.

NIC는 신호와 프레임 사이를 연결하고, 자신이 받아야 할 프레임인지 판단하며, 오류 검출과 일부 오프로딩을 수행할 수 있다. 프리앰블과 FCS가 운영체제 캡처 결과에 항상 보이는 것은 아니다. NIC가 먼저 처리하기 때문이다.

실습: [`ethernet_frame.py`](../practice/part3-network/02-link-layer/ethernet_frame.py)

### 2.2 허브와 CSMA/CD

허브는 들어온 신호를 다른 포트로 반복한다. 목적지 MAC을 이해하지 않으며, 연결된 장치들이 하나의 충돌 도메인을 공유한다. 반이중 링크에서 두 장치가 동시에 송신하면 신호가 충돌할 수 있다.

CSMA/CD의 사고 과정은 다음과 같다.

1. Carrier Sense: 전송 전에 매체가 사용 중인지 듣는다.
2. Multiple Access: 여러 장치가 같은 매체에 접근한다.
3. Collision Detection: 충돌을 감지하면 jam 신호를 알리고 중단한다.
4. 무작위 backoff 후 재시도한다. 충돌이 반복되면 대기 후보 범위를 키운다.

현재의 스위치 기반 전이중 Ethernet에서는 포트별 링크가 분리되어 이 충돌 방식이 일반적이지 않다. CSMA/CD는 현대 네트워크 장애를 모두 설명하는 규칙이 아니라 공유 반이중 Ethernet을 이해하는 역사적 핵심이다.

실습: [`csma_cd_sim.py`](../practice/part3-network/02-link-layer/csma_cd_sim.py)

### 2.3 학습 스위치

스위치는 수신 프레임의 source MAC과 들어온 포트를 MAC 주소 테이블에 기록한다. destination MAC을 이미 알면 그 포트로만 전달한다.

- learning: source MAC과 입력 포트 기록
- flooding: 목적지를 모르면 입력 포트를 제외한 관련 포트로 전달
- forwarding: 목적지 포트로 전달
- filtering: 목적지가 입력 포트와 같으면 다른 포트로 내보내지 않음
- aging: 오래 사용하지 않은 학습 항목 삭제

브로드캐스트와 일부 멀티캐스트는 여러 포트로 퍼질 수 있다. 따라서 “스위치는 언제나 한 포트로만 보낸다”도 정확하지 않다.

실습: [`learning_switch.py`](../practice/part3-network/02-link-layer/learning_switch.py)

### 2.4 VLAN

VLAN은 한 물리 스위치 안에서 논리적인 LAN, 즉 브로드캐스트 도메인을 나눈다. 부서나 보안 영역을 물리적 자리와 독립적으로 구분할 수 있다.

- access port: 보통 하나의 VLAN에 속한 단말을 연결하고 단말 쪽 프레임은 태그가 없음
- trunk port: 여러 VLAN의 프레임을 VLAN 태그와 함께 장비 사이에 운반

서로 다른 VLAN은 링크 계층에서 직접 통신하지 않는다. VLAN 간 통신에는 라우터 또는 L3 스위치의 라우팅이 필요하고, 그 경계에서 접근 제어 정책을 적용해야 한다. VLAN은 유용한 분리 수단이지만 암호화나 완전한 보안 경계 그 자체는 아니다.

실습: [`vlan_switch.py`](../practice/part3-network/02-link-layer/vlan_switch.py)

---

## 3. 인터넷 계층

### 3.1 IP의 약속과 한계

링크 계층 주소는 현재 LAN의 다음 전달 대상을 찾는 데 적합하다. IP 주소는 네트워크 부분과 호스트 부분을 계층적으로 나눠, 여러 네트워크를 거치는 경로를 집계할 수 있게 한다.

IP는 기본적으로 best effort다. 패킷이 반드시 도착하거나, 순서가 유지되거나, 한 번만 도착한다고 보장하지 않는다. 연결을 먼저 수립하지도 않는다. 필요한 신뢰성은 TCP나 응용 프로토콜이 보완한다.

### 3.2 IPv4 헤더

IPv4 주소는 32비트이며 네 개의 8비트 값을 점으로 구분해 쓴다. 헤더에서 먼저 익힐 필드는 다음과 같다.

- Version과 IHL: IPv4인지, 헤더 길이가 얼마인지
- Total Length: 헤더를 포함한 패킷 전체 길이
- Identification, Flags, Fragment Offset: IPv4 단편화와 재조합 정보
- TTL: 라우터를 지날 때 감소해 무한 순환을 막는 수명
- Protocol: payload가 TCP(6), UDP(17), ICMP(1) 등 무엇인지
- Header Checksum: IPv4 헤더 오류 검출
- Source와 Destination Address

링크의 MTU보다 큰 IPv4 패킷은 조건에 따라 단편화될 수 있다. 단편 하나가 유실되어도 원본 전체 재조립이 실패하고 중간 장비 처리도 복잡해진다. 실무에서는 Path MTU Discovery와 적절한 상위 계층 크기로 불필요한 단편화를 피하는 것이 중요하다.

### 3.3 IPv6

IPv6 주소는 128비트이며 16비트 묶음을 16진수로 쓴다. 한 번만 연속된 0 묶음을 ::로 줄일 수 있고, 각 묶음의 앞 0을 생략할 수 있다.

```text
2001:0db8:0000:0000:0000:ff00:0042:8329
2001:db8::ff00:42:8329
```

IPv6 기본 헤더는 IPv4보다 고정적이고, 선택 기능은 확장 헤더로 잇는다. 라우터가 IPv4처럼 임의로 단편화하지 않으며, 필요한 경우 송신 측이 Fragment 확장 헤더를 사용한다. IPv6 도입은 주소만 길게 바꾸는 일이 아니라 DNS AAAA, 방화벽, 모니터링, 애플리케이션 바인딩까지 함께 점검하는 작업이다.

실습: [`ip_address_lab.py`](../practice/part3-network/03-internet-layer/ip_address_lab.py)

### 3.4 ARP: 다음 홉의 MAC 찾기

IPv4 패킷을 Ethernet으로 보내려면 현재 링크에서 사용할 destination MAC이 필요하다. ARP는 같은 링크에서 IPv4 주소를 MAC 주소로 대응시킨다.

1. 송신자가 “이 IPv4를 가진 장치는 누구인가?”라는 요청을 브로드캐스트한다.
2. 해당 장치가 자신의 MAC을 담아 응답한다.
3. 송신자는 대응을 일정 시간 캐시에 저장한다.

목적지 IP가 다른 네트워크에 있으면 원격 서버의 MAC을 찾지 않는다. 현재 링크에서 다음 홉인 기본 게이트웨이의 MAC을 ARP로 찾는다. 라우터를 하나 지날 때마다 링크 헤더는 새 링크에 맞게 바뀌지만 IP 목적지 주소는 일반적인 전달 중 그대로 유지된다.

ARP는 인증 프로토콜이 아니어서 거짓 응답을 이용한 공격 위험이 있다. 운영망에서는 스위치 보안 기능, 세그먼트 분리, 암호화된 상위 프로토콜과 탐지가 함께 필요하다.

실습: [`arp_cache.py`](../practice/part3-network/03-internet-layer/arp_cache.py)

### 3.5 ICMP: 전달 과정의 피드백

ICMP는 IP 전달 과정의 오류 보고와 진단 정보를 전달한다. 메시지는 Type과 Code 조합으로 뜻을 구분한다.

- Echo Request / Echo Reply: ping의 기본
- Destination Unreachable: 네트워크, 호스트, 포트 등에 도달할 수 없음
- Time Exceeded: TTL이 0이 됨

traceroute 계열 도구는 TTL을 변화시키며 중간 라우터의 Time Exceeded 응답을 관찰할 수 있다. 그러나 ICMP가 차단되거나 속도 제한되는 환경도 있다. ping 응답이 없다는 사실만으로 호스트 전체가 꺼졌다고 단정할 수 없고, 응답이 있다는 사실만으로 응용 서비스가 정상이라고 단정할 수도 없다.

ICMP는 IP의 상태를 알려 주지만 TCP의 순서 보장과 재전송을 대신하지 않는다.

실습: [`icmp_packet.py`](../practice/part3-network/03-internet-layer/icmp_packet.py)

### 3.6 CIDR과 서브넷

IP 주소의 앞부분을 네트워크, 뒷부분을 호스트 영역으로 쓴다. CIDR의 /n은 앞에서부터 네트워크에 속한 비트 수다. 192.168.10.130/26의 mask는 255.255.255.192다.

마지막 옥텟을 이진수로 AND 하면 다음과 같다.

```text
130       = 10000010
mask 192  = 11000000
AND       = 10000000 = 128
```

따라서 네트워크는 192.168.10.128/26이고 범위는 .128부터 .191까지다. 전통적인 IPv4 서브넷에서 .128은 네트워크 주소, .191은 브로드캐스트 주소이며 일반 호스트 범위는 `.129`부터 `.190`까지다. /31 점대점 링크 같은 예외가 있으므로 무조건 모든 서브넷에서 2개를 빼는 공식으로만 외우지 않는다.

A, B, C 클래스 기반 주소 체계는 역사와 면접 용어를 이해하는 데 도움이 되지만, 현대 라우팅과 할당은 가변 길이 CIDR을 중심으로 한다.

실습: [`subnet_lab.py`](../practice/part3-network/03-internet-layer/subnet_lab.py)

### 3.7 주소의 성격과 할당

대표적인 IPv4 사설 대역은 다음과 같다.

- 10.0.0.0/8
- 172.16.0.0/12
- 192.168.0.0/16

사설 주소는 여러 조직에서 반복 사용할 수 있고 인터넷에서 전역 라우팅되는 주소가 아니다. NAT/PAT 장치는 흔히 내부 사설 주소와 포트를 외부 주소와 포트에 대응시킨다. 이는 IPv4 주소 절약에 기여하지만 종단 간 연결성, 상태 추적, 일부 프로토콜을 복잡하게 한다. NAT 자체를 방화벽이나 암호화로 오해하면 안 된다.

그 밖에도 loopback, link-local, multicast, 문서용처럼 특별한 대역이 있다. “사설이 아니면 공인”이라는 이분법만으로 분류하지 않는다.

주소 할당은 수동 정적 설정 또는 DHCP 임대로 할 수 있다. DHCP는 보통 Discover, Offer, Request, Acknowledge 흐름으로 주소뿐 아니라 prefix, gateway, DNS 서버 같은 설정을 제공한다. 임대 시간이 있으므로 동적 주소가 영구 신분은 아니다.

실습: [`address_classification.py`](../practice/part3-network/03-internet-layer/address_classification.py)

### 3.8 라우팅

라우터는 목적지 IP와 라우팅 테이블을 비교해 다음 홉과 출력 인터페이스를 선택한다. 테이블에는 다음 정보가 있을 수 있다.

- destination prefix
- next-hop gateway
- outgoing interface
- metric 또는 preference

여러 항목이 일치하면 가장 긴 prefix, 즉 가장 구체적인 경로를 먼저 고른다. 10.1.2.7은 0.0.0.0/0, 10.0.0.0/8, 10.1.0.0/16, 10.1.2.0/24에 모두 포함되지만 /24가 선택된다. prefix 길이가 같은 후보 사이에서 metric이나 프로토콜 우선순위를 비교할 수 있다.

0.0.0.0/0은 더 구체적인 경로가 없을 때 쓰는 IPv4 기본 경로다. 정적 라우팅은 관리자가 경로를 넣고, 동적 라우팅은 프로토콜로 경로 정보를 교환한다. 한 자율 시스템 내부에는 OSPF 같은 IGP, 자율 시스템 사이에는 BGP 같은 EGP가 쓰인다. “최적”은 언제나 물리적으로 가장 짧다는 뜻이 아니라 정책과 metric으로 선택된 경로다.

실습: [`routing_table.py`](../practice/part3-network/03-internet-layer/routing_table.py)

---

## 4. 전송 계층

### 4.1 포트와 소켓

IP 주소가 네트워크 인터페이스를 식별하면 포트는 그 호스트에서 통신할 애플리케이션 종단점을 구분한다. 포트 번호는 16비트로 0–65535다.

| 범위 | 관례 |
|---:|---|
| 0–1023 | well-known/system |
| 1024–49151 | registered/user |
| 49152–65535 | dynamic/private |

서버는 알려진 포트를 사용할 수 있고 클라이언트는 연결할 때 운영체제가 고른 임시 포트를 흔히 쓴다. 하지만 범위는 관례와 운영체제 정책이며, 실제 서비스와 포트의 대응을 숫자만으로 확정하면 안 된다.

연결을 구분할 때는 protocol, source IP, source port, destination IP, destination port의 조합을 생각한다. TCP 53과 UDP 53은 별개의 종단점이다.

실습: [`ports_lab.py`](../practice/part3-network/04-transport-layer/ports_lab.py)

### 4.2 TCP와 UDP 선택

| 관점 | TCP | UDP |
|---|---|---|
| 형태 | 연결 지향 바이트 스트림 | 비연결 데이터그램 |
| 순서·중복 | 순서대로 한 번 전달하도록 보정 | 기본 보장 없음 |
| 손실 | ACK와 재전송으로 보정 | 응용이 필요하면 설계 |
| 흐름·혼잡 제어 | 제공 | 기본 제공하지 않음 |
| 메시지 경계 | 보존하지 않음 | 데이터그램 경계 보존 |
| 대표 사용 | HTTP/1.1·2, SSH, DB 연결 | DNS 일부, 실시간 전송, QUIC의 기반 |

UDP가 “항상 더 빠른 TCP”인 것은 아니다. UDP 위 애플리케이션이 신뢰성, 혼잡 제어, 암호화, 연결 관리를 다시 구현하면 비용이 생긴다. HTTP/3가 UDP를 직접 단순 사용한다기보다, UDP 위의 QUIC이 신뢰성 있는 스트림과 보안을 제공한다고 이해해야 한다.

실습: [`tcp_roundtrip.py`](../practice/part3-network/04-transport-layer/tcp_roundtrip.py), [`udp_roundtrip.py`](../practice/part3-network/04-transport-layer/udp_roundtrip.py)

### 4.3 전송 헤더

UDP 헤더의 핵심은 source port, destination port, length, checksum으로 작다. TCP 헤더에는 port 외에 다음 필드가 있다.

- Sequence Number: 이 세그먼트 데이터의 첫 바이트 번호
- Acknowledgment Number: 다음에 받고 싶은 바이트 번호
- Data Offset: TCP 헤더 길이
- Flags: SYN, ACK, FIN, RST 등 제어 정보
- Window: 수신 측이 알리는 여유
- Checksum: pseudo-header를 포함한 오류 검출

checksum은 우연한 비트 오류 검출 수단이지 악의적 변조를 막는 암호학적 인증이 아니다.

실습: [`tcp_header.py`](../practice/part3-network/04-transport-layer/tcp_header.py)

### 4.4 TCP 연결과 상태

대표적인 연결 수립은 three-way handshake다.

1. 클라이언트가 SYN과 초기 순서 번호를 보낸다.
2. 서버가 SYN+ACK와 자신의 초기 순서 번호를 보낸다.
3. 클라이언트가 ACK한다.

이 과정은 양쪽의 송수신 가능성과 순서 번호 공간을 확인한다. 서버는 CLOSED에서 passive open 후 LISTEN, SYN을 받으면 SYN_RECEIVED, ACK를 받으면 ESTABLISHED로 간다. 클라이언트는 active open 후 SYN_SENT를 거쳐 ESTABLISHED가 된다.

연결 종료에는 FIN과 ACK가 양방향으로 오간다. 먼저 닫은 쪽은 흔히 TIME_WAIT에서 기다린다. 마지막 ACK이 유실된 경우 다시 응답할 수 있고, 오래된 세그먼트가 같은 주소·포트의 새 연결에 섞일 가능성을 줄인다. RST는 정상적인 양방향 종료와 다른 즉시 재설정 신호다.

TCP는 바이트 스트림이므로 send 한 번과 recv 한 번의 경계가 대응하지 않는다. 응용 프로토콜은 고정 길이, 길이 prefix, 구분자 또는 연결 종료 같은 framing 규칙을 가져야 한다.

실습: [`tcp_state_machine.py`](../practice/part3-network/04-transport-layer/tcp_state_machine.py)

### 4.5 재전송과 ARQ

TCP 송신자는 ACK와 타이머로 전달 상태를 추정한다. 확인되지 않은 데이터는 timeout 뒤 재전송할 수 있고, 같은 ACK가 반복되면 누락을 빠르게 추정해 타이머 전에 재전송할 수 있다.

- Stop-and-Wait: 하나를 보내고 확인한 뒤 다음을 보냄
- Go-Back-N: 여러 개를 보내되 누락 이후 구간을 다시 보냄, 누적 ACK와 잘 맞음
- Selective Repeat: 받은 것은 보관하고 누락된 것만 다시 보냄

실제 TCP는 위 교과서 모형 하나와 완전히 같지 않다. 누적 ACK, 중복 ACK, RTT 기반 재전송 시간, 선택 확인(SACK) 등 여러 기능을 사용한다. ACK가 왔다는 것은 상대 TCP가 바이트를 받았다는 뜻이지, 상대 애플리케이션의 업무 처리가 성공했다는 뜻은 아니다.

실습: [`retransmission_lab.py`](../practice/part3-network/04-transport-layer/retransmission_lab.py)

### 4.6 흐름 제어와 혼잡 제어

둘 다 “너무 많이 보내지 않기”처럼 보이지만 보호 대상이 다르다.

- flow control: 느린 수신자의 버퍼를 넘치지 않게 함
- congestion control: 중간 네트워크 경로를 과부하시키지 않게 함

수신자는 advertised receive window(rwnd)로 여유를 알린다. 송신자는 ACK 없이 보낼 수 있는 바이트 범위를 움직이는 sliding window로 파이프라이닝한다.

혼잡 제어는 congestion window(cwnd)를 운용한다. 대표적인 학습 모형에서 slow start는 ACK가 오면 cwnd를 빠르게 키우고, 임계값 뒤 congestion avoidance는 더 천천히 키운다. 손실을 혼잡 신호로 판단하면 창을 줄이고, 중복 ACK 조건에서는 fast retransmit/recovery를 수행할 수 있다.

대략적인 비행 중 데이터 제한은 다음처럼 생각할 수 있다.

```text
in-flight data <= min(rwnd, cwnd)
```

이는 원리를 위한 단순화다. 실제 운영체제는 CUBIC, BBR 등 다양한 알고리즘, pacing, window scaling을 쓸 수 있다. 혼잡이 반드시 물리 대역폭 부족만으로 생기는 것도 아니다. 큐, 무선 손실, CPU 과부하가 관찰에 영향을 줄 수 있다.

실습: [`flow_congestion.py`](../practice/part3-network/04-transport-layer/flow_congestion.py)

---

## 5. 응용 계층과 웹

### 5.1 DNS

DNS는 도메인 이름을 여러 자원 레코드와 연결하는 분산·계층형 데이터베이스다. 단순히 “도메인을 IP 하나로 바꾸는 서버”보다 역할이 넓다.

질의 흐름에 등장하는 역할은 다음과 같다.

- stub resolver: 애플리케이션 또는 운영체제의 작은 질의 기능
- recursive resolver: 클라이언트를 대신해 결과를 찾고 캐시
- root name server: 관련 TLD 서버 방향 안내
- TLD name server: 해당 하위 도메인의 authoritative 서버 안내
- authoritative name server: 도메인 영역의 최종 레코드 제공

resolver가 다른 서버에 다음 위치를 반복해서 묻는 것은 iterative한 탐색이고, 클라이언트가 recursive resolver에 최종 답을 요구하는 것은 recursive 질의다.

| 레코드 | 뜻 |
|---|---|
| A | IPv4 주소 |
| AAAA | IPv6 주소 |
| CNAME | 다른 정규 이름에 대한 별칭 |
| NS | 영역의 권한 있는 name server |
| SOA | 영역의 시작과 관리·갱신 정보 |

레코드는 TTL 동안 캐시될 수 있다. TTL이 길면 질의 부하와 지연은 줄지만 변경 전파가 느려질 수 있다. DNS 답을 받았다고 서버가 정상 작동하는 것은 아니고, DNS는 기본 설정만으로 응답의 진위를 암호학적으로 보장하지도 않는다.

실습: [`dns_lab.py`](../practice/part3-network/05-application-layer/dns_lab.py)

### 5.2 URI로 자원 식별하기

URI는 자원을 식별하는 문자열의 넓은 개념이다. URL은 위치 중심 식별자이고 URN은 이름 중심 식별자다. 일반적인 URL을 나누면 다음과 같다.

```text
https://user@example.test:8443/lessons/1?lang=ko#quiz
|scheme|-------- authority --------|--path---| query |fragment
```

- scheme: 사용할 식별·접근 방식
- authority: userinfo, host, port
- path: 계층적 자원 경로
- query: 서버에 전달할 매개변수
- fragment: 자원 내부의 조각, 보통 HTTP 요청에는 보내지 않음

URL은 로그, 방문 기록, Referer 등에 남을 수 있으므로 비밀번호와 비밀 토큰을 넣지 않는다. percent-encoding과 문자 디코딩을 임의로 여러 번 적용하면 경로 검증 우회가 생길 수 있어 프레임워크의 검증된 파서를 사용한다.

실습: [`uri_lab.py`](../practice/part3-network/05-application-layer/uri_lab.py)

### 5.3 웹 서버와 애플리케이션 서버

정적 자원은 요청자나 시점에 관계없이 저장된 파일을 그대로 제공할 수 있다. 동적 자원은 사용자, 데이터베이스, 시간, 권한, 입력에 따라 계산된다.

전통적으로 웹 서버는 정적 파일, TLS 종료, reverse proxy에 강하고, 웹 애플리케이션 서버는 업무 로직과 동적 응답을 담당한다고 설명한다. 현대 제품과 프레임워크의 기능은 겹칠 수 있으므로 이름보다 책임을 본다.

```text
client -> reverse proxy/web server -> application instances -> database/cache
```

분리하면 정적 처리 효율, 보안 경계, 독립 확장, 여러 애플리케이션 연결에 이점이 있다. 반면 홉, 설정, 장애 지점, 관측 복잡도가 늘어난다. 작은 서비스에는 한 프로세스가 더 단순할 수 있다.

실습: [`web_server_layers.py`](../practice/part3-network/05-application-layer/web_server_layers.py)

### 5.4 HTTP의 성질과 버전

HTTP는 요청과 응답으로 자원 표현을 교환하는 응용 프로토콜이다.

- client-server: 요청한 쪽과 응답한 쪽의 역할 분리
- media-independent: Content-Type으로 HTML, JSON, 이미지 등 다양한 표현 전달
- stateless semantics: 각 요청을 처리할 정보를 요청 자체가 갖는 것이 확장에 유리
- connection reuse: HTTP 의미의 요청은 독립적이어도 기반 연결은 재사용 가능

“HTTP는 비연결”이라는 표현은 요청 사이에 애플리케이션 상태나 전용 연결을 영구 유지하지 않는 설계 의도를 설명할 때 쓰이지만, HTTP/1.1 keep-alive와 HTTP/2 연결 다중화처럼 실제 전송 연결을 재사용한다. 의미의 stateless와 전송 연결 수명을 구분해야 한다.

- HTTP/0.9: 단순 GET 중심
- HTTP/1.0: 상태줄과 헤더, 다양한 메서드
- HTTP/1.1: 기본 지속 연결, Host 필수
- HTTP/2: 이진 프레이밍, 한 연결의 다중 스트림, 헤더 압축
- HTTP/3: UDP 위 QUIC, 스트림별 전달과 기본 TLS 통합

버전이 바뀌어도 GET, 상태 코드, 헤더 같은 HTTP 의미는 이어진다.

### 5.5 HTTP 메시지

HTTP/1.1 메시지는 사람이 읽을 수 있는 시작줄과 헤더, 빈 줄, 선택적 본문으로 구성된다.

```http
POST /notes HTTP/1.1
Host: example.test
Content-Type: application/json
Content-Length: 16

{"topic":"HTTP"}
```

요청 시작줄은 method, request-target, version이다. 응답 시작줄은 version, status code, reason phrase다.

| 메서드 | 대표 의미 | safe | 일반적 idempotent |
|---|---|---:|---:|
| GET | 표현 조회 | 예 | 예 |
| HEAD | 본문 없이 메타데이터 조회 | 예 | 예 |
| POST | 서버가 정의한 처리 | 아니오 | 보장 안 됨 |
| PUT | 대상 자원을 전체 교체 | 아니오 | 예 |
| PATCH | 일부 변경 | 아니오 | 보장 안 됨 |
| DELETE | 대상 삭제 | 아니오 | 예 |

safe는 상태 변경을 의도하지 않는다는 뜻이고, idempotent는 같은 요청을 여러 번 적용한 최종 의도 효과가 한 번과 같다는 뜻이다. 응답 로그가 매번 생기거나 DELETE 두 번째 응답 코드가 달라지는 것까지 모두 같다는 뜻은 아니다.

상태 코드는 범주를 먼저 본다.

- 2xx: 성공(200 OK, 201 Created, 204 No Content)
- 3xx: 추가 이동·캐시 처리(301, 302, 304)
- 4xx: 요청 측 문제(400, 401 인증 필요, 403 권한 거부, 404)
- 5xx: 서버 측 실패(500, 502, 503)

401의 이름이 Unauthorized여도 의미는 주로 “인증 자격이 필요하거나 유효하지 않음”이고, 인증되었지만 권한이 없는 경우는 403이 더 적합하다.

### 5.6 HTTP 헤더

헤더는 메시지 본문과 전달 방식을 설명한다.

- Host: 대상 호스트와 선택적 포트, HTTP/1.1 가상 호스팅의 핵심
- Date: 메시지 생성 시각
- User-Agent: 클라이언트 소프트웨어 정보
- Location: 리다이렉트 또는 생성 자원 위치
- Content-Type: 본문의 media type과 문자 집합
- Content-Length: 본문 바이트 길이
- Content-Encoding: gzip 등 표현에 적용한 인코딩
- Content-Language: 표현 언어
- Connection: hop-by-hop 연결 옵션, HTTP 버전에 따라 취급 차이

Referer는 표준 철자가 역사적으로 잘못 굳어진 이름이다. User-Agent, Server는 디버깅에 유용하지만 불필요하게 상세한 버전 노출은 공격 표면 정보를 줄 수 있다. Content-Type을 파일 확장자만 보고 믿지 말고 서버가 정확히 지정하고 클라이언트도 안전하게 처리해야 한다.

실습: [`http_message.py`](../practice/part3-network/05-application-layer/http_message.py)

### 5.7 요청과 응답 직접 관찰하기

외부 사이트 대신 localhost 서버를 띄우면 허가와 개인정보 걱정을 줄이고 결과를 고정할 수 있다. 관찰 순서는 다음과 같다.

1. 요청 method와 target 확인
2. Host, Accept, Content-Type, Content-Length 확인
3. 응답 status 확인
4. Cache-Control, ETag, Set-Cookie 같은 동작 헤더 확인
5. body의 실제 바이트 길이와 인코딩 확인

curl을 사용한다면 -I는 헤더 중심, -i는 응답 헤더와 본문, -v는 요청·연결 과정을 보여 준다. 비밀 토큰이 있는 명령이나 verbose 결과를 그대로 공유하지 않는다.

### 5.8 캐시

캐시는 자원 사본을 브라우저, 중간 proxy, CDN 등에 저장해 지연과 원 서버 부하를 줄인다.

- Cache-Control: max-age=N: N초 동안 fresh
- no-cache: 저장할 수 있지만 사용 전에 원 서버에 재검증
- no-store: 저장하지 말 것
- private: 공유 캐시가 아닌 사용자 전용 캐시에만 저장
- public: 공유 캐시에 저장 가능함을 명시

시간 기반 검증은 Last-Modified와 If-Modified-Since, 식별자 기반 검증은 ETag와 If-None-Match를 쓴다. 자원이 바뀌지 않았다면 서버는 304 Not Modified로 본문 전송을 생략할 수 있다.

콘텐츠 협상을 쓰면 같은 URL의 언어·인코딩별 응답이 생긴다. Vary 헤더로 어떤 요청 헤더에 따라 표현이 달라지는지 캐시에 알려야 한다. 인증 응답과 개인정보에 잘못된 공유 캐시 정책을 적용하면 정보 노출이 생길 수 있다.

실습: [`cache_etag.py`](../practice/part3-network/05-application-layer/cache_etag.py)

### 5.9 쿠키와 세션

서버는 Set-Cookie 응답 헤더로 이름=값을 보내고, 브라우저는 조건이 맞는 다음 요청에 Cookie 헤더로 돌려보낼 수 있다.

- Domain: 쿠키를 보낼 호스트 범위. 넓게 잡지 않는다.
- Path: 요청 경로 범위. 보안 경계를 완전히 대신하지는 않는다.
- Max-Age / Expires: 수명
- Secure: HTTPS에서만 전송
- HttpOnly: JavaScript document.cookie 접근 제한
- SameSite: cross-site 요청에 포함되는 범위 제한

서버 세션은 상태를 서버에 두고, 브라우저 쿠키에는 추측하기 어려운 세션 ID만 두는 패턴이다. 세션 ID가 탈취되면 공격자가 사용자로 가장할 수 있으므로 원문 개인정보나 비밀번호를 쿠키에 넣지 않고, TLS, 짧은 수명, 회전, 서버 측 만료, CSRF/XSS 방어를 함께 적용한다.

HTTP가 stateless라는 말과 쿠키 사용은 모순이 아니다. HTTP 프로토콜 자체가 이전 상태를 자동 보관하지 않으므로 애플리케이션이 쿠키라는 명시적 상태 전달 수단을 사용하는 것이다.

실습: [`cookie_session.py`](../practice/part3-network/05-application-layer/cookie_session.py)

### 5.10 콘텐츠 협상

클라이언트는 원하는 표현을 Accept 계열 헤더로 알릴 수 있다.

- Accept: media type
- Accept-Language: 언어
- Accept-Encoding: 압축 인코딩

여러 후보는 q=0..1 품질값으로 우선순위를 표시한다. 생략하면 보통 1이며 q=0은 받아들이지 않음을 뜻한다.

```text
Accept: application/json, text/html;q=0.8, */*;q=0.1
Accept-Language: ko-KR, ko;q=0.9, en;q=0.5
```

서버가 제공 가능한 후보와 교집합을 선택하고, 없으면 406을 고려한다. 협상 축이 너무 많으면 캐시 키와 테스트 조합이 폭증하므로 실제 필요에 맞게 제한한다.

실습: [`content_negotiation.py`](../practice/part3-network/05-application-layer/content_negotiation.py)

### 5.11 가용성과 로드 밸런싱

가용성은 필요할 때 서비스를 사용할 수 있는 성질이다. uptime만 보지 말고 올바른 응답, 지연, 의존성 상태도 함께 본다.

- scale up: 한 장비의 사양을 키움
- scale out: 인스턴스 수를 늘림
- fault tolerance: 일부가 고장 나도 기능 유지
- failover: 고장 난 자원을 다른 자원으로 대체
- SPOF: 하나가 실패하면 전체가 멈추는 단일 장애점

로드 밸런서는 여러 백엔드에 부하를 나눈다.

- L4: IP, port, transport 연결 정보 중심
- L7: HTTP URI, header, cookie 같은 응용 정보까지 사용
- round robin: 순서대로 분배
- least connections: 현재 연결이 적은 곳 선택
- weighted: 성능 차이에 따라 비율 부여
- random/hash: 무작위 또는 키 기반 선택

균등 분배가 항상 공정한 것은 아니다. 요청 비용과 서버 성능이 다를 수 있다. health check 없이 장애 서버로 계속 보내면 분산이 오히려 실패를 늘린다. 로드 밸런서 자체도 SPOF가 되지 않게 이중화하고, connection draining, timeout, retry 예산, 관측을 설계한다. retry를 무제한으로 하면 장애 중 부하를 증폭할 수 있다.

실습: [`load_balancer.py`](../practice/part3-network/05-application-layer/load_balancer.py)

### 5.12 안전한 nginx reverse proxy 출발점

[`nginx-safe.conf`](../practice/part3-network/05-application-layer/nginx-safe.conf)는 두 localhost 백엔드로 분산하는 학습용 설정이다. 여기서 확인할 항목은 다음과 같다.

- listen을 127.0.0.1로 제한했는가
- upstream 주소를 명시하고 실패 시간과 연결 수를 제한했는가
- request body 크기와 connect/read/send timeout이 무한하지 않은가
- Host와 forwarding 헤더를 의도대로 다시 설정했는가
- 버전 노출과 불필요한 upstream 헤더를 줄였는가
- 간단한 rate limit과 health endpoint가 있는가

운영 공개는 설정 한 파일로 끝나지 않는다. HTTPS와 인증서 자동 갱신, 인증·인가, 방화벽, 비밀 분리, 중앙 로그와 민감정보 마스킹, 실제 client IP를 신뢰할 proxy 범위, 능동 health check 방식, 배포 중 연결 종료, 백업과 롤백을 검토한다. 보안 헤더도 애플리케이션의 콘텐츠 정책에 맞춰야 하며 무작정 복사하면 기능을 깨뜨릴 수 있다.

---

## 6. 한 요청을 끝까지 추적하기

브라우저가 `https://learn.example/lesson?id=3`을 요청한다고 생각해 보자.

1. URI를 분해해 scheme은 HTTPS, host는 learn.example, path와 query를 구분한다.
2. DNS resolver가 host의 A/AAAA 등을 찾고 TTL 동안 캐시한다.
3. 라우팅 테이블이 선택한 다음 홉으로 보낸다.
4. 같은 링크의 다음 홉 MAC이 필요하면 IPv4에서는 ARP를 사용한다.
5. 링크에서는 Ethernet frame, 인터넷에서는 IP packet으로 운반된다.
6. HTTP/1.1·2라면 TCP 연결을 사용하고 서버 port 443로 향한다. HTTP/3라면 QUIC을 사용한다.
7. TLS가 서버 인증과 암호화된 채널을 제공한다.
8. HTTP 요청의 Host, method, target, Accept, Cookie 등이 전달된다.
9. reverse proxy가 health와 분산 정책에 따라 애플리케이션을 선택한다.
10. 애플리케이션이 상태와 권한을 확인하고 응답 표현을 만든다.
11. ETag, Cache-Control, Set-Cookie, Content-Type 같은 헤더와 본문이 돌아온다.
12. 브라우저는 캐시와 쿠키 정책을 적용하고 콘텐츠를 표시한다.

장애를 찾을 때도 이 흐름을 따라간다. 단, 계층을 무조건 아래부터 전부 조사하기보다 관찰 증상으로 범위를 줄인다.

| 증상 | 먼저 확인할 후보 |
|---|---|
| 이름만 해석되지 않음 | DNS 설정, 레코드, TTL |
| 같은 LAN도 통신 불가 | 링크, VLAN, ARP, IP/prefix |
| 일부 네트워크만 불가 | routing, firewall, MTU |
| 연결은 되나 자주 끊김 | TCP 상태, timeout, loss, 서버 자원 |
| 404/401/500 | HTTP target, 인증, 애플리케이션 로그 |
| 오래된 내용이 보임 | Cache-Control, validator, CDN/cache key |
| 특정 서버만 오류 | load balancer health, 배포 버전, session affinity |

---

## 7. 종합 실습 코스

### 코스 A: 주소 세 개의 역할

1. [`learning_switch.py`](../practice/part3-network/02-link-layer/learning_switch.py)로 MAC이 포트에 학습되는 것을 본다.
2. [`routing_table.py`](../practice/part3-network/03-internet-layer/routing_table.py)로 목적지 IP가 다음 홉을 고르는 것을 본다.
3. [`ports_lab.py`](../practice/part3-network/04-transport-layer/ports_lab.py)로 한 IP 안의 TCP/UDP 종단점을 본다.
4. “MAC은 현재 링크, IP는 네트워크 간 경로, port는 프로세스”를 자기 말로 설명한다.

### 코스 B: 신뢰성은 어디서 생기는가

1. [`safe_packet_parser.py`](../practice/part3-network/01-foundations/safe_packet_parser.py)에서 IP와 UDP 헤더를 읽는다.
2. [`udp_roundtrip.py`](../practice/part3-network/04-transport-layer/udp_roundtrip.py)의 응답 한 번을 일부러 생략해 timeout을 만든다.
3. [`retransmission_lab.py`](../practice/part3-network/04-transport-layer/retransmission_lab.py)에서 누락 복구 범위를 비교한다.
4. [`flow_congestion.py`](../practice/part3-network/04-transport-layer/flow_congestion.py)에서 수신자 보호와 네트워크 보호를 구분한다.

### 코스 C: 작은 웹 요청

1. [`uri_lab.py`](../practice/part3-network/05-application-layer/uri_lab.py)로 요청 대상을 만든다.
2. [`web_server_layers.py`](../practice/part3-network/05-application-layer/web_server_layers.py)로 정적·동적 응답을 비교한다.
3. [`http_message.py`](../practice/part3-network/05-application-layer/http_message.py)로 시작줄과 헤더를 읽는다.
4. [`cache_etag.py`](../practice/part3-network/05-application-layer/cache_etag.py)와 [`cookie_session.py`](../practice/part3-network/05-application-layer/cookie_session.py)에서 상태 보조 기술을 비교한다.
5. [`content_negotiation.py`](../practice/part3-network/05-application-layer/content_negotiation.py)와 [`load_balancer.py`](../practice/part3-network/05-application-layer/load_balancer.py)로 한 URL에 여러 표현·서버가 연결되는 방식을 본다.

---

## 8. 자가 평가

다음 질문에 코드나 그림을 보지 않고 답해 본다.

1. 원격 서버로 보낼 때 Ethernet destination MAC은 누구의 주소인가?
2. /24보다 /27 경로가 우선하는 규칙의 이름과 이유는?
3. ICMP Destination Unreachable과 TCP 재전송이 해결하는 문제는 어떻게 다른가?
4. TCP에서 ACK가 왔을 때 애플리케이션 처리까지 성공했다고 말할 수 있는가?
5. rwnd와 cwnd 중 하나가 4, 다른 하나가 20이면 비행 중 데이터 한도는 대략 얼마인가?
6. HTTP가 stateless인데 로그인 상태를 유지할 수 있는 이유는?
7. no-cache와 no-store는 각각 저장과 재사용을 어떻게 다루는가?
8. 304 응답이 대역폭을 아끼는 이유는?
9. Accept-Language가 다른 응답을 캐시할 때 Vary가 필요한 이유는?
10. 백엔드가 세 대인데도 전체 서비스에 SPOF가 남을 수 있는 위치 두 곳은?

권장 답의 핵심:

1. 같은 링크에서의 다음 홉, 원격이면 보통 기본 게이트웨이의 MAC이다.
2. longest prefix match이며 더 구체적인 네트워크 경로를 택한다.
3. ICMP는 IP 전달 피드백, TCP는 종단 간 바이트 전달의 신뢰성을 다룬다.
4. 아니다. 상대 TCP 수신과 애플리케이션 업무 완료는 다른 단계다.
5. 작은 값인 4 정도다.
6. 쿠키·세션 같은 명시적 상태 전달·저장 장치를 덧붙인다.
7. no-cache는 저장 가능하나 재검증, no-store는 저장 금지다.
8. 자원이 같으면 본문을 다시 전송하지 않는다.
9. 언어별 표현이 같은 캐시 항목으로 섞이는 것을 막기 위해서다.
10. 로드 밸런서, 데이터베이스, DNS, 네트워크 경계 등 공용 의존성이 될 수 있다.

## 마무리

네트워크의 각 계층은 다른 종류의 불확실성을 줄인다. Ethernet은 현재 링크의 전달, IP는 네트워크 사이의 경로, TCP는 종단 간 바이트 전달, HTTP는 애플리케이션 의미를 다룬다. 어느 한 계층도 모든 문제를 혼자 해결하지 않는다.

실습을 마친 뒤에는 출력값을 외우기보다 “이 값이 바뀌면 어느 계층의 어떤 현상이 달라지는가?”를 물어 보자. 그 질문을 할 수 있으면 패킷 한 줄과 HTTP 헤더 한 줄이 서로 떨어진 암기 항목이 아니라 하나의 요청을 구성하는 증거로 보이기 시작한다.

---

[← 운영체제](02-operating-systems.md) · [전자책 목차](README.md) · [시스템 프로그래밍 →](04-system-programming.md)
