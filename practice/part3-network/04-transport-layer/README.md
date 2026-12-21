# 04. 전송 계층

[네트워크 실습 목록](../README.md) · [전자책](../../../book/03-network.md)

## 개념

IP 주소가 호스트 인터페이스를 가리킨다면 포트는 그 호스트의 애플리케이션 종단점을 구분합니다. TCP는 연결, 순서 번호, 확인 응답, 재전송, 흐름 제어와 혼잡 제어를 제공하는 바이트 스트림입니다. UDP는 연결 수립과 신뢰성 제어를 기본 제공하지 않는 데이터그램 서비스입니다. UDP가 무조건 빠르거나 TCP가 모든 상황에서 느리다는 식의 선택은 피하고 애플리케이션 요구를 먼저 봐야 합니다.

## 목표

- 고정 포트 대신 포트 0으로 안전한 실습 서버를 띄운다.
- TCP 스트림과 UDP 데이터그램의 경계를 비교한다.
- TCP 헤더의 포트, seq, ack, flags, window를 해석한다.
- 연결 수립·데이터 전송·종료 상태를 추적한다.
- Stop-and-Wait, Go-Back-N, Selective Repeat의 차이를 비교한다.
- 수신 윈도우와 혼잡 윈도우의 제한을 구분한다.

## 실행

```bash
python3 practice/part3-network/04-transport-layer/ports_lab.py
python3 practice/part3-network/04-transport-layer/tcp_roundtrip.py
python3 practice/part3-network/04-transport-layer/udp_roundtrip.py
python3 practice/part3-network/04-transport-layer/tcp_header.py
python3 practice/part3-network/04-transport-layer/tcp_state_machine.py
python3 practice/part3-network/04-transport-layer/retransmission_lab.py
python3 practice/part3-network/04-transport-layer/flow_congestion.py
```

## 관찰

- 서버가 bind(127.0.0.1, 0)을 호출하면 운영체제가 현재 비어 있는 포트를 고릅니다.
- TCP의 recv 한 번이 send 한 번과 대응한다는 보장은 없습니다. 애플리케이션이 길이 또는 구분자를 설계해야 합니다.
- 실제 전송 가능량은 수신 윈도우와 혼잡 윈도우 중 작은 값에 제한됩니다.

## 변형

- TCP 예제 메시지를 100 KB로 늘리고 여러 recv가 필요하도록 수정하세요.
- UDP 응답을 의도적으로 한 번 건너뛰고 애플리케이션 타임아웃을 관찰하세요.
- 재전송 예제의 손실 순번을 바꾸고 세 방식의 전송 횟수를 비교하세요.
- 혼잡 신호가 발생하는 RTT를 앞당겨 혼잡 윈도우 그래프를 손으로 그리세요.

## 자가점검

1. 포트 번호와 프로토콜(TCP/UDP)을 함께 알아야 하는 이유는?
2. TIME_WAIT가 마지막 ACK 유실과 이전 패킷 혼선을 줄이는 방법은?
3. 흐름 제어의 상대는 누구이고 혼잡 제어의 대상은 무엇인가요?

---

[← 인터넷 계층](../03-internet-layer/README.md) · [응용 계층 →](../05-application-layer/README.md)
