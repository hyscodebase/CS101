# 01. 네트워크 기초

[네트워크 실습 목록](../README.md) · [전자책](../../../book/03-network.md)

## 개념

네트워크는 노드가 링크를 통해 메시지를 교환하는 구조입니다. 프로토콜은 메시지의 형식과 순서, 의미를 합의한 규칙이며, 계층 모델은 복잡한 통신을 작은 책임으로 나눕니다. 상위 계층 데이터에 하위 계층 헤더를 붙이는 과정이 캡슐화이고 반대가 역캡슐화입니다. 성능은 명목 대역폭 하나가 아니라 처리율, 지연, 손실을 함께 봐야 합니다.

패킷 분석은 강력하지만 실제 트래픽에는 인증 토큰과 개인정보가 포함될 수 있습니다. 이 섹션은 직접 만든 합성 바이트만 사용합니다.

## 목표

- 프로토콜의 형식·순서·의미를 구분한다.
- 계층을 내려가며 헤더가 붙고 올라가며 제거되는 과정을 추적한다.
- bandwidth, throughput, goodput, latency, loss를 구분한다.
- 네트워크 바이트 순서와 헤더 필드를 안전하게 파싱한다.

## 실행

```bash
python3 practice/part3-network/01-foundations/encapsulation_lab.py
python3 practice/part3-network/01-foundations/performance_lab.py
python3 practice/part3-network/01-foundations/safe_packet_parser.py
```

## 관찰

- 캡슐화 뒤 전체 크기는 각 헤더 길이만큼 커집니다.
- 링크 용량이 커도 지연이나 손실이 자동으로 0이 되지는 않습니다.
- 다바이트 정수는 네트워크 바이트 순서(big-endian)로 해석해야 합니다.

## 변형

- payload의 한글을 이모지로 바꾸고 UTF-8 바이트 길이를 비교하세요.
- [`performance_lab.py`](performance_lab.py)의 RTT, 손실률, 헤더 크기를 바꿔 goodput 변화를 표로 적으세요.
- 합성 패킷의 목적지 포트 또는 TTL을 바꾸고 파서 출력을 확인하세요.

## 자가점검

1. 페이로드와 헤더의 차이는 무엇인가요?
2. 100 Mbps 링크에서 애플리케이션 처리율이 반드시 100 Mbps가 아닌 이유는?
3. 허가 없이 공용망 패킷을 캡처하면 안 되는 이유를 두 가지 말해 보세요.

---

[링크 계층 →](../02-link-layer/README.md)
