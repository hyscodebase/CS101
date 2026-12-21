# 02. 소스 코드에서 명령어까지

[컴퓨터 구조 실습 목록](../README.md) · [전자책](../../../book/01-computer-architecture.md)

## 개념

사람이 쓰는 고급 언어는 CPU가 직접 이해하는 기계어 또는 그에 가까운 내부 표현으로 바뀝니다. “컴파일 언어/인터프리터 언어”는 완전한 양자택일이 아닙니다. Python도 소스를 바이트코드로 컴파일한 뒤 가상 머신이 해석하고, 현대 CPU는 복잡한 기계 명령을 더 작은 내부 연산으로 바꾸기도 합니다.

명령어는 대체로 **연산 코드**(opcode)와 **오퍼랜드**(operand)로 나눌 수 있습니다. 제한된 명령어 비트 안에서 값 자체, 메모리 주소, 레지스터 등을 지정하는 방식이 주소 지정입니다. `tiny_isa.py`에서는 즉시·직접·간접·레지스터·레지스터 간접 주소 지정을 같은 `LOAD` 의미로 비교합니다.

## 학습 목표

- 소스, 바이트코드/어셈블리, 기계 코드의 층을 구분한다.
- opcode와 operand를 읽고 명령어의 의도를 설명한다.
- 주소 지정 방식마다 필요한 메모리 접근 횟수와 표현 범위를 비교한다.
- 컴파일 최적화 전후의 어셈블리 차이를 관찰한다.

## 실행법

```bash
python3 practice/part1-computer-architecture/02-instructions/python_bytecode.py
python3 practice/part1-computer-architecture/02-instructions/tiny_isa.py
```

C 컴파일러가 있다면 선택 실습을 합니다.

```bash
cc -O0 -S practice/part1-computer-architecture/02-instructions/compile_observe.c -o /tmp/cs101-O0.s
cc -O2 -S practice/part1-computer-architecture/02-instructions/compile_observe.c -o /tmp/cs101-O2.s
diff -u /tmp/cs101-O0.s /tmp/cs101-O2.s || true
cc -O2 practice/part1-computer-architecture/02-instructions/compile_observe.c -o /tmp/cs101-compile
/tmp/cs101-compile
```

Linux에서는 `objdump -d /tmp/cs101-compile`, macOS에서는 `otool -tvV /tmp/cs101-compile`로 실행 파일의 명령어를 더 볼 수 있습니다.

## 관찰 포인트

- Python의 `for`, 덧셈, 반환이 여러 바이트코드 명령으로 펼쳐집니다.
- 상수 표현식을 함수 안에서 사용하면 최적화 단계가 일부 계산을 미리 끝낼 수 있습니다.
- 간접 주소 지정은 최종 데이터까지 도달할 때 메모리를 한 번 더 읽습니다.
- 작은 ISA의 `JZ`는 프로그램 카운터(PC)를 바꾸어 순차 흐름을 깨뜨립니다.

## 변형 과제

1. `python_bytecode.py`의 `sum_squares`를 리스트 컴프리헨션으로 바꾸고 명령 수를 비교하세요.
2. 작은 ISA에 `SUB`, `CALL`, `RET` 중 하나를 추가하세요.
3. C 코드의 `volatile`을 제거하고 `-O2` 어셈블리가 어떻게 달라지는지 확인하세요.
4. 16비트 명령어를 설계해 opcode 4비트, 주소 모드 3비트일 때 operand가 몇 비트인지 계산하세요.

## 자가점검

- [ ] “Python은 인터프리터 언어이므로 컴파일하지 않는다”가 왜 부정확한지 설명할 수 있다.
- [ ] 즉시 주소 지정이 빠르지만 큰 값을 담기 어려운 이유를 설명할 수 있다.
- [ ] 직접 주소 지정과 레지스터 간접 주소 지정의 차이를 코드 추적으로 보였다.
- [ ] 어셈블리 한 줄이 기계 코드 바이트와 대응됨을 확인했다.

---

[← 컴퓨터의 구성](../01-overview/README.md) · [데이터 표현 →](../03-data-representation/README.md)
