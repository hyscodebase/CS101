# 1. 관계형 모델과 CRUD

[데이터베이스 실습 목록](../README.md) · [전자책](../../../book/05-databases.md)

## 학습 목표

- 행, 열, 테이블, 스키마, DBMS의 관계를 설명한다.
- 기본 키·고유 키·외래 키·NOT NULL·CHECK가 막는 오류를 재현한다.
- INSERT, SELECT, UPDATE, DELETE에서 대상 행을 예측한다.
- 여러 변경을 하나의 트랜잭션으로 묶고 실패 시 롤백한다.

## 관계를 먼저 설계하기

한 셀에 `운영체제, 네트워크, DB`처럼 여러 값을 넣으면 과목 하나의 정보를 찾고 연결하기 어렵습니다. 학생, 과목, 수강을 별도 테이블로 만들고 수강 테이블이 두 기본 키를 외래 키로 참조하면 다대다 관계를 표현할 수 있습니다. 제약조건은 문서에만 적힌 약속이 아니라 DBMS가 위반을 거절하게 하는 실행 규칙입니다.

## 실행과 관찰

```bash
python3 practice/part5-databases/01-relational/run_sql_labs.py
python3 practice/part5-databases/01-relational/constraint_lab.py
```

`constraint_lab.py`는 고의로 중복 기본 키와 없는 부모를 참조하는 외래 키를 넣어 봅니다. 오류를 무시하는 것이 아니라 예상한 오류인지 확인하는 것이 실습의 성공입니다. 이어서 계좌 이체의 중간 단계가 실패할 때 두 계좌 모두 원래 값으로 돌아오는지 관찰합니다.

## SELECT의 논리적 처리 순서

초보자가 쓰는 순서는 `SELECT -> FROM -> WHERE -> GROUP BY -> HAVING -> ORDER BY -> LIMIT`이지만, 결과를 이해할 때는 대략 `FROM/JOIN -> WHERE -> GROUP BY -> HAVING -> SELECT -> DISTINCT -> ORDER BY -> LIMIT`로 생각하면 별칭과 집계 오류를 설명하기 쉽습니다.

## 변형 과제

- 수강 테이블의 복합 기본 키를 인공 정수 키로 바꾸고 어떤 중복 규칙을 따로 추가해야 하는지 찾으세요.
- `UPDATE`와 `DELETE`에서 WHERE를 지운 결과를 실행하지 말고 먼저 행 수로 예측하세요. 트랜잭션 안에서 시험한 뒤 ROLLBACK하세요.
- 외래 키의 `ON DELETE CASCADE`를 `RESTRICT`와 `SET NULL`로 바꾸고 스키마에 필요한 변화까지 기록하세요.

## 자가점검

- 기본 키와 UNIQUE의 공통점과 차이는 무엇인가요?
- WHERE와 HAVING은 각각 어느 단계의 행/그룹을 거르나요?
- 원자성과 일관성은 같은 말이 아닌 이유는 무엇인가요?

---

[쿼리 설계 →](../02-query-design/README.md)
