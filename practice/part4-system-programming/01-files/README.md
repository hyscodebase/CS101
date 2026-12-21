# 1. 파일 API 실습

[시스템 프로그래밍 실습 목록](../README.md) · [전자책](../../../book/04-system-programming.md)

## 핵심 모형

파일 디스크립터는 한 프로세스가 열린 자원을 가리키는 작은 정수입니다. 0, 1, 2는 보통 표준 입력·출력·오류이고, 파일뿐 아니라 파이프와 소켓도 fd로 다룹니다. `FILE *` 스트림은 버퍼링과 형식화 입출력을 더한 C 라이브러리 수준의 포장입니다.

## 실행

```bash
make -C practice/part4-system-programming
./practice/part4-system-programming/build/01-files/fd_stream
./practice/part4-system-programming/build/01-files/file_io
./practice/part4-system-programming/build/01-files/stdio_records
./practice/part4-system-programming/build/01-files/directory_walk
./practice/part4-system-programming/build/01-files/link_lab
./practice/part4-system-programming/build/01-files/stat_lab
./practice/part4-system-programming/build/01-files/mmap_lab
```

## 관찰 순서

1. 각 API의 성공 반환값과 실패 반환값을 찾습니다.
2. 파일 위치가 fd/stream 상태의 일부라는 점을 `lseek`, `ftell`로 확인합니다.
3. 링크 실습에서 inode와 링크 수를 비교합니다. 파일 이름과 파일 데이터가 같은 개념이 아님을 설명합니다.
4. `mmap` 실습에서 배열처럼 쓴 바이트가 언제 파일에 반영되는지 확인합니다.

## 변형 과제

- `file_io.c`의 두 번째 쓰기에 `O_APPEND`를 사용하고 `lseek`과의 관계를 관찰하세요.
- `stdio_records.c`의 구조체를 파일에 그대로 쓰는 방식이 다른 CPU/컴파일러 사이에서 안전하지 않은 이유를 찾으세요.
- 심볼릭 링크의 원본만 삭제한 뒤 `lstat`과 `stat` 결과를 비교하세요.
- `mmap_lab.c`에서 `MAP_SHARED`를 `MAP_PRIVATE`로 바꾸고 원본 파일이 바뀌는지 확인하세요.

## 자가점검

- fd 1과 fd 2를 분리하면 어떤 장점이 있나요?
- 하드 링크를 지워도 데이터가 남을 수 있는 조건은 무엇인가요?
- `mmap`의 offset이 페이지 경계 제약을 받는 이유는 무엇인가요?

---

[← 첫 빌드](../00-orientation/README.md) · [프로세스와 IPC →](../02-processes-threads/README.md)
