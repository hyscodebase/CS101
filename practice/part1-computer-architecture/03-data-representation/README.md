# 03. 0과 1로 데이터 표현하기

[컴퓨터 구조 실습 목록](../README.md) · [전자책](../../../book/01-computer-architecture.md)

## 개념

비트에는 스스로 의미가 없습니다. 같은 `11111111`도 부호 없는 255, 8비트 2의 보수의 -1, 혹은 파일의 한 바이트가 될 수 있습니다. 해석 규칙이 자료형입니다.

고정 폭 정수에서 음수는 보통 2의 보수로 표현합니다. 실수는 IEEE 754의 부호·지수·가수 필드를 사용하기 때문에 `0.1`처럼 이진수로 유한하게 끝나지 않는 값은 반올림됩니다. 문자는 Unicode 코드 포인트를 UTF-8·UTF-16·UTF-32 같은 규칙으로 바이트화합니다. 인코딩과 디코딩 규칙이 다르면 글자가 깨집니다.

## 학습 목표

- 2진수·10진수·16진수를 서로 변환한다.
- 고정 비트 폭의 2의 보수 범위와 오버플로를 계산한다.
- 64비트 부동소수점의 필드를 분리하고 오차 원인을 설명한다.
- 문자, 코드 포인트, 인코딩된 바이트를 구분한다.

## 실행법

```bash
python3 practice/part1-computer-architecture/03-data-representation/number_lab.py
python3 practice/part1-computer-architecture/03-data-representation/number_lab.py --bits 8 --value -42
python3 practice/part1-computer-architecture/03-data-representation/float_lab.py
python3 practice/part1-computer-architecture/03-data-representation/encoding_lab.py
```

## 관찰 포인트

- 8비트에서 127에 1을 더한 비트 패턴이 부호 있는 해석에서는 -128이 됩니다.
- `0.1 + 0.2`의 저장값과 `0.3`의 저장값은 매우 가깝지만 같지 않습니다.
- ASCII 문자는 UTF-8에서도 한 바이트이고, 한글·이모지는 여러 바이트입니다.
- UTF-16의 바이트열은 엔디안 표시에 따라 순서가 달라집니다.

## 변형 과제

1. 4비트와 16비트의 부호 있는 범위를 표로 출력하세요.
2. `math.isclose`의 `rel_tol`, `abs_tol`을 바꾸며 경계값을 찾으세요.
3. `encoding_lab.py`에 라틴 문자 `é`의 NFC/NFD 정규화 비교를 추가하세요.
4. 잘못된 바이트를 `errors="replace"`, `errors="ignore"`로 디코딩하고 데이터 손실을 비교하세요.

## 자가점검

- [ ] 8비트 `11111011`을 부호 없음과 2의 보수로 각각 해석할 수 있다.
- [ ] 정수 오버플로와 부동소수점 반올림 오차가 다른 현상임을 설명할 수 있다.
- [ ] Unicode와 UTF-8을 같은 말로 쓰면 안 되는 이유를 설명할 수 있다.
- [ ] “문자 수”와 “바이트 수”가 다를 수 있음을 실행으로 확인했다.

---

[← 명령어](../02-instructions/README.md) · [CPU →](../04-cpu/README.md)
