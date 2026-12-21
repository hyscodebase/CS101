# 05. 응용 계층과 웹

[네트워크 실습 목록](../README.md) · [전자책](../../../book/03-network.md)

## 개념

DNS는 사람이 읽는 도메인 이름을 레코드로 해석하고, URI는 자원을 식별합니다. HTTP는 요청과 응답 메시지를 교환하는 미디어 독립적 응용 프로토콜입니다. 기본적으로 서버가 이전 요청 상태를 자동 기억하지 않으므로 쿠키·세션 같은 별도 수단을 씁니다. 캐시는 전송과 지연을 줄이고, 콘텐츠 협상은 표현을 선택하며, 로드 밸런서는 여러 백엔드로 요청을 분배합니다.

## 목표

- DNS 계층, 레코드, TTL 캐시를 설명한다.
- URI의 scheme, authority, path, query, fragment를 분해한다.
- 정적 웹 서버와 동적 애플리케이션 로직의 책임을 구분한다.
- HTTP 시작줄·헤더·빈 줄·본문을 파싱한다.
- ETag 조건부 요청의 200과 304를 재현한다.
- Set-Cookie와 Cookie 왕복, 주요 보안 속성을 확인한다.
- Accept 계열 헤더의 q값으로 표현을 선택한다.
- 로드 밸런싱 알고리즘과 안전한 reverse proxy 기본값을 이해한다.

## 실행

```bash
python3 practice/part3-network/05-application-layer/dns_lab.py
python3 practice/part3-network/05-application-layer/uri_lab.py
python3 practice/part3-network/05-application-layer/web_server_layers.py
python3 practice/part3-network/05-application-layer/http_message.py
python3 practice/part3-network/05-application-layer/cache_etag.py
python3 practice/part3-network/05-application-layer/cookie_session.py
python3 practice/part3-network/05-application-layer/content_negotiation.py
python3 practice/part3-network/05-application-layer/load_balancer.py
```

모든 HTTP 서버 예제는 127.0.0.1의 임시 포트에서 실행되고 스스로 종료합니다.

## 안전한 nginx 예시

[`nginx-safe.conf`](nginx-safe.conf)는 로컬 reverse proxy 학습용입니다. 설정 검사는 nginx가 설치된 환경에서 다음처럼 할 수 있습니다.

```bash
nginx -t -c "$PWD/practice/part3-network/05-application-layer/nginx-safe.conf"
```

설정의 핵심은 외부 전체가 아닌 127.0.0.1에 listen, 명시적인 upstream, 작은 요청 본문 제한, 연결·읽기 시간 제한, 전달 헤더 재설정, 숨긴 버전 정보입니다. 실제 공개 서비스에서는 신뢰할 proxy 체인에 맞춰 X-Forwarded-For 처리 규칙을 정하고 HTTPS 인증서, 인증, rate limit, 방화벽, 관측을 추가해야 합니다.

## 관찰

- URI fragment는 보통 서버 요청에 포함되지 않고 클라이언트가 문서 내부 위치를 찾는 데 씁니다.
- ETag가 같을 때 304 응답에는 자원 본문을 다시 보낼 필요가 없습니다.
- HttpOnly는 JavaScript 접근을 줄이지만 쿠키 탈취 위험 전체를 해결하지 않습니다. Secure, SameSite, 짧은 수명, 서버 측 검증이 함께 필요합니다.
- 로드 밸런서는 단일 장애점이 될 수 있으므로 운영 환경에서는 자체 이중화와 상태 점검이 필요합니다.

## 변형

- DNS CNAME 체인을 한 단계 추가하고 순환 별칭 방지 로직을 넣으세요.
- URI 쿼리에 같은 키를 두 번 넣고 parse_qs 결과를 확인하세요.
- [`cache_etag.py`](cache_etag.py)의 본문을 바꿔 ETag가 달라진 경우를 재현하세요.
- Accept-Language에서 q=0인 언어가 선택되지 않게 테스트를 추가하세요.
- [`load_balancer.py`](load_balancer.py)에 건강하지 않은 백엔드를 제외하는 조건을 추가하세요.

## 자가점검

1. DNS resolver와 authoritative name server의 역할은 어떻게 다른가요?
2. 웹 서버와 애플리케이션 서버를 분리하면 얻는 이점과 비용은?
3. no-cache와 no-store의 차이는?
4. 쿠키에 비밀번호 원문을 넣으면 안 되는 이유는?
5. L4와 L7 로드 밸런싱이 사용할 수 있는 정보는 어떻게 다른가요?

---

[← 전송 계층](../04-transport-layer/README.md) · [시스템 프로그래밍 실습 →](../../part4-system-programming/README.md)
