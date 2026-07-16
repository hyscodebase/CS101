"""같은 커널 위에서 서로 다른 자원 보기를 갖는 컨테이너 모형."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class ContainerView:
    name: str
    host_kernel: str
    visible_pids: list[int]
    files: dict[str, str]
    cpu_quota: float
    memory_limit_mb: int

    def describe(self) -> None:
        print(f"[{self.name}] kernel={self.host_kernel}")
        print(f" pids={self.visible_pids} files={sorted(self.files)}")
        print(f" limits: cpu={self.cpu_quota}, memory={self.memory_limit_mb} MiB")


def main() -> None:
    kernel = "shared-host-kernel"
    container_a = ContainerView("api", kernel, [1, 7], {"/app/api.py": "..."}, 0.5, 128)
    container_b = ContainerView("worker", kernel, [1, 3], {"/app/worker.py": "..."}, 1.0, 256)
    container_a.describe()
    container_b.describe()
    print(f"same kernel object/value: {container_a.host_kernel is container_b.host_kernel}")
    print("different PID/file views model namespaces; limits model resource control")
    print("this is a teaching model, not a security sandbox")


if __name__ == "__main__":
    main()
