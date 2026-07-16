"""A tiny in-memory document collection for comparing data models.

This is a teaching model, not a database: it has no persistence, concurrency,
query optimizer, or full MongoDB query language.
"""

from __future__ import annotations

from copy import deepcopy
from typing import Any, Iterable


class Collection:
    def __init__(self) -> None:
        self._documents: list[dict[str, Any]] = []
        self._next_id = 1

    def insert_one(self, document: dict[str, Any]) -> int:
        stored = deepcopy(document)
        stored.setdefault("_id", self._next_id)
        self._next_id = max(self._next_id, int(stored["_id"]) + 1)
        self._documents.append(stored)
        return int(stored["_id"])

    def insert_many(self, documents: Iterable[dict[str, Any]]) -> list[int]:
        return [self.insert_one(document) for document in documents]

    @staticmethod
    def _matches(document: dict[str, Any], query: dict[str, Any]) -> bool:
        for field, expected in query.items():
            actual = document.get(field)
            if isinstance(expected, dict) and "$gte" in expected:
                if actual is None or actual < expected["$gte"]:
                    return False
            elif actual != expected:
                return False
        return True

    def find(self, query: dict[str, Any] | None = None) -> list[dict[str, Any]]:
        query = query or {}
        return [deepcopy(doc) for doc in self._documents if self._matches(doc, query)]

    def update_many(self, query: dict[str, Any], changes: dict[str, Any]) -> int:
        count = 0
        for document in self._documents:
            if self._matches(document, query):
                document.update(deepcopy(changes))
                count += 1
        return count

    def delete_one(self, query: dict[str, Any]) -> int:
        for index, document in enumerate(self._documents):
            if self._matches(document, query):
                del self._documents[index]
                return 1
        return 0


def main() -> None:
    learners = Collection()
    learners.insert_many(
        [
            {"name": "Ada", "age": 22, "skills": ["C", "SQL"], "profile": {"city": "Seoul"}},
            {"name": "Grace", "age": 27, "skills": ["Python", "Network"]},
            {"name": "Linus", "age": 21, "skills": ["C", "OS"]},
        ]
    )
    older = sorted(learners.find({"age": {"$gte": 22}}), key=lambda doc: doc["age"], reverse=True)[:2]
    print("find age >= 22, sort descending, limit 2:", [(doc["name"], doc["age"]) for doc in older])

    updated = learners.update_many({"age": 21}, {"level": "beginner"})
    deleted = learners.delete_one({"name": "Grace"})
    print("updated:", updated, "deleted:", deleted)
    print("remaining documents:", learners.find())
    assert updated == 1 and deleted == 1 and len(learners.find()) == 2


if __name__ == "__main__":
    main()
