# 부록. 기술면접을 학습 도구로 사용하기

[전자책 목차](README.md) · [기술면접 실습](../practice/appendix-interview/README.md)

## 답안을 외우지 않는 이유

외운 문장은 질문이 조금만 바뀌어도 무너집니다. 면접 연습의 진짜 목적은 개념 사이의 연결을 스스로 복구하는 것입니다. `프로세스란?`에 정의만 답하는 대신 PCB, 주소 공간, 상태 전이, 직접 실행한 [`fork_wait.c`](../practice/part4-system-programming/02-processes-threads/fork_wait.c)까지 연결하면 원리를 이해했다는 증거가 됩니다.

## 세 단계 반복

### 1단계: 30초 핵심

정의 한 문장과 가장 중요한 구분 한 문장을 말합니다. 처음에는 정확성을 우선합니다.

### 2단계: 60초 구조

정의 → 필요한 이유 → 동작 → 비교 → 실습 예 순서로 확장합니다. 모든 질문에 다섯 요소가 필요한 것은 아니지만, 중간에 길을 잃었을 때 돌아갈 지도입니다.

### 3단계: 꼬리 질문

다음 네 방향으로 스스로 질문합니다.

- 조건이 바뀌면? 예: 메모리가 부족하면, 패킷이 유실되면
- 다른 선택은? 예: TCP 대신 UDP, 스레드 대신 프로세스
- 비용은? 예: 인덱스의 쓰기 비용, 캐시의 일관성 비용
- 어떻게 확인했나? 예: 실행 계획, 패킷 로그, 동시성 카운터

## 코드와 질문 연결하기

| 질문 영역 | 연결할 대표 실습 |
|---|---|
| CPU·메모리·RAID | [Part 1 시뮬레이터](../practice/part1-computer-architecture/README.md) |
| 프로세스·스레드·페이징 | [Part 2 스케줄링/동기화/페이지 교체](../practice/part2-operating-systems/README.md) |
| fd·링크·mmap·signal·socket | [Part 4 C 실습](../practice/part4-system-programming/README.md) |
| TCP/UDP·DNS·HTTP·쿠키·캐시 | [Part 3 localhost 네트워크 실습](../practice/part3-network/README.md) |
| 키·트랜잭션·인덱스·JOIN·NoSQL | [Part 5 SQLite/문서/Redis 모형](../practice/part5-databases/README.md) |

## 일주일 루틴

월요일에는 무작위 5문제를 답하고 기준선을 기록합니다. 화요일부터 목요일까지는 점수가 낮은 범주의 실습을 다시 실행한 뒤 같은 질문을 다시 답합니다. 금요일에는 무작위 10문제를 녹음하고 10점 루브릭으로 평가합니다. 주말에는 답변을 더 길게 쓰지 말고 가장 약한 연결 하나를 그림이나 코드로 다시 만듭니다.

```bash
python3 practice/appendix-interview/quiz.py --count 5 --reveal
```

## 좋은 답변의 안전장치

- `항상`, `절대`, `무조건 빠르다` 같은 단정에는 조건을 붙입니다.
- OS, DBMS, HTTP 버전처럼 구현에 따라 달라지는 부분을 구분합니다.
- 모르는 세부 숫자를 지어내지 않고 확인 방법을 말합니다.
- 보안과 운영 질문에서는 기능뿐 아니라 실패 모드와 관찰 방법을 함께 말합니다.

50개 질문과 핵심 단서는 [실습 폴더](../practice/appendix-interview/README.md)에 있습니다.

---

[← 데이터베이스](05-databases.md) · [전자책 목차](README.md) · [면접 기록지 →](../practice/appendix-interview/score-sheet.md)
