# 학습 안내: 읽기보다 실행하기

[전자책 목차](README.md) · [코스 지도](../README.md)

## 이 코스가 다루는 한 가지 큰 이야기

프로그램은 명령어와 데이터로 바뀌어 CPU에서 실행됩니다. 운영체제는 CPU, 메모리, 파일을 여러 프로그램이 나눠 쓰게 합니다. 네트워크는 다른 컴퓨터의 프로그램과 데이터를 주고받게 하고, 시스템 프로그래밍은 그 기능을 직접 호출하는 방법입니다. 데이터베이스는 많은 데이터를 오래, 정확하게, 빠르게 다루는 규칙을 제공합니다. 다섯 과목은 따로 떨어진 암기 목록이 아니라 한 프로그램이 실제로 동작하는 과정의 서로 다른 확대 화면입니다.

## 준비물

- Python 3.10 이상 권장
- C 컴파일러(`cc`, `gcc`, `clang` 중 하나)
- 터미널과 텍스트 편집기
- 선택: Docker, Wireshark, MySQL, MongoDB, Redis

선택 도구가 없어도 핵심 실습은 시뮬레이션과 표준 라이브러리로 끝까지 진행할 수 있습니다.

## 12주 권장 로드맵

| 주 | 주제 | 만들어 볼 것 | 말로 답할 질문 |
|---|---|---|---|
| 1 | [이진수와 인코딩](../practice/part1-computer-architecture/03-data-representation/README.md) · [엔디안](../practice/part1-computer-architecture/05-memory-cache/README.md) | 바이트 관찰기 | 같은 값이 왜 여러 방식으로 보일까? |
| 2 | [CPU](../practice/part1-computer-architecture/04-cpu/README.md) · [명령어](../practice/part1-computer-architecture/02-instructions/README.md) | 작은 CPU 시뮬레이터 | 명령어 한 개는 어떤 단계를 지날까? |
| 3 | [메모리와 캐시](../practice/part1-computer-architecture/05-memory-cache/README.md) | 캐시/주소 변환 시뮬레이터 | 캐시는 왜 빠르고 언제 실패할까? |
| 4 | [프로세스](../practice/part2-operating-systems/02-processes-and-threads/README.md) · [스케줄링](../practice/part2-operating-systems/03-cpu-scheduling/README.md) | 스케줄러 시뮬레이터 | 프로그램과 프로세스는 무엇이 다를까? |
| 5 | [동기화와 교착상태](../practice/part2-operating-systems/04-synchronization/README.md) | 생산자-소비자 실습 | 공유 데이터에는 왜 규칙이 필요할까? |
| 6 | [가상 메모리](../practice/part2-operating-systems/05-virtual-memory/README.md) · [파일 시스템](../practice/part2-operating-systems/06-file-systems/README.md) | 페이지 교체 실험 | 메모리보다 큰 프로그램은 어떻게 실행될까? |
| 7 | [Ethernet](../practice/part3-network/02-link-layer/README.md) · [IP와 라우팅](../practice/part3-network/03-internet-layer/README.md) | 패킷/서브넷 관찰기 | 주소는 계층마다 왜 다를까? |
| 8 | [TCP와 UDP](../practice/part3-network/04-transport-layer/README.md) · [HTTP](../practice/part3-network/05-application-layer/README.md) | localhost 서버·클라이언트 | 신뢰성과 속도는 어떻게 맞바꿀까? |
| 9 | [파일](../practice/part4-system-programming/01-files/README.md) · [프로세스 API](../practice/part4-system-programming/02-processes-threads/README.md) | C 파일/프로세스 도구 | 라이브러리 호출과 시스템 콜은 무엇이 다를까? |
| 10 | [IPC와 신호](../practice/part4-system-programming/02-processes-threads/README.md) · [소켓](../practice/part4-system-programming/03-sockets/README.md) | 파이프·스레드·소켓 실습 | 프로세스는 어떤 통로로 협력할까? |
| 11 | [SQL과 관계형 모델](../practice/part5-databases/01-relational/README.md) | 수강 관리 DB | 키와 제약조건은 어떤 오류를 막을까? |
| 12 | [인덱스와 JOIN](../practice/part5-databases/02-query-design/README.md) · [NoSQL](../practice/part5-databases/03-nosql/README.md) | 쿼리 비교·캐시 모형 | 저장 구조를 바꾸면 무엇이 빨라질까? |

## 매 실습의 네 번 반복

### 1. 예측

코드를 실행하기 전에 결과, 순서, 시간, 상태 중 하나를 적습니다. 틀린 예측은 실패가 아니라 가장 좋은 학습 데이터입니다.

### 2. 관찰

한 번에 한 변수만 바꿉니다. 로그에 번호나 시간을 붙여 순서를 확인하고, 작은 입력부터 시작합니다.

### 3. 설명

`무엇이 일어났는가`, `왜 일어났는가`, `조건이 바뀌면 어떻게 되는가`를 각각 한 문장으로 씁니다.

### 4. 변형

정책, 입력 크기, 지연 시간, 자료 구조를 바꿔 가설을 다시 시험합니다. 이 단계에서 예제가 내 코드가 됩니다.

## 막혔을 때

1. 오류 메시지의 첫 줄과 마지막 줄을 읽습니다.
2. 실행 중인 파일과 현재 디렉터리를 확인합니다.
3. 입력을 가장 작은 값으로 줄입니다.
4. `python3 scripts/evaluate_project.py`로 저장소 전체 문제인지 해당 실습 문제인지 구분합니다.
5. README의 자가점검 질문에 답하지 못하면 바로 앞 개념으로 돌아갑니다.

## 최종 종합 프로젝트

`학습 기록 API`를 만들어 보세요. SQLite에 학습 기록을 저장하고, localhost TCP/HTTP 서버로 조회하며, 여러 요청을 스레드로 처리하고, 캐시를 추가한 뒤 성능을 비교합니다. 이 프로젝트 하나에 파일, 프로세스/스레드, 네트워크, 데이터베이스, 캐시 개념이 모두 연결됩니다. 각 파트의 마지막 변형 과제가 이 프로젝트의 한 조각이 됩니다.

---

[전자책 목차](README.md) · [컴퓨터 구조 →](01-computer-architecture.md)
