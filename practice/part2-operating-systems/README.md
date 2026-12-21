# Part 2. 운영체제 실습실

[코스 지도](../../README.md) · [운영체제 전자책](../../book/02-operating-systems.md)

운영체제를 **자원을 나누는 관리자이자, 프로그램과 하드웨어 사이의 보호막**으로 이해하는 초급 실습 모음입니다. 원본 28개 강의의 개념을 그대로 길게 옮기지 않고, 직접 실행하고 결과를 설명할 수 있도록 새 예제로 재구성했습니다.

## 준비물과 안전 원칙

- 필수: Python 3.10 이상(표준 라이브러리만 사용)
- 선택: C 컴파일러(`cc`)와 Linux의 `strace`
- `CS101` 저장소 루트에서 명령을 실행하세요.
- 예제는 자신의 프로세스와 임시 디렉터리만 다룹니다.
- 파티션, 포맷, 마운트, 스케줄러 실시간 우선순위, Docker Swarm 변경 명령은 **실행하지 않고 문자열로만 출력**합니다.
- 출력 순서와 시간은 운영체제의 결정 때문에 실행할 때마다 조금 달라질 수 있습니다. 그 차이도 관찰 대상입니다.

[일괄 실행기](run_all.py)로 운영체제 실습 27개를 한 번에 점검할 수 있습니다.

```bash
python3 practice/part2-operating-systems/run_all.py
```

## 권장 학습 순서

| 순서 | 섹션 | 핵심 질문 | 대표 예제 |
|---:|---|---|---|
| 1 | [OS와 시스템 콜](01-os-and-system-calls/README.md) | 앱은 어떻게 커널에 일을 부탁할까? | [`fd_roundtrip.py`](01-os-and-system-calls/fd_roundtrip.py) |
| 2 | [프로세스와 스레드](02-processes-and-threads/README.md) | 실행 흐름과 자원 공유 범위는 무엇일까? | [`process_tree.py`](02-processes-and-threads/process_tree.py) |
| 3 | [CPU 스케줄링](03-cpu-scheduling/README.md) | 한정된 CPU를 어떤 순서로 나눌까? | [`scheduling_simulator.py`](03-cpu-scheduling/scheduling_simulator.py) |
| 4 | [동기화와 교착상태](04-synchronization/README.md) | 동시에 실행해도 결과를 지키려면? | [`race_and_lock.py`](04-synchronization/race_and_lock.py) |
| 5 | [가상 메모리와 캐시](05-virtual-memory/README.md) | 작은 물리 메모리를 어떻게 크게 보이게 할까? | [`page_replacement.py`](05-virtual-memory/page_replacement.py) |
| 6 | [파일 시스템](06-file-systems/README.md) | 이름과 블록은 어떻게 파일이 될까? | [`tiny_filesystem.py`](06-file-systems/tiny_filesystem.py) |
| 7 | [컨테이너](07-containers/README.md) | 커널을 공유하면서 무엇을 격리할까? | [`image_layers.py`](07-containers/image_layers.py) |

각 섹션은 `개념 → 학습 목표 → 실행 → 관찰 → 변형 과제 → 자가 점검` 순서입니다. 먼저 README의 예측 질문에 답을 적고 실행하면 더 오래 기억할 수 있습니다.

## 28개 원본 PDF 주제 커버리지

