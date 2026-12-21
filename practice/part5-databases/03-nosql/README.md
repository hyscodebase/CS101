# 3. NoSQL을 관계형 DB와 비교하기

[데이터베이스 실습 목록](../README.md) · [전자책](../../../book/05-databases.md)

NoSQL은 하나의 제품이나 하나의 자료 모델이 아닙니다. 문서, 키-값, 열 패밀리, 그래프 등 관계형 테이블과 다른 모델을 포함하는 넓은 범주입니다. `스키마가 없다`기보다 스키마 검증의 위치와 엄격성이 달라질 수 있다고 이해하는 편이 정확합니다.

## 문서 모델

MongoDB는 JSON과 비슷한 BSON 문서를 collection에 저장합니다. 함께 읽고 갱신되는 데이터를 한 문서에 포함하면 JOIN을 줄일 수 있지만, 중복 데이터 동기화와 문서 크기, 관계 표현을 고려해야 합니다.

```bash
python3 practice/part5-databases/03-nosql/document_store.py
```

예제는 `insertOne/insertMany`, `find`, 정렬·제한, `updateOne/updateMany`, `deleteOne/deleteMany`의 핵심 동작을 메모리에서 모형화합니다. 실제 MongoDB의 쿼리 언어와 동시성·영속성을 구현한 DBMS는 아니므로 개념 비교용입니다.

## Redis 모델

Redis는 메모리 중심 key-value 서버지만 값으로 문자열, 리스트, 해시, 집합 같은 자료 구조를 제공합니다. 캐시, 세션, 속도가 중요한 카운터나 큐에 자주 사용합니다. Pub/Sub은 실시간 전달에는 좋지만 기본적으로 과거 메시지를 보관하는 작업 큐와는 다릅니다.

```bash
python3 practice/part5-databases/03-nosql/redis_model.py
python3 practice/part5-databases/03-nosql/cache_aside.py
python3 practice/part5-databases/03-nosql/pubsub_demo.py
```

cache-aside는 `캐시 확인 -> miss면 DB 조회 -> 캐시 저장` 순서입니다. 갱신 시 캐시 무효화와 TTL, 동시 miss가 DB로 몰리는 현상을 별도로 설계해야 합니다.

## 실제 서비스로 확장할 때

Docker나 로컬 서버 설치는 선택입니다. 비밀번호 없이 모든 인터페이스에 DB 포트를 공개하지 마세요. 학습용 컨테이너도 `127.0.0.1`에만 포트를 게시하고, 데이터가 필요 없으면 종료·삭제합니다. 제품 버전과 보안 설정은 시간이 지나며 바뀌므로 설치 시점의 공식 문서를 확인하세요.

## 변형 과제

- 문서 모델에서 저자 정보를 포함(embedding)할 때와 ID로 참조할 때의 갱신 비용을 비교하세요.
- cache-aside에 1초 TTL과 hit/miss 통계를 추가하세요.
- Pub/Sub 구독자가 늦게 시작하면 이전 메시지를 받지 못한다는 사실을 재현하고, 보관형 큐 모형을 추가하세요.

---

[← 쿼리 설계](../02-query-design/README.md) · [기술면접 실습 →](../../appendix-interview/README.md)
