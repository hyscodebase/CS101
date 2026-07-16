"""Compare SQLite's plan before and after creating an index."""

from __future__ import annotations

import sqlite3


def plan_text(connection: sqlite3.Connection) -> str:
    rows = connection.execute(
        "EXPLAIN QUERY PLAN SELECT payload FROM events WHERE topic_id = ?",
        (37,),
    ).fetchall()
    return " | ".join(str(row[3]) for row in rows)


def main() -> None:
    connection = sqlite3.connect(":memory:")
    connection.execute(
        "CREATE TABLE events (event_id INTEGER PRIMARY KEY, topic_id INTEGER, payload TEXT)"
    )
    connection.executemany(
        "INSERT INTO events(event_id, topic_id, payload) VALUES (?, ?, ?)",
        ((event_id, event_id % 100, f"event-{event_id}") for event_id in range(20_000)),
    )

    before = plan_text(connection)
    connection.execute("CREATE INDEX idx_events_topic ON events(topic_id)")
    after = plan_text(connection)
    count = connection.execute("SELECT COUNT(*) FROM events WHERE topic_id = 37").fetchone()[0]

    print("before index:", before)
    print("after index: ", after)
    print("matching rows:", count)
    assert "SCAN" in before.upper()
    assert "INDEX" in after.upper() or "SEARCH" in after.upper()
    assert count == 200
    connection.close()


if __name__ == "__main__":
    main()
