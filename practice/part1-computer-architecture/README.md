# Part 1. 컴퓨터 구조 실습

[코스 지도](../../README.md) · [컴퓨터 구조 전자책](../../book/01-computer-architecture.md)

프로그램이 **데이터와 명령어**로 바뀌고, CPU·메모리·저장장치·GPU를 거쳐 실행되는 과정을 손으로 확인하는 입문 코스입니다. 모든 필수 예제는 Python 3 표준 라이브러리만 사용합니다. C/CUDA 예제는 해당 도구가 설치된 경우에만 선택적으로 실행하세요.

## 권장 학습 순서

| 순서 | 섹션 | 핵심 질문 | 대표 실습 |
|---:|---|---|---|
| 1 | [컴퓨터의 구성](01-overview/README.md) | 컴퓨터의 네 부품은 어떻게 협력할까? | 버스와 병목 시뮬레이션 |
| 2 | [명령어](02-instructions/README.md) | 소스 코드는 CPU가 실행할 형태로 어떻게 바뀔까? | Python 바이트코드, 작은 ISA |
| 3 | [데이터 표현](03-data-representation/README.md) | 같은 비트가 왜 수·실수·문자가 될까? | 2의 보수, IEEE 754, UTF-8 |
| 4 | [CPU](04-cpu/README.md) | CPU는 명령어를 어떤 순서와 속도로 처리할까? | 레지스터 CPU, 파이프라인, 비순차 실행 |
| 5 | [메모리와 캐시](05-memory-cache/README.md) | 빠르고 작은 저장장치를 어떻게 활용할까? | 엔디안, 주소 변환, 캐시 |
| 6 | [저장장치](06-storage/README.md) | 느리고 고장 날 수 있는 디스크를 어떻게 다룰까? | RAID, 디스크 스케줄링 |
| 7 | [GPU](07-parallel-gpu/README.md) | 동시성·병렬성·GPU는 무엇이 다를까? | 프로세스 병렬성, CUDA 인덱스 |

한 섹션은 보통 60–90분입니다. 먼저 README의 예측 질문에 답하고, 코드를 실행한 뒤 결과를 설명해 보세요. 출력 숫자는 컴퓨터와 운영체제에 따라 달라질 수 있습니다.

## 빠른 시작

저장소 루트에서 실행합니다.

```bash
python3 practice/part1-computer-architecture/01-overview/component_bus.py
python3 practice/part1-computer-architecture/02-instructions/tiny_isa.py
python3 practice/part1-computer-architecture/03-data-representation/number_lab.py
```

전체 Python 예제를 한 번씩 검사하려면 다음 명령을 사용합니다.

```bash
find practice/part1-computer-architecture -name '*.py' -print0 \
  | sort -z \
  | xargs -0 -n1 python3
```

일부 성능 실습은 짧은 벤치마크를 수행합니다. 절대 시간보다 같은 실행 안의 상대 차이를 보세요.

## 실습 지도

| 파일 | 배우는 내용 |
|---|---|
| [`component_bus.py`](01-overview/component_bus.py) | CPU·메모리·I/O, 주소/데이터/제어 버스와 병목 |
| [`python_bytecode.py`](02-instructions/python_bytecode.py) | 고급 언어와 바이트코드, 컴파일·인터프리트의 연속성 |
| [`tiny_isa.py`](02-instructions/tiny_isa.py) | opcode, operand, 즉시/직접/간접/레지스터 주소 지정 |
| [`compile_observe.c`](02-instructions/compile_observe.c) | C 소스가 어셈블리·기계 코드로 변환되는 과정 |
| [`number_lab.py`](03-data-representation/number_lab.py) | 진법 변환, 고정 폭, 2의 보수, 오버플로 |
| [`float_lab.py`](03-data-representation/float_lab.py) | IEEE 754 비트, 반올림 오차, 안전한 비교 |
| [`encoding_lab.py`](03-data-representation/encoding_lab.py) | ASCII, Unicode 코드 포인트, UTF-8/16/32 |
| [`cpu_simulator.py`](04-cpu/cpu_simulator.py) | ALU·제어장치·레지스터, 명령어 사이클, 인터럽트 |
| [`pipeline_simulator.py`](04-cpu/pipeline_simulator.py) | 파이프라인 단계와 데이터·제어·구조적 위험 |
| [`ooo_scheduler.py`](04-cpu/ooo_scheduler.py) | 의존 그래프와 비순차 실행, 순차적 완료 |
| [`multicore_benchmark.py`](04-cpu/multicore_benchmark.py) | 코어 수, 하드웨어/소프트웨어 스레드, 병렬 비용 |
| [`endian_lab.py`](05-memory-cache/endian_lab.py) | 리틀/빅 엔디안과 네트워크 바이트 순서 |
| [`address_translation.py`](05-memory-cache/address_translation.py) | 논리/물리 주소, 베이스·한계 레지스터, MMU |
| [`cache_simulator.py`](05-memory-cache/cache_simulator.py) | 캐시 라인, 히트율, 시간·공간 지역성 |
| [`locality_benchmark.py`](05-memory-cache/locality_benchmark.py) | 순차/보폭 접근의 차이와 측정 주의점 |
| [`storage_latency.py`](06-storage/storage_latency.py) | HDD 지연 요소, 플래시 읽기/쓰기/삭제 단위 |
| [`raid_lab.py`](06-storage/raid_lab.py) | RAID 0/1/4/5/6의 용량·내고장성·XOR 복구 |
| [`disk_scheduling.py`](06-storage/disk_scheduling.py) | FCFS, SSTF, SCAN, C-SCAN, LOOK, C-LOOK |
| [`concurrency_parallelism.py`](07-parallel-gpu/concurrency_parallelism.py) | 동시성/병렬성, 스레드/프로세스, Amdahl 법칙 |
| [`cuda_index_sim.py`](07-parallel-gpu/cuda_index_sim.py) | grid-block-thread 계층과 전역 인덱스 |
| [`vector_add_sim.py`](07-parallel-gpu/vector_add_sim.py) | host/device 복사와 커널 실행 비용 모델 |
| [`vector_add.cu`](07-parallel-gpu/vector_add.cu) | 실제 CUDA 벡터 덧셈(선택) |

