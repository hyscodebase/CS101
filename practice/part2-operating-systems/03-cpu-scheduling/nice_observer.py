"""현재 프로세스의 우선순위 단서를 읽기만 하고 변경하지 않는다."""

from __future__ import annotations

import os
import platform


def main() -> None:
    print(f"platform={platform.system()} release={platform.release()}")
    print(f"pid={os.getpid()} cpu_count={os.cpu_count()}")

    if hasattr(os, "getpriority"):
        nice = os.getpriority(os.PRIO_PROCESS, 0)
        print(f"nice={nice} (larger usually means more willingness to yield CPU)")
    else:
        print("os.getpriority is unavailable on this platform")

    if hasattr(os, "sched_getscheduler"):
        policy = os.sched_getscheduler(0)
        names = {
            getattr(os, "SCHED_OTHER", -1): "SCHED_OTHER",
            getattr(os, "SCHED_FIFO", -2): "SCHED_FIFO",
            getattr(os, "SCHED_RR", -3): "SCHED_RR",
            getattr(os, "SCHED_BATCH", -4): "SCHED_BATCH",
            getattr(os, "SCHED_IDLE", -5): "SCHED_IDLE",
        }
        print(f"scheduler policy={names.get(policy, policy)}")
    else:
        print("scheduler policy API is unavailable (common outside Linux)")

    print("read-only observation complete; no priority was changed")


if __name__ == "__main__":
    main()
