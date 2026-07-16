"""A cache-aside read path with explicit invalidation after a database update."""

from __future__ import annotations

import sqlite3


class TopicRepository:
    def __init__(self, connection: sqlite3.Connection) -> None:
        self.connection = connection
        self.cache: dict[int, str] = {}
        self.hits = 0
        self.misses = 0

    def get(self, topic_id: int) -> str:
        if topic_id in self.cache:
            self.hits += 1
            return self.cache[topic_id]
        self.misses += 1
        row = self.connection.execute(
            "SELECT explanation FROM topics WHERE topic_id = ?", (topic_id,)
        ).fetchone()
        if row is None:
            raise KeyError(topic_id)
        self.cache[topic_id] = str(row[0])
        return str(row[0])

    def update(self, topic_id: int, explanation: str) -> None:
        with self.connection:
            self.connection.execute(
                "UPDATE topics SET explanation = ? WHERE topic_id = ?",
                (explanation, topic_id),
            )
        self.cache.pop(topic_id, None)  # Invalidate stale data after the source changes.


def main() -> None:
    connection = sqlite3.connect(":memory:")
    connection.execute("CREATE TABLE topics(topic_id INTEGER PRIMARY KEY, explanation TEXT NOT NULL)")
    connection.execute("INSERT INTO topics VALUES (1, 'A process is a running program')")
    repository = TopicRepository(connection)

    print("first read: ", repository.get(1))
    print("second read:", repository.get(1))
    repository.update(1, "A process is a program in execution with managed resources")
    print("after update:", repository.get(1))
    print(f"cache hits={repository.hits} misses={repository.misses}")
    assert (repository.hits, repository.misses) == (1, 2)
    connection.close()


if __name__ == "__main__":
    main()