## 원본 PDF 25개 주제 커버리지

`tmp/pdfs/catalog.tsv`의 Part 1 항목(006–030)을 기준으로 만들었습니다. 원문을 재배포하거나 길게 옮기지 않고, 각 주제를 독창적인 설명과 관찰 가능한 예제로 다시 구성했습니다.

| ID | 원본 주제 | 실습/전자책 연결 |
|---:|---|---|
| 006 | 컴퓨터 구조 거시적으로 보기 | 01 개관, 전자책 1장 |
| 007 | 소스 코드에서 명령어로 | 02 [`python_bytecode.py`](02-instructions/python_bytecode.py), 전자책 2장 |
| 008 | 컴파일·명령어 관찰 | 02 [`compile_observe.c`](02-instructions/compile_observe.c) |
| 009 | 명령어의 구조 | 02 [`tiny_isa.py`](02-instructions/tiny_isa.py) |
| 010 | 주소 지정 | 02 [`tiny_isa.py`](02-instructions/tiny_isa.py)의 5가지 모드 |
| 011 | 이진수와 2의 보수 | 03 [`number_lab.py`](03-data-representation/number_lab.py) |
| 012 | 부동 소수점 | 03 [`float_lab.py`](03-data-representation/float_lab.py) |
| 013 | 문자 인코딩과 디코딩 | 03 [`encoding_lab.py`](03-data-representation/encoding_lab.py) |
| 014 | CPU 구성 요소 | 04 [`cpu_simulator.py`](04-cpu/cpu_simulator.py) |
| 015 | 레지스터 관찰 | 02 바이트코드/C 관찰, 04 레지스터 추적 |
| 016 | 명령어 사이클과 인터럽트 | 04 [`cpu_simulator.py`](04-cpu/cpu_simulator.py) |
| 017 | 멀티 코어와 멀티 프로세서 | 04 [`multicore_benchmark.py`](04-cpu/multicore_benchmark.py) |
| 018 | 파이프라이닝 | 04 [`pipeline_simulator.py`](04-cpu/pipeline_simulator.py) |
| 019 | 비순차적 명령어 처리 | 04 [`ooo_scheduler.py`](04-cpu/ooo_scheduler.py) |
| 020 | RAM과 ROM | 05 README, 전자책 5장 |
| 021 | 리틀/빅 엔디안 | 05 [`endian_lab.py`](05-memory-cache/endian_lab.py) |
| 022 | 논리/물리 주소 | 05 [`address_translation.py`](05-memory-cache/address_translation.py) |
| 023 | 저장장치 계층과 캐시 | 05 [`cache_simulator.py`](05-memory-cache/cache_simulator.py) |
| 024 | 캐시 친화적 코드 | 05 [`locality_benchmark.py`](05-memory-cache/locality_benchmark.py) |
| 025 | HDD와 플래시 메모리 | 06 [`storage_latency.py`](06-storage/storage_latency.py) |
| 026 | RAID | 06 [`raid_lab.py`](06-storage/raid_lab.py) |
| 027 | 디스크 스케줄링 | 06 [`disk_scheduling.py`](06-storage/disk_scheduling.py) |
| 028 | 병렬성과 동시성 | 07 [`concurrency_parallelism.py`](07-parallel-gpu/concurrency_parallelism.py) |
| 029 | GPU 구조 | 07 README, [`vector_add_sim.py`](07-parallel-gpu/vector_add_sim.py) |
| 030 | CUDA GPU 프로그래밍 | 07 [`cuda_index_sim.py`](07-parallel-gpu/cuda_index_sim.py), [`vector_add.cu`](07-parallel-gpu/vector_add.cu) |

## 학습 기록법

각 실습마다 아래 네 줄을 자신의 노트에 남기면 “실행했다”가 “이해했다”로 바뀝니다.

1. 실행 전 예상: 어떤 값이 나올까?
2. 실제 관찰: 예상과 무엇이 달랐나?
3. 원인 설명: 어떤 하드웨어 개념이 결과를 만들었나?
4. 한 가지 변형: 입력·크기·정책을 어떻게 바꿨나?

정답 숫자를 외우기보다 **왜 그런 방향의 차이가 생기는지** 말할 수 있는지를 기준으로 자가 평가하세요.
