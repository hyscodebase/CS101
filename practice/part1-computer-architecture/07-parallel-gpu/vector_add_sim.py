#!/usr/bin/env python3
"""CPU↔GPU 복사와 커널을 별도 단계로 보이는 CUDA 벡터 덧셈 모형."""

from __future__ import annotations

import math
import time


def time_call(function):
    start = time.perf_counter()
    result = function()
    return result, time.perf_counter() - start


def main() -> None:
    count = 120_000
    host_a = [float(index) for index in range(count)]
    host_b = [float(index * 2) for index in range(count)]
    threads_per_block = 256
    blocks = math.ceil(count / threads_per_block)

    # list 복사는 실제 PCIe 전송이 아니다. 단계와 고정/가변 비용을 분리하기 위한 모형이다.
    (device_a, device_b), h2d_time = time_call(lambda: (host_a.copy(), host_b.copy()))
    device_c, kernel_time = time_call(lambda: [left + right for left, right in zip(device_a, device_b)])
    host_c, d2h_time = time_call(device_c.copy)
    assert host_c[0] == 0.0 and host_c[-1] == 3.0 * (count - 1)

    transferred_bytes = count * 8 * 3  # 입력 2개 H2D + 출력 1개 D2H, float64 가정
    print(f"elements={count:,}, blocks={blocks}, threads/block={threads_per_block}")
    print(f"H2D(copy model) : {h2d_time:.6f}s")
    print(f"kernel(CPU model): {kernel_time:.6f}s")
    print(f"D2H(copy model) : {d2h_time:.6f}s")
    print(f"total            : {h2d_time + kernel_time + d2h_time:.6f}s")
    print(f"logical transfer : {transferred_bytes / 1_000_000:.2f} MB")
    print("실제 GPU에서는 복사 대역폭, 커널 시작 고정비, 점유율이 전체 손익분기점을 바꿉니다.")


if __name__ == "__main__":
    main()
