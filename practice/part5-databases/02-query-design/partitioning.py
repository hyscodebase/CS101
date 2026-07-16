"""Route records using range, list, and stable-hash partitioning rules."""

from __future__ import annotations

from dataclasses import dataclass
import hashlib
from collections import Counter


@dataclass(frozen=True)
class Event:
    event_id: int
    year: int
    region: str
    user_id: str


def range_partition(year: int) -> str:
    if year < 2010:
        return "archive"
    if year < 2020:
        return "2010s"
    return "2020s"


def list_partition(region: str) -> str:
    mapping = {"Seoul": "capital", "Incheon": "capital", "Busan": "south"}
    return mapping.get(region, "other")


def stable_shard(key: str, shard_count: int) -> int:
    digest = hashlib.sha256(key.encode("utf-8")).digest()
    return int.from_bytes(digest[:8], "big") % shard_count


def main() -> None:
    events = [
        Event(index, 2005 + index % 21, ("Seoul", "Busan", "Jeju")[index % 3], f"user-{index % 17}")
        for index in range(60)
    ]
    ranges = Counter(range_partition(event.year) for event in events)
    lists = Counter(list_partition(event.region) for event in events)
    shards = Counter(stable_shard(event.user_id, 4) for event in events)

    print("range partitions:", dict(sorted(ranges.items())))
    print("list partitions: ", dict(sorted(lists.items())))
    print("four shards:    ", dict(sorted(shards.items())))
    print("same key is stable:", stable_shard("user-7", 4), stable_shard("user-7", 4))
    assert sum(shards.values()) == len(events)
    assert stable_shard("user-7", 4) == stable_shard("user-7", 4)


if __name__ == "__main__":
    main()
