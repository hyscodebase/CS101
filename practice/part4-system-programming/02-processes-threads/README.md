# 2. 프로세스, 스레드, IPC

[시스템 프로그래밍 실습 목록](../README.md) · [전자책](../../../book/04-system-programming.md)

## 핵심 모형

프로세스는 독립된 주소 공간을 가진 실행 중인 프로그램이고, 스레드는 한 프로세스 안의 실행 흐름입니다. `fork`는 현재 프로세스의 논리적 복사본을 만들고, `exec`는 그 프로세스 안의 프로그램 이미지를 새 코드로 교체합니다. 부모는 `wait`로 자식의 종료 상태를 회수해야 합니다.

스레드는 메모리를 쉽게 공유하는 만큼 동기화가 필요합니다. 뮤텍스는 한 번에 한 실행 흐름만 임계 구역에 들어가게 하고, 세마포는 정해진 수만큼 허용합니다. 프로세스는 파이프, 공유 메모리, 신호, 소켓 같은 명시적 IPC를 사용합니다.

## 실행

```bash
make -C practice/part4-system-programming
./practice/part4-system-programming/build/02-processes-threads/fork_wait
./practice/part4-system-programming/build/02-processes-threads/exec_child
./practice/part4-system-programming/build/02-processes-threads/threads
./practice/part4-system-programming/build/02-processes-threads/counter_sync
./practice/part4-system-programming/build/02-processes-threads/named_semaphore
./practice/part4-system-programming/build/02-processes-threads/shared_memory
./practice/part4-system-programming/build/02-processes-threads/pipe_ipc
./practice/part4-system-programming/build/02-processes-threads/signal_demo
```

출력 순서는 스케줄링에 따라 일부 달라질 수 있습니다. 순서가 바뀌는 것과 값의 정확성이 깨지는 것을 구분하세요.

## 변형 과제

- `fork_wait.c`에서 자식을 두 개 만들고 어느 자식이 먼저 회수되는지 여러 번 관찰하세요.
- `counter_sync.c`의 스레드 수와 반복 수를 늘려 갱신 손실 빈도를 비교하세요.
- 파이프 메시지 앞에 4바이트 길이를 붙여 여러 메시지의 경계를 복원하세요.
- 공유 메모리 갱신에 이름 있는 세마포를 결합해 두 프로세스의 임계 구역을 보호하세요.

## 자가점검

- `fork` 반환값만으로 부모와 자식을 어떻게 구분하나요?
- 스레드는 무엇을 공유하고 무엇을 각자 가지나요?
- 파이프의 사용하지 않는 끝을 닫지 않으면 EOF 관찰이 늦어지는 이유는 무엇인가요?

---

[← 파일 API](../01-files/README.md) · [소켓 →](../03-sockets/README.md)
