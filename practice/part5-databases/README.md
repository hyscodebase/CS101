# Part 5. 데이터베이스 실습

[코스 지도](../../README.md) · [데이터베이스 전자책](../../book/05-databases.md)

설치 없이 시작할 수 있도록 Python 표준 라이브러리의 SQLite를 기본 DBMS로 사용합니다. 관계형 모델과 SQL을 충분히 익힌 뒤, MongoDB의 문서 모델과 Redis의 자료 구조·캐시·Pub/Sub를 작은 Python 모형으로 비교합니다. 선택적으로 실제 MySQL, MongoDB, Redis로 옮길 수 있는 차이도 적었습니다.

## 빠른 시작

저장소 루트에서 실행하세요.

```bash
python3 practice/part5-databases/01-relational/run_sql_labs.py
python3 practice/part5-databases/01-relational/constraint_lab.py
python3 practice/part5-databases/02-query-design/query_plan.py
python3 practice/part5-databases/02-query-design/partitioning.py
python3 practice/part5-databases/03-nosql/document_store.py
python3 practice/part5-databases/03-nosql/redis_model.py
python3 practice/part5-databases/03-nosql/cache_aside.py
python3 practice/part5-databases/03-nosql/pubsub_demo.py
```

SQLite CLI가 있다면 같은 SQL 파일을 메모리 안에서 순서대로 실행할 수 있습니다. 명령을 마치면 데이터베이스가 사라집니다.

```bash
sqlite3 -bail :memory: \
  ".read practice/part5-databases/01-relational/01-schema.sql" \
  ".read practice/part5-databases/01-relational/02-crud.sql" \
  ".read practice/part5-databases/01-relational/03-querying.sql" \
  ".read practice/part5-databases/02-query-design/04-indexes-views.sql" \
  ".read practice/part5-databases/02-query-design/05-joins.sql"
```

## 권장 순서

1. [관계형 모델과 CRUD](01-relational/README.md): 테이블, 타입, PK/FK/UNIQUE/NOT NULL, INSERT/SELECT/UPDATE/DELETE, 트랜잭션
2. [효율적인 쿼리](02-query-design/README.md): 상세 검색, 집계, 서브쿼리, 인덱스, 뷰, JOIN, 분할과 샤딩
3. [NoSQL 비교](03-nosql/README.md): 문서 저장소, 키-값/리스트/해시, 캐시, Pub/Sub

## 원본 17개 주제 커버리지

| ID | 원본 주제 | 연결된 학습 자료/실습 |
|---:|---|---|
| 113 | 데이터베이스 거시적으로 보기 | 전자책 5장, 관계형 README |
| 114 | MySQL 설치 및 설정 | SQLite 즉시 시작 + 실제 서비스 선택 가이드 |
| 115 | 기본 키와 외래 키 | [`01-schema.sql`](01-relational/01-schema.sql), [`constraint_lab.py`](01-relational/constraint_lab.py) |
| 116 | 데이터베이스와 테이블 생성 | [`01-schema.sql`](01-relational/01-schema.sql) |
| 117 | INSERT | [`02-crud.sql`](01-relational/02-crud.sql) |
| 118 | SELECT | [`03-querying.sql`](01-relational/03-querying.sql), [`run_sql_labs.py`](01-relational/run_sql_labs.py) |
| 119 | 세부 검색, 집계, GROUP BY/HAVING, 서브쿼리 | [`03-querying.sql`](01-relational/03-querying.sql) |
| 120 | UPDATE | [`02-crud.sql`](01-relational/02-crud.sql), 트랜잭션 실습 |
| 121 | DELETE | [`02-crud.sql`](01-relational/02-crud.sql), FK 삭제 정책 실험 |
| 122 | 인덱스 | [`04-indexes-views.sql`](02-query-design/04-indexes-views.sql), [`query_plan.py`](02-query-design/query_plan.py) |
| 123 | 뷰 | [`04-indexes-views.sql`](02-query-design/04-indexes-views.sql) |
| 124 | JOIN | [`05-joins.sql`](02-query-design/05-joins.sql) |
| 125 | 분할과 샤딩 | [`partitioning.py`](02-query-design/partitioning.py) |
| 126 | MongoDB | 문서 모델 설명, [`document_store.py`](03-nosql/document_store.py) |
| 127 | MongoDB 실습 | 문서 CRUD/검색/정렬/제한 실습 |
| 128 | Redis | 자료 구조·캐시·Pub/Sub 설명 |
| 129 | Redis 실습 | [`redis_model.py`](03-nosql/redis_model.py), [`cache_aside.py`](03-nosql/cache_aside.py), [`pubsub_demo.py`](03-nosql/pubsub_demo.py) |

## SQLite와 MySQL의 중요한 차이

- SQLite는 파일 하나와 프로세스 내 라이브러리로 동작하고, MySQL은 별도 서버 프로세스입니다.
- SQLite의 타입 규칙은 MySQL보다 유연합니다. 운영 서비스로 옮길 때 길이, 날짜, DECIMAL, 문자셋을 다시 검토하세요.
- MySQL의 `AUTO_INCREMENT`에 가까운 SQLite 표현은 `INTEGER PRIMARY KEY`입니다.
- `CREATE SCHEMA`, 사용자/권한 DCL, `RIGHT JOIN` 지원과 `ALTER TABLE` 범위가 다릅니다.
- 이 코스의 SQL은 핵심 관계형 개념에 집중하며, DBMS별 문법은 실제 선택한 제품의 공식 문서로 확인해야 합니다.

## 파트 종합 과제

학습 기록 DB를 설계하세요. `learners`, `topics`, `attempts`를 정규화하고 PK/FK와 CHECK를 추가합니다. 최근 기록 조회용 인덱스와 주간 요약 뷰를 만든 뒤, 자주 읽는 주제 설명에 cache-aside를 적용합니다. 마지막으로 사용자 ID의 안정적 해시로 4개 샤드 중 하나를 선택하는 함수를 추가하세요.