| ID | 원본 주제(요약) | 재구성 학습 위치 |
|---:|---|---|
| 031 | 운영체제 거시적으로 보기 | 01 README, 전자책 1장 |
| 032 | 가상 머신에 Linux 설치 | 01 [`environment_report.py`](01-os-and-system-calls/environment_report.py), VM 체크리스트 |
| 033 | strace 시스템 콜 관찰 | 01 [`syscall_observer.py`](01-os-and-system-calls/syscall_observer.py), 선택 strace 절차 |
| 034 | 대표 Linux 시스템 콜 | 01 [`fd_roundtrip.py`](01-os-and-system-calls/fd_roundtrip.py), [`syscall_demo.c`](01-os-and-system-calls/syscall_demo.c) |
| 035 | 커널/사용자 영역의 프로세스 | 02 [`memory_layout.c`](02-processes-and-threads/memory_layout.c), 전자책 2장 |
| 036 | 프로세스 생성과 상태 | 02 [`process_lifecycle.py`](02-processes-and-threads/process_lifecycle.py), [`process_tree.py`](02-processes-and-threads/process_tree.py) |
| 037 | 스레드 | 02 [`threads_vs_processes.py`](02-processes-and-threads/threads_vs_processes.py) |
| 038 | 멀티프로세스와 멀티스레드 실습 | 02의 세 실행 예제 |
| 039 | 우선순위와 스케줄링 큐 | 03 [`queue_state_simulator.py`](03-cpu-scheduling/queue_state_simulator.py), [`nice_observer.py`](03-cpu-scheduling/nice_observer.py) |
| 040 | CPU 스케줄링 알고리즘 | 03 [`scheduling_simulator.py`](03-cpu-scheduling/scheduling_simulator.py)(FCFS/SJF/RR) |
| 041 | Linux 스케줄링 | 03 [`nice_observer.py`](03-cpu-scheduling/nice_observer.py), 전자책 3장 |
| 042 | 프로세스 동기화 | 04 [`race_and_lock.py`](04-synchronization/race_and_lock.py) |
| 043 | 생산자-소비자 문제 | 04 [`producer_consumer.py`](04-synchronization/producer_consumer.py) |
| 044 | 뮤텍스와 세마포어 | 04 [`race_and_lock.py`](04-synchronization/race_and_lock.py), [`semaphore_pool.py`](04-synchronization/semaphore_pool.py) |
| 045 | 조건 변수와 모니터 | 04 [`condition_monitor.py`](04-synchronization/condition_monitor.py) |
| 046 | 동기화 실습 | 04의 네 동기화 예제 |
| 047 | 교착상태와 해결 | 04 [`deadlock_lab.py`](04-synchronization/deadlock_lab.py) |
| 048 | 페이징과 페이지 테이블 | 05 [`address_translation.py`](05-virtual-memory/address_translation.py) |
| 049 | 요구 페이징과 스래싱 | 05 [`demand_paging.py`](05-virtual-memory/demand_paging.py) |
| 050 | 페이지 폴트 관찰 | 05 [`page_fault_observer.py`](05-virtual-memory/page_fault_observer.py) |
| 051 | 페이지 교체 알고리즘 | 05 [`page_replacement.py`](05-virtual-memory/page_replacement.py) |
| 052 | Copy-on-write | 05 [`cow_model.py`](05-virtual-memory/cow_model.py) |
| 053 | 캐시 메모리 정책 | 05 [`cache_policies.py`](05-virtual-memory/cache_policies.py) |
| 054 | 파일과 디렉터리 | 06 [`metadata_walk.py`](06-file-systems/metadata_walk.py) |
| 055 | 파일 시스템 생성 과정 | 06 [`tiny_filesystem.py`](06-file-systems/tiny_filesystem.py), [`storage_dry_run.py`](06-file-systems/storage_dry_run.py) |
| 056 | 파일 시스템 만들고 연결 | 06 [`storage_dry_run.py`](06-file-systems/storage_dry_run.py)(비파괴 모의 실행) |
| 057 | 파일 시스템 종류와 특성 | 06 [`allocation_models.py`](06-file-systems/allocation_models.py), 전자책 6장 |
| 058 | 컨테이너 | 07의 모델·이미지·dry-run 예제 |

## 학습 기록법

각 예제마다 다음 네 줄을 노트에 남겨 보세요.

1. 실행 전 예상: 어떤 순서/값이 나올까?
2. 실제 결과: 예상과 달랐던 한 줄은?
3. OS의 결정: 어떤 자원 관리가 결과에 관여했나?
4. 한 가지 변형: 입력을 바꿨을 때 무슨 일이 생겼나?
