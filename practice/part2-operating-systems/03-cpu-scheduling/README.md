# 03. CPU 스케줄링

[운영체제 실습 목록](../README.md) · [전자책](../../../book/02-operating-systems.md)

## 개념

실행 가능한 작업이 CPU보다 많으면 운영체제는 준비 큐에서 다음 작업을 고릅니다. 입출력을 기다리는 작업은 대기 큐로 이동하고, 사건이 끝나면 다시 준비 큐에 들어옵니다. 선점형 정책은 실행 중인 작업에서 CPU를 회수할 수 있고, 비선점형 정책은 작업이 끝나거나 스스로 대기할 때까지 두는 방식입니다.

- FCFS: 먼저 온 작업부터 끝까지 실행합니다. 단순하지만 긴 작업 뒤의 짧은 작업들이 함께 늦어지는 호위 효과가 생깁니다.
- SJF: 실행 시간이 가장 짧은 작업부터 고릅니다. 평균 대기 시간이 짧아질 수 있지만 실제 미래 실행 시간을 정확히 알기 어렵습니다.
- RR: 일정 시간(퀀텀)만 실행하고 미완료 작업을 큐 뒤로 보냅니다. 응답성은 좋아지지만 퀀텀이 너무 작으면 문맥 교환이 많아집니다.
- 우선순위: 중요한 작업을 먼저 고르되, 낮은 우선순위의 아사를 막기 위해 에이징 같은 장치가 필요합니다.

## 학습 목표

- 준비 큐와 대기 큐의 역할을 상태 전이와 연결한다.
- FCFS, SJF, RR의 간트 차트와 대기 시간을 비교한다.
- 선점과 문맥 교환의 비용·응답성 절충을 설명한다.
- nice 값은 힌트이지 CPU 실행 순서를 보장하는 예약표가 아님을 안다.

## 실행법

```bash
python3 practice/part2-operating-systems/03-cpu-scheduling/scheduling_simulator.py
python3 practice/part2-operating-systems/03-cpu-scheduling/scheduling_simulator.py --algorithm rr --quantum 1
python3 practice/part2-operating-systems/03-cpu-scheduling/queue_state_simulator.py
python3 practice/part2-operating-systems/03-cpu-scheduling/nice_observer.py
```

## 관찰 포인트

- 같은 작업 집합인데도 정책에 따라 첫 응답 시점과 평균 대기 시간이 달라집니다.
- RR 퀀텀 1과 4에서 실행 조각 수를 비교하세요. 조각 경계는 문맥 교환 가능 지점입니다.
- I/O 대기 중인 작업은 준비 큐를 차지하지 않습니다.
- Unix 계열의 nice는 보통 `-20`부터 `19`까지이며 값이 클수록 다른 일반 작업에 더 양보합니다. 권한 없이 nice를 낮추려 하지 않습니다.
- Linux의 구체적인 공정 스케줄러 구현은 커널 버전에 따라 발전합니다. 여기서는 가중치와 누적 실행량을 이용해 공정성을 추구한다는 핵심 모델을 익힙니다.

## 변형 과제

1. 작업 `D(실행시간 10)`을 추가해 FCFS 호위 효과를 만드세요.
2. RR 퀀텀을 1, 2, 8로 바꾸고 평균 대기와 조각 수를 표로 만드세요.
3. SJF에서 긴 작업이 계속 밀리는 입력을 만들고 에이징 아이디어를 적으세요.
4. `queue_state_simulator.py`에서 I/O 시간이 긴 작업을 하나 추가하세요.

## 자가 점검

- [ ] 응답 시간, 대기 시간, 반환 시간의 차이를 설명할 수 있다.
- [ ] FCFS와 RR이 각각 비선점/선점인 이유를 말할 수 있다.
- [ ] 퀀텀이 너무 작거나 클 때의 문제를 설명할 수 있다.
- [ ] nice 값을 바꿔도 특정 실행 순서를 보장할 수 없는 이유를 말할 수 있다.

---

[← 프로세스와 스레드](../02-processes-and-threads/README.md) · [동기화 →](../04-synchronization/README.md)
