# 02. 프로세스와 스레드

[운영체제 실습 목록](../README.md) · [전자책](../../../book/02-operating-systems.md)

## 개념

프로그램은 디스크에 놓인 명령과 데이터이고, 프로세스는 그것이 실행되며 CPU 시간·가상 주소 공간·열린 파일 같은 자원을 받은 상태입니다. 커널은 PID, 레지스터 문맥, 상태, 스케줄링 정보 등을 관리합니다. 프로세스는 보통 생성, 준비, 실행, 대기, 종료의 상태를 오갑니다.

스레드는 한 프로세스 안의 실행 흐름입니다. 같은 프로세스의 스레드는 코드·힙·열린 파일을 공유하지만 각자의 스택과 실행 문맥을 가집니다. 별도 프로세스는 기본 주소 공간이 분리되어 있어 데이터를 나누려면 파이프, 큐, 공유 메모리 같은 IPC가 필요합니다.

## 학습 목표

- 프로그램, 프로세스, 스레드의 차이를 설명한다.
- PID/PPID와 부모-자식 관계를 관찰한다.
- 실행·대기·종료 상태를 실제 자식 프로세스에서 찾는다.
- 스레드의 공유 메모리와 프로세스의 격리를 비교한다.
- 코드/데이터/BSS/힙/스택의 주소가 서로 다른 영역임을 관찰한다.

## 실행법

```bash
python3 practice/part2-operating-systems/02-processes-and-threads/process_tree.py
python3 practice/part2-operating-systems/02-processes-and-threads/process_lifecycle.py
python3 practice/part2-operating-systems/02-processes-and-threads/threads_vs_processes.py

# 선택: C 메모리 영역 관찰
cc -Wall -Wextra -std=c11 practice/part2-operating-systems/02-processes-and-threads/memory_layout.c -o /tmp/cs101-memory
/tmp/cs101-memory
```

## 관찰 포인트

- 부모가 만든 자식의 PID는 모두 다르고 PPID는 부모 PID를 가리킵니다.
- `sleep` 중인 프로세스는 CPU를 계속 쓰는 실행 상태가 아니라 사건/타이머를 기다립니다.
- 스레드는 같은 리스트를 바로 바꾸지만, `spawn`으로 만든 프로세스의 일반 리스트 변경은 부모에게 보이지 않습니다.
- 멀티프로세스가 항상 빠른 것은 아닙니다. 생성·직렬화·IPC 비용이 있습니다.
- 주소 출력의 대소 관계를 언어 표준의 보장으로 오해하지 마세요. 한 실행에서 영역이 분리되어 있다는 관찰입니다.

## 변형 과제

1. 자식 수를 3개에서 6개로 늘리고 PID 출력 순서가 고정되는지 확인하세요.
2. `process_lifecycle.py`의 대기 시간을 바꾸고 `poll()`의 반환 시점을 기록하세요.
3. CPU 작업 반복 수를 10배 늘려 스레드/프로세스 시간을 비교하세요.
4. 프로세스끼리 값을 공유하도록 `multiprocessing.Queue` 또는 `Value`를 추가하세요.

## 자가 점검

- [ ] PCB가 왜 사용자 프로그램 자체가 아니라 커널 자료구조인지 설명할 수 있다.
- [ ] 준비 상태와 대기 상태의 차이를 CPU 관점에서 말할 수 있다.
- [ ] 스레드마다 독립인 것과 공유하는 것을 각각 2개 이상 말할 수 있다.
- [ ] IPC가 필요한 이유를 설명할 수 있다.

---

[← 시스템 콜](../01-os-and-system-calls/README.md) · [CPU 스케줄링 →](../03-cpu-scheduling/README.md)
