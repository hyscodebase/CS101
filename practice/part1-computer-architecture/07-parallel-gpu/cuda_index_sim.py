#!/usr/bin/env python3
"""GPU 없이 CUDA 1차원 grid-block-thread 인덱스를 계산한다."""

from __future__ import annotations

import argparse
import math


def main() -> None:
    parser = argparse.ArgumentParser(description="CUDA 전역 인덱스 시뮬레이터")
    parser.add_argument("--elements", type=int, default=10)
    parser.add_argument("--threads-per-block", type=int, default=4)
    args = parser.parse_args()
    if args.elements < 0 or args.threads_per_block <= 0:
        parser.error("elements는 0 이상, threads-per-block은 양수여야 합니다")

    blocks = math.ceil(args.elements / args.threads_per_block)
    launched = blocks * args.threads_per_block
    print(
        f"N={args.elements}, blockDim.x={args.threads_per_block}, "
        f"gridDim.x={blocks}, launched_threads={launched}"
    )
    for block_index in range(blocks):
        for thread_index in range(args.threads_per_block):
            global_index = block_index * args.threads_per_block + thread_index
            active = global_index < args.elements
            print(
                f"blockIdx.x={block_index:>2}, threadIdx.x={thread_index:>2} "
                f"-> global={global_index:>2} {'WORK' if active else 'SKIP (경계 밖)'}"
            )
    print(f"unused threads in final block={launched - args.elements}")


if __name__ == "__main__":
    main()
