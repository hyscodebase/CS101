"""빠르고 비파괴적인 Part 2 Python 예제 일괄 검사기."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent
EXAMPLES = [
    "01-os-and-system-calls/environment_report.py",
    "01-os-and-system-calls/fd_roundtrip.py",
    "01-os-and-system-calls/syscall_observer.py",
    "02-processes-and-threads/process_tree.py",
    "02-processes-and-threads/process_lifecycle.py",
    "02-processes-and-threads/threads_vs_processes.py",
    "03-cpu-scheduling/scheduling_simulator.py",
    "03-cpu-scheduling/queue_state_simulator.py",
    "03-cpu-scheduling/nice_observer.py",
    "04-synchronization/race_and_lock.py",
    "04-synchronization/producer_consumer.py",
    "04-synchronization/semaphore_pool.py",
    "04-synchronization/condition_monitor.py",
    "04-synchronization/deadlock_lab.py",
    "05-virtual-memory/address_translation.py",
    "05-virtual-memory/demand_paging.py",
    "05-virtual-memory/page_replacement.py",
    "05-virtual-memory/page_fault_observer.py",
    "05-virtual-memory/cow_model.py",
    "05-virtual-memory/cache_policies.py",
    "06-file-systems/metadata_walk.py",
    "06-file-systems/allocation_models.py",
    "06-file-systems/tiny_filesystem.py",
    "06-file-systems/storage_dry_run.py",
    "07-containers/container_model.py",
    "07-containers/image_layers.py",
    "07-containers/docker_dry_run.py",
]


def main() -> int:
    failures: list[str] = []
    for relative in EXAMPLES:
        command = [sys.executable, str(ROOT / relative)]
        result = subprocess.run(
            command,
            cwd=ROOT,
            capture_output=True,
            text=True,
            timeout=20,
            check=False,
        )
        status = "PASS" if result.returncode == 0 else "FAIL"
        print(f"[{status}] {relative}")
        if result.returncode != 0:
            failures.append(relative)
            print(result.stderr.rstrip())
    print(f"\n{len(EXAMPLES) - len(failures)}/{len(EXAMPLES)} examples passed")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
