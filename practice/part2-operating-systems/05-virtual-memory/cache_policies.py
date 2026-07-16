"""직접 매핑 캐시에서 write-through와 write-back의 차이를 비교한다."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Line:
    tag: int
    value: int
    dirty: bool = False


class DirectMappedCache:
    def __init__(self, memory: dict[int, int], line_count: int, write_back: bool) -> None:
        self.memory = memory.copy()
        self.line_count = line_count
        self.write_back = write_back
        self.lines: dict[int, Line] = {}
        self.hits = 0
        self.misses = 0
        self.memory_writes = 0

    def _locate(self, address: int) -> tuple[int, int]:
        return address % self.line_count, address // self.line_count

    def _flush_line(self, index: int) -> None:
        line = self.lines.get(index)
        if line and line.dirty:
            old_address = line.tag * self.line_count + index
            self.memory[old_address] = line.value
            self.memory_writes += 1
            line.dirty = False

    def read(self, address: int) -> int:
        index, tag = self._locate(address)
        line = self.lines.get(index)
        if line and line.tag == tag:
            self.hits += 1
            return line.value
        self.misses += 1
        self._flush_line(index)
        self.lines[index] = Line(tag, self.memory[address])
        return self.lines[index].value

    def write(self, address: int, value: int) -> None:
        self.read(address)  # write-allocate
        index, _ = self._locate(address)
        self.lines[index].value = value
        if self.write_back:
            self.lines[index].dirty = True
        else:
            self.memory[address] = value
            self.memory_writes += 1

    def flush(self) -> None:
        for index in list(self.lines):
            self._flush_line(index)


def run(write_back: bool) -> None:
    cache = DirectMappedCache({address: address * 10 for address in range(8)}, line_count=2, write_back=write_back)
    print(f"  read 0 -> {cache.read(0)}")
    print(f"  read 0 -> {cache.read(0)}")  # 시간 지역성: hit
    cache.write(0, 90)
    print("  write 0 <- 90")
    cache.write(0, 99)
    print("  write 0 <- 99")
    after_writes = cache.memory[0]
    print(f"  backing memory[0] immediately after writes -> {after_writes}")
    print(f"  read 2 -> {cache.read(2)}")  # 주소 0과 같은 라인: dirty 축출 가능
    after_eviction = cache.memory[0]
    print(f"  read 0 -> {cache.read(0)}")
    cache.flush()
    policy = "write-back" if write_back else "write-through"
    print(
        f"{policy}: hits={cache.hits}, misses={cache.misses}, memory_writes={cache.memory_writes}, "
        f"after_writes={after_writes}, after_eviction={after_eviction}, after_flush={cache.memory[0]}"
    )


def main() -> None:
    run(write_back=False)
    run(write_back=True)


if __name__ == "__main__":
    main()
