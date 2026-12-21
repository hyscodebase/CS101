# 07. 병렬성, GPU, CUDA 실행 모델

[컴퓨터 구조 실습 목록](../README.md) · [전자책](../../../book/01-computer-architecture.md)

## 개념

동시성은 여러 작업이 겹쳐 진행되는 구조이고, 병렬성은 같은 순간에 실제로 여러 계산이 수행되는 성질입니다. 한 코어에서도 작업을 번갈아 동시성을 만들 수 있지만, CPU 계산을 물리적으로 병렬화하려면 여러 코어 같은 실행 자원이 필요합니다.

CPU는 소수의 강한 코어와 큰 캐시로 한 작업의 지연 시간을 줄이는 데 강하고, GPU는 많은 연산 유닛과 높은 메모리 대역폭으로 비슷한 연산의 총 처리량을 높이는 데 강합니다. CUDA 커널은 그리드 안의 블록, 블록 안의 스레드로 실행됩니다. 실제 GPU에서는 워프 단위 실행, 메모리 결합 접근, 분기 발산, CPU↔GPU 복사 비용도 중요합니다.

## 학습 목표

- 동시성과 병렬성을 사례로 구분한다.
- SISD/SIMD/MIMD를 명령·데이터 스트림 관점에서 분류한다.
- CPU와 GPU 설계 목표의 차이를 지연 시간과 처리량으로 설명한다.
- CUDA의 grid, block, thread와 전역 인덱스를 계산한다.
- host/device 전송 비용 때문에 작은 작업이 느려질 수 있음을 설명한다.

## 실행법

GPU 없이 실행 가능한 실습입니다.

```bash
python3 practice/part1-computer-architecture/07-parallel-gpu/concurrency_parallelism.py
python3 practice/part1-computer-architecture/07-parallel-gpu/cuda_index_sim.py
python3 practice/part1-computer-architecture/07-parallel-gpu/vector_add_sim.py
```

NVIDIA GPU와 CUDA Toolkit이 있는 환경에서만 선택 실습을 합니다.

```bash
nvidia-smi
nvcc practice/part1-computer-architecture/07-parallel-gpu/vector_add.cu -o /tmp/cs101-vector-add
/tmp/cs101-vector-add
```

## 관찰 포인트

- I/O 대기 흉내는 스레드 동시성만으로도 시간이 줄어듭니다.
- CPU 계산은 Python GIL 때문에 스레드로 빨라지지 않을 수 있고, 프로세스는 생성 비용이 있습니다.
- `ceil(N / threads_per_block)`만큼 블록을 만들면 마지막 블록에 남는 스레드가 생깁니다.
- 커널에서 `if (index < N)` 경계 검사가 필요한 이유를 출력에서 확인합니다.
- GPU 계산이 빨라도 복사·실행 준비 비용을 합친 전체 시간이 더 클 수 있습니다.

## 변형 과제

1. I/O 작업 수와 대기 시간을 바꾸어 동시성의 효과를 그래프로 기록하세요.
2. 블록 크기를 4, 8, 32, 256으로 바꾸어 낭비 스레드 수를 비교하세요.
3. 벡터 덧셈 시뮬레이터에 고정 커널 시작 비용을 추가해 손익분기점을 찾으세요.
4. CUDA가 가능하면 연속 인덱스 대신 큰 stride로 접근하고 시간을 비교하세요.

## 자가점검

- [ ] 동시적이지만 병렬적이지 않은 실행 예를 들 수 있다.
- [ ] CPU보다 GPU가 모든 프로그램에서 빠르지 않은 이유를 말할 수 있다.
- [ ] CUDA 전역 인덱스 `blockIdx.x * blockDim.x + threadIdx.x`를 계산할 수 있다.
- [ ] 그리드/블록은 논리적 묶음이고 실제 하드웨어 스케줄링 단위와 완전히 같지 않음을 안다.
- [ ] 직렬 구간이 전체 가속 한계를 정한다는 Amdahl 법칙을 설명할 수 있다.

---

[← 저장장치](../06-storage/README.md) · [운영체제 실습 →](../../part2-operating-systems/README.md)
