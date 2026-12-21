# 01. 운영체제와 시스템 콜

[운영체제 실습 목록](../README.md) · [전자책](../../../book/02-operating-systems.md)

## 개념

응용 프로그램은 CPU, 메모리, 파일, 장치를 마음대로 만지지 않습니다. 보통 사용자 모드에서 실행하다가 파일 읽기처럼 보호된 서비스가 필요할 때 시스템 콜을 통해 커널에 요청합니다. 커널은 권한과 인자를 확인하고 결과를 돌려줍니다. Python의 `open()`도 아래쪽에서는 운영체제의 파일 열기·읽기·닫기 기능으로 이어집니다.

가상 머신(VM)은 게스트 운영체제와 그 커널까지 따로 실행하고, 컨테이너는 호스트 커널을 공유합니다. 처음 Linux를 공부할 때 VM은 격리된 연습장이지만, 이 자료의 예제는 macOS·Linux에서 Python만으로도 실행됩니다.

## 학습 목표

- 커널, 사용자 모드, 시스템 콜의 관계를 말할 수 있다.
- 파일 디스크립터가 프로세스 안의 정수 핸들임을 관찰한다.
- `strace`가 없는 환경에서도 호출 경계를 단계별로 기록한다.
- VM 설치 전에 CPU, OS, Python, 가상화 단서를 안전하게 점검한다.

## 실행법

```bash
python3 practice/part2-operating-systems/01-os-and-system-calls/environment_report.py
python3 practice/part2-operating-systems/01-os-and-system-calls/fd_roundtrip.py
python3 practice/part2-operating-systems/01-os-and-system-calls/syscall_observer.py

# 선택: C 컴파일러가 있을 때
cc -Wall -Wextra -std=c11 -D_POSIX_C_SOURCE=200809L practice/part2-operating-systems/01-os-and-system-calls/syscall_demo.c -o /tmp/cs101-syscall-demo
/tmp/cs101-syscall-demo

# 선택: Linux에 strace가 이미 설치되어 있을 때만
strace -c python3 practice/part2-operating-systems/01-os-and-system-calls/fd_roundtrip.py
```

`strace` 설치에는 관리자 권한과 네트워크가 필요할 수 있으므로 이 저장소는 자동 설치하지 않습니다. macOS에서는 `strace` 대신 이 섹션의 관찰기와 Python 감사 훅을 사용합니다.

## 관찰 포인트

- 표준 입력·출력·오류의 관례적 FD는 각각 0, 1, 2이고 새 파일은 보통 3 이상입니다.
- `write → seek → read → close` 순서와 커널에 부탁하는 동작을 연결해 보세요.
- 환경 보고서의 값은 VM 여부를 확정하는 증거가 아니라 설치 판단을 돕는 단서입니다.
- C의 라이브러리 함수와 시스템 콜은 같은 말이 아닙니다. 이 예제의 `open/read/write/close`는 POSIX 호출 인터페이스입니다.

## 변형 과제

1. `fd_roundtrip.py`의 문자열을 한글로 바꾸고 UTF-8 바이트 길이를 비교하세요.
2. `syscall_observer.py`에서 두 번째 파일 읽기를 추가하고 이벤트가 몇 개 늘어나는지 세세요.
3. Linux VM에서 `strace -e trace=openat,read,write,close ...`로 필터를 적용하세요.
4. VM을 만든다면 스냅샷을 먼저 저장하고, 메모리 2GB와 4GB에서 동일 예제의 차이를 기록하세요.

## 자가 점검

- [ ] 시스템 콜이 왜 보호 경계인지 설명할 수 있다.
- [ ] 파일 디스크립터와 파일 이름의 차이를 설명할 수 있다.
- [ ] 사용자 모드에서 커널 서비스로 넘어가는 예를 3개 들 수 있다.
- [ ] VM과 컨테이너의 커널 공유 여부를 구분할 수 있다.

---

[프로세스와 스레드 →](../02-processes-and-threads/README.md)
