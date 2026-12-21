# Part 4. 시스템 프로그래밍 실습

[코스 지도](../../README.md) · [시스템 프로그래밍 전자책](../../book/04-system-programming.md)

운영체제에서 배운 파일, 프로세스, 스레드, IPC, 소켓을 C 코드의 실제 API로 관찰합니다. 모든 예제는 자신의 임시 파일만 사용하며, 네트워크 예제는 `127.0.0.1`에서 한 번 통신한 뒤 종료됩니다.

## 시작하기

저장소 루트에서 다음 명령을 실행하면 [Makefile](Makefile)의 규칙에 따라 예제 18개를 빌드하고 실행합니다.

```bash
make -C practice/part4-system-programming run
```

개별 예제는 `./practice/part4-system-programming/build/01-files/fd_stream`처럼 실행합니다. Linux에서는 `gcc`, macOS에서는 기본 `clang`으로 빌드할 수 있습니다.

## 권장 순서

1. [오리엔테이션](00-orientation/README.md): 시스템 콜과 라이브러리, C 빌드, `man` 읽기
2. [파일 다루기](01-files/README.md): 디스크립터, 스트림, 디렉터리, 링크, 메타데이터, `mmap`
3. [프로세스·스레드·IPC](02-processes-threads/README.md): `fork`, `exec`, 스레드, 동기화, 공유 메모리, 파이프, 신호
4. [소켓](03-sockets/README.md): 로컬 IPC, TCP, UDP

## 실습 목록

| 예제 | 핵심 관찰 |
|---|---|
| [`fd_stream.c`](01-files/fd_stream.c) | 정수 fd와 `FILE *`가 같은 열린 파일을 표현하는 방법 |
| [`file_io.c`](01-files/file_io.c) | `open/read/write/lseek/close`의 반환값과 파일 위치 |
| [`stdio_records.c`](01-files/stdio_records.c) | 형식화 텍스트와 고정 크기 바이너리 레코드 |
| [`directory_walk.c`](01-files/directory_walk.c) | 디렉터리도 열고 순회하는 객체라는 사실 |
| [`link_lab.c`](01-files/link_lab.c) | 하드 링크의 같은 inode와 심볼릭 링크의 경로 참조 |
| [`stat_lab.c`](01-files/stat_lab.c) | 크기, 권한, 링크 수, 파일 종류 메타데이터 |
| [`mmap_lab.c`](01-files/mmap_lab.c) | 메모리 쓰기가 파일 변경으로 이어지는 과정 |
| [`fork_wait.c`](02-processes-threads/fork_wait.c) | 부모·자식 PID와 종료 상태 회수 |
| [`exec_child.c`](02-processes-threads/exec_child.c) | `fork` 뒤 프로세스 이미지를 `exec`로 교체 |
| [`threads.c`](02-processes-threads/threads.c) | 같은 주소 공간을 공유하는 실행 흐름 |
| [`counter_sync.c`](02-processes-threads/counter_sync.c) | 분리된 load/store의 갱신 손실과 원자 연산·뮤텍스 |
| [`named_semaphore.c`](02-processes-threads/named_semaphore.c) | 세마포 카운트로 동시 진입 수 제한 |
| [`shared_memory.c`](02-processes-threads/shared_memory.c) | `mmap` 공유 영역을 부모와 자식이 함께 변경 |
| [`pipe_ipc.c`](02-processes-threads/pipe_ipc.c) | 단방향 바이트 스트림과 읽기/쓰기 끝 닫기 |
| [`signal_demo.c`](02-processes-threads/signal_demo.c) | 신호 마스크와 동기식 `sigwait` |
| [`socketpair_lab.c`](03-sockets/socketpair_lab.c) | 네트워크 없이 사용하는 양방향 로컬 소켓 |
| [`tcp_loopback.c`](03-sockets/tcp_loopback.c) | `socket-bind-listen-accept-connect-send-recv` |
| [`udp_loopback.c`](03-sockets/udp_loopback.c) | 연결 없이 주소와 함께 보내고 받기 |

## 원본 20개 주제 커버리지

| ID | 원본 주제 | 연결된 학습 자료/실습 |
|---:|---|---|
| 093 | 리눅스 시스템 프로그래밍 개관 | 오리엔테이션, 전자책 4장 |
| 094 | vi·vim 편집기 | 오리엔테이션의 편집기 생존 명령 |
| 095 | 파일 디스크립터와 파일 포인터 | [`fd_stream.c`](01-files/fd_stream.c) |
| 096 | 파일 입력 | [`file_io.c`](01-files/file_io.c), [`stdio_records.c`](01-files/stdio_records.c) |
| 097 | 파일 출력 | [`file_io.c`](01-files/file_io.c), [`stdio_records.c`](01-files/stdio_records.c) |
| 098 | 디렉터리 다루기 | [`directory_walk.c`](01-files/directory_walk.c) |
| 099 | 하드 링크와 심볼릭 링크 | [`link_lab.c`](01-files/link_lab.c) |
| 100 | 파일 속성 | [`stat_lab.c`](01-files/stat_lab.c) |
| 101 | 파일 메모리 매핑 | [`mmap_lab.c`](01-files/mmap_lab.c), [`shared_memory.c`](02-processes-threads/shared_memory.c) |
| 102 | 프로세스 | [`fork_wait.c`](02-processes-threads/fork_wait.c), [`exec_child.c`](02-processes-threads/exec_child.c) |
| 103 | 스레드 | [`threads.c`](02-processes-threads/threads.c), [`counter_sync.c`](02-processes-threads/counter_sync.c) |
| 104 | 뮤텍스와 세마포 | [`counter_sync.c`](02-processes-threads/counter_sync.c), [`named_semaphore.c`](02-processes-threads/named_semaphore.c) |
| 105 | 공유 메모리 IPC | [`shared_memory.c`](02-processes-threads/shared_memory.c) |
| 106 | 파이프 IPC | [`pipe_ipc.c`](02-processes-threads/pipe_ipc.c) |
| 107 | 신호 | [`signal_demo.c`](02-processes-threads/signal_demo.c) |
| 108 | 소켓 개관 | 소켓 README, [`socketpair_lab.c`](03-sockets/socketpair_lab.c) |
| 109 | TCP 소켓 API | [`tcp_loopback.c`](03-sockets/tcp_loopback.c) |
| 110 | TCP 소켓 프로그래밍 | [`tcp_loopback.c`](03-sockets/tcp_loopback.c) 변형 과제 |
| 111 | UDP 소켓 API | [`udp_loopback.c`](03-sockets/udp_loopback.c) |
| 112 | UDP 소켓 프로그래밍 | [`udp_loopback.c`](03-sockets/udp_loopback.c) 변형 과제 |

## 파트 종합 과제

`tcp_loopback.c`의 서버가 받은 문자열을 파이프로 작업 프로세스에 전달하고, 처리 결과를 다시 클라이언트에 돌려주게 만드세요. 종료 신호, 자식 회수, 부분 송수신, 오류 반환을 모두 처리하면 파일 디스크립터·프로세스·IPC·소켓이 한 프로그램에서 연결됩니다.
