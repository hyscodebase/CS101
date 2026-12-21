# 3. 소켓 프로그래밍

[시스템 프로그래밍 실습 목록](../README.md) · [전자책](../../../book/04-system-programming.md)

## 핵심 모형

소켓도 fd입니다. TCP 서버는 `socket -> bind -> listen -> accept`, 클라이언트는 `socket -> connect` 순서로 연결한 뒤 바이트 스트림을 주고받습니다. UDP는 연결 설정 없이 각 데이터그램에 목적지/출발지 주소를 붙여 `sendto`, `recvfrom`으로 통신합니다.

이 폴더의 IP 소켓은 모두 `127.0.0.1`의 운영체제가 고른 임시 포트에만 바인딩합니다. 외부 기기에 접근하지 않으며 한 요청 뒤 종료됩니다.

## 실행

```bash
make -C practice/part4-system-programming
./practice/part4-system-programming/build/03-sockets/socketpair_lab
./practice/part4-system-programming/build/03-sockets/tcp_loopback
./practice/part4-system-programming/build/03-sockets/udp_loopback
```

## 관찰 포인트

- `accept`가 반환하는 fd는 듣기 소켓과 다른, 연결 전용 소켓입니다.
- TCP의 한 번 `send`와 한 번 `recv`가 메시지 경계를 보장하지 않습니다. 실제 프로그램은 길이 또는 구분자 규약과 반복 송수신이 필요합니다.
- UDP는 데이터그램 경계를 보존하지만 배달, 순서, 중복 제거를 보장하지 않습니다.
- `htons`와 `ntohs`는 호스트 바이트 순서와 네트워크 바이트 순서를 변환합니다.

## 변형 과제

- TCP 메시지 앞에 네트워크 바이트 순서의 4바이트 길이를 붙이세요.
- UDP 클라이언트에 0.2초 타임아웃과 최대 3회 재시도를 추가하세요.
- 서버가 동시에 3개 클라이언트를 처리하도록 스레드를 추가하되 총 요청 수 뒤 종료하게 하세요.

## 자가점검

- `bind(..., port=0)`은 실습에 왜 유용한가요?
- TCP 듣기 소켓과 연결 소켓의 역할은 어떻게 다른가요?
- 파일 API와 소켓 API가 비슷한 형태를 가지는 이유는 무엇인가요?

---

[← 프로세스와 IPC](../02-processes-threads/README.md) · [데이터베이스 실습 →](../../part5-databases/README.md)
