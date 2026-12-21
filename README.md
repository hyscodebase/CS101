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

**트랙별 연습** · AI는 메모리·GPU와 데이터 조회, Dev는 HTTP·SQL과 [C 시스템 프로그래밍](book/04-system-programming.md), Design은 접속 실패나 응답 지연이 화면에서 어떻게 드러나는지 하나씩 살펴보세요. 심화는 관심 분야에 맞춰 골라 보면 됩니다.

**연습 순서** · 출력 예측 → 예제 실행 → 값을 하나 바꿔 재실행 → 결과를 60초로 설명. 설명할 때는 **정의 → 동작 원리 → 내가 실행한 예시** 순서로 말해 보세요.

[면접 워크북](book/06-interview-workbook.md) · [무작위 질문 퀴즈](practice/appendix-interview/README.md) · [전체 학습 안내](book/00-learning-guide.md)

이 목록은 준비용 학습 가이드이며, 실제 면접 문항이나 선발 기준을 뜻하지 않습니다.

컴퓨터 구조부터 데이터베이스까지 다섯 파트의 핵심 실습은 외부 서비스에 가입하지 않아도 실행할 수 있습니다.

## 가장 빠른 시작

Python 3.10 이상을 권장합니다. 터미널에서 `README.md`와 `practice/`가 보이는 저장소 루트를 열어 주세요. 각 실습의 명령은 이 위치에서 시작합니다.

첫 실습에서는 CPU가 메모리의 `20`과 `22`를 더합니다. 메모리를 한 번 읽거나 쓸 때 걸리는 시간을 1틱에서 4틱으로 늘리면 합계와 전체 시간은 각각 어떻게 달라질까요?

```bash
python3 --version
python3 practice/part1-computer-architecture/01-overview/component_bus.py
python3 practice/part1-computer-architecture/01-overview/component_bus.py --memory-latency 4
```

마지막 줄의 `result`는 두 번 모두 `[42]`지만 `total_ticks`는 `16`에서 `40`으로 늘어납니다. 명령어를 읽는 5번, 데이터를 읽는 2번, 결과를 쓰는 1번에 각각 3틱씩 더 걸려 총 24틱이 늘어납니다. [첫 실습 안내](practice/part1-computer-architecture/01-overview/README.md)에서 어떤 명령이 메모리를 읽고 쓰는지 확인해 보세요.

C 실습에는 `make`와 C 컴파일러가 필요합니다. 데이터베이스 실습은 Python의 `sqlite3` 모듈을 사용합니다.

## 코스 지도

[전자책 목차](book/README.md) · [12주 학습 안내](book/00-learning-guide.md)

| 파트 | 핵심 질문 | 전자책 | 실습 |
|---|---|---|---|
| 1. 컴퓨터 구조 | 코드는 어떻게 CPU와 메모리에서 실행될까? | [읽기](book/01-computer-architecture.md) | [실습 목록](practice/part1-computer-architecture/README.md) |
| 2. 운영체제 | 여러 프로그램은 어떻게 안전하게 자원을 나눌까? | [읽기](book/02-operating-systems.md) | [실습 목록](practice/part2-operating-systems/README.md) |
| 3. 네트워크 | 떨어진 컴퓨터는 어떻게 신뢰할 수 있게 대화할까? | [읽기](book/03-network.md) | [실습 목록](practice/part3-network/README.md) |
| 4. 시스템 프로그래밍 | 운영체제 기능을 코드에서 어떻게 호출할까? | [읽기](book/04-system-programming.md) | [실습 목록](practice/part4-system-programming/README.md) |
| 5. 데이터베이스 | 데이터를 어떻게 정확하고 빠르게 저장·조회할까? | [읽기](book/05-databases.md) | [실습 목록](practice/part5-databases/README.md) |
| 부록. 기술면접 | 배운 내용을 짧고 정확하게 설명할 수 있을까? | [읽기](book/06-interview-workbook.md) | [실습 목록](practice/appendix-interview/README.md) |

## 현재 학습 자료 규모

- 원본 주제 매핑: PDF 129개, 2,123쪽 전수 인덱싱
- 핵심 Python 실행 예제: 83개(컴퓨터 구조 20, 운영체제 27, 네트워크 28, 데이터베이스 8)
- C 예제: 21개(컴퓨터 구조 1, 운영체제 2, 시스템 프로그래밍 18)
- SQL 실습: 5개
- 기술면접: 50문항 + 무작위 퀴즈 + 자가 채점표
- 전자책: 학습 안내와 5개 본편, 면접 워크북

## 한 실습을 공부하는 방법

1. 실행 전에 출력이나 상태 변화를 먼저 적습니다.
2. README의 명령으로 예제를 실행합니다.
3. 예상과 달랐던 한 가지를 설명합니다.
4. 변형 과제의 숫자나 정책을 바꾸어 다시 실행합니다.
5. 코드를 보지 않고 핵심 개념을 60초 동안 말합니다.

정답을 외우기보다 예측과 관찰 사이의 차이를 설명하는 것이 목표입니다.

## 원본 자료와 GitHub 게시 범위

원본 강의 PDF와 추출한 임시 파일은 Git에서 제외합니다. GitHub에서 내려받은 자료만으로 교재를 읽고 실습을 실행할 수 있습니다.

## 프로젝트 운영

[지속 목표](GOAL.md) · [작업 규칙](AGENTS.md) · [검증 기록](PROJECT_AUDIT.md)

```bash
python3 scripts/evaluate_project.py
python3 scripts/evaluate_project.py --full
```

첫 명령은 문서 링크와 소스 코드를 검사합니다. `--full`을 붙이면 실습도 실행합니다. 원본 PDF가 없는 환경에서는 `local source catalog` 항목에 경고가 한 건 표시됩니다.
