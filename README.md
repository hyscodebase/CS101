# CS101: 실행하며 배우는 컴퓨터 과학 기초

## GDGoC SMU 면접 대비 · 멤버라면 알아야 할 CS 기본기

이 저장소는 **GDGoC SMU 면접 대비 자료**입니다. AI·Dev·Design 어느 트랙이든, 함께 제품을 만들 때 공통으로 쓰는 CS 개념부터 익혀 보세요. 다섯 파트를 모두 외우는 게 아니라, **직접 실행한 예를 들어 어떤 일이 왜 일어나는지 설명하는 것**이 목표입니다.

### 전 트랙 공통: 이 네 가지는 설명할 수 있어야 합니다

| 기본기 | 스스로 답해 볼 질문 |
| --- | --- |
| [컴퓨터 구조](book/01-computer-architecture.md) | 코드가 실행될 때 CPU, 메모리, 저장장치는 각각 어떤 역할을 하나요? |
| [운영체제](book/02-operating-systems.md) | 프로세스와 스레드는 무엇이 다르고, 스레드가 자원을 공유할 때 무엇을 조심해야 하나요? |
| [네트워크](book/03-network.md) | 브라우저가 URL을 열 때 DNS, IP, HTTP는 각각 무슨 일을 하나요? |
| [데이터베이스](book/05-databases.md) | 기본 키와 외래 키는 왜 필요하고, 두 테이블을 JOIN하면 무엇을 조회할 수 있나요? |

**트랙별로 더 연습한다면:** AI는 메모리·GPU와 데이터 조회, Dev는 HTTP·SQL과 [C 시스템 프로그래밍](book/04-system-programming.md), Design은 접속 실패나 응답 지연이 화면에서 어떻게 드러나는지 하나씩 살펴보세요. 심화는 관심 분야에 맞춰 골라 보면 됩니다.

**연습 순서:** 출력 예측 → 예제 실행 → 값을 하나 바꿔 재실행 → 결과를 60초로 설명. 설명할 때는 **정의 → 동작 원리 → 내가 실행한 예시** 순서로 말해 보세요.

[면접 워크북](book/06-interview-workbook.md) · [무작위 질문 퀴즈](practice/appendix-interview/README.md) · [전체 학습 안내](book/00-learning-guide.md)

이 목록은 준비용 학습 가이드이며, 실제 면접 문항이나 선발 기준을 뜻하지 않습니다.

이 저장소는 컴퓨터 구조부터 데이터베이스까지, 책에서 본 개념을 작은 프로그램으로 직접 확인하는 초급 학습 코스입니다. 원본 강의 PDF 129개(2,123쪽)의 주제를 전수 인덱싱한 뒤, 외부 서비스 없이 실행 가능한 독창적 설명과 실습으로 다시 구성했습니다.

## 가장 빠른 시작

필수 도구는 Python 3입니다. C 파트에는 `cc` 또는 `gcc`, 데이터베이스 파트에는 Python에 포함된 `sqlite3` 모듈을 사용합니다.

```bash
python3 --version
python3 scripts/evaluate_project.py
```

그다음 전자책의 [학습 안내](book/00-learning-guide.md)를 읽고 Part 1부터 시작하세요. 관심 있는 주제로 바로 이동해도 됩니다.

## 코스 지도

| 파트 | 핵심 질문 | 실습 폴더 | 전자책 |
|---|---|---|---|
| 1. 컴퓨터 구조 | 코드는 어떻게 CPU와 메모리에서 실행될까? | `practice/part1-computer-architecture/` | `book/01-computer-architecture.md` |
| 2. 운영체제 | 여러 프로그램은 어떻게 안전하게 자원을 나눌까? | `practice/part2-operating-systems/` | `book/02-operating-systems.md` |
| 3. 네트워크 | 떨어진 컴퓨터는 어떻게 신뢰할 수 있게 대화할까? | `practice/part3-network/` | `book/03-network.md` |
| 4. 시스템 프로그래밍 | 운영체제 기능을 코드에서 어떻게 호출할까? | `practice/part4-system-programming/` | `book/04-system-programming.md` |
| 5. 데이터베이스 | 데이터를 어떻게 정확하고 빠르게 저장·조회할까? | `practice/part5-databases/` | `book/05-databases.md` |
| 부록. 기술면접 | 배운 내용을 짧고 정확하게 설명할 수 있을까? | `practice/appendix-interview/` | `book/06-interview-workbook.md` |

## 현재 학습 자료 규모

- 원본 주제 매핑: PDF 129개, 2,123쪽 전수 인덱싱
- 핵심 Python 실행 예제: 83개(컴퓨터 구조 20, 운영체제 27, 네트워크 28, 데이터베이스 8)
- C 예제: 21개(컴퓨터 구조 1, 운영체제 2, 시스템 프로그래밍 18)
- SQL 실습: 5개
- 기술면접: 50문항 + 무작위 퀴즈 + 자가 채점표
- 전자책: 학습 안내와 5개 본편, 면접 워크북

전체 계약 검증 결과는 `python3 scripts/evaluate_project.py --full` 기준 22 PASS, 0 WARN, 0 FAIL입니다.

## 한 실습을 공부하는 방법

1. 실행 전에 출력이나 상태 변화를 먼저 적습니다.
2. README의 명령으로 예제를 실행합니다.
3. 예상과 달랐던 한 가지를 설명합니다.
4. 변형 과제의 숫자나 정책을 바꾸어 다시 실행합니다.
5. 코드를 보지 않고 핵심 개념을 60초 동안 말합니다.

정답을 외우기보다 예측과 관찰 사이의 차이를 설명하는 것이 목표입니다.

## 원본 자료와 GitHub 게시 범위

루트의 PDF 폴더들은 로컬 참고 자료입니다. 원본 저작권을 보호하고 저장소를 가볍게 유지하기 위해 `*.pdf`와 추출 임시 파일은 Git에서 제외합니다. GitHub에는 이 저장소에서 새로 작성한 코드, 설명, 평가기만 게시합니다.

## 프로젝트 운영

- 지속 목표: `GOAL.md`
- 작업 규칙: `AGENTS.md`
- 우선순위와 기준선: `PROJECT_AUDIT.md`
- 전체 검증: `python3 scripts/evaluate_project.py --full`
