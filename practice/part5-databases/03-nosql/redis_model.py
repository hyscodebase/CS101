"""Model a small subset of Redis string, list, and hash operations."""

from __future__ import annotations

from collections import deque
from typing import Any


class RedisModel:
    def __init__(self) -> None:
        self.data: dict[str, Any] = {}

    def set(self, key: str, value: str) -> None:
        self.data[key] = value

    def setnx(self, key: str, value: str) -> bool:
        if key in self.data:
            return False
        self.data[key] = value
        return True

    def get(self, key: str) -> str | None:
        value = self.data.get(key)
        return value if isinstance(value, str) else None

    def mget(self, *keys: str) -> list[str | None]:
        return [self.get(key) for key in keys]

    def delete(self, *keys: str) -> int:
        count = 0
        for key in keys:
            count += int(self.data.pop(key, None) is not None)
        return count

    def _list(self, key: str) -> deque[str]:
        value = self.data.setdefault(key, deque())
        if not isinstance(value, deque):
            raise TypeError("WRONGTYPE")
        return value

    def lpush(self, key: str, value: str) -> int:
        values = self._list(key)
        values.appendleft(value)
        return len(values)

    def rpush(self, key: str, value: str) -> int:
        values = self._list(key)
        values.append(value)
        return len(values)

    def lrange(self, key: str, start: int, end: int) -> list[str]:
        values = list(self._list(key))
        if end == -1:
            end = len(values) - 1
        return values[start : end + 1]

    def hset(self, key: str, field: str, value: str, *, only_if_missing: bool = False) -> bool:
        mapping = self.data.setdefault(key, {})
        if not isinstance(mapping, dict):
            raise TypeError("WRONGTYPE")
        if only_if_missing and field in mapping:
            return False
        is_new = field not in mapping
        mapping[field] = value
        return is_new

    def hgetall(self, key: str) -> dict[str, str]:
        mapping = self.data.get(key, {})
        if not isinstance(mapping, dict):
            raise TypeError("WRONGTYPE")
        return dict(mapping)


def main() -> None:
    redis = RedisModel()
    redis.set("course", "CS101")
    print("SETNX existing/new:", redis.setnx("course", "other"), redis.setnx("week", "1"))
    print("MGET:", redis.mget("course", "week", "missing"))

    redis.lpush("steps", "two")
    redis.lpush("steps", "one")
    redis.rpush("steps", "three")
    print("LRANGE 0 -1:", redis.lrange("steps", 0, -1))

    redis.hset("learner:1", "name", "Ada")
    redis.hset("learner:1", "level", "beginner")
    changed = redis.hset("learner:1", "name", "Other", only_if_missing=True)
    print("HSETNX changed existing field:", changed)
    print("HGETALL:", redis.hgetall("learner:1"))
    assert redis.lrange("steps", 0, -1) == ["one", "two", "three"]
    assert redis.hgetall("learner:1")["name"] == "Ada"


if __name__ == "__main__":
    main()
