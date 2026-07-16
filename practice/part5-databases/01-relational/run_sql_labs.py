"""Execute the SQL chapters in a disposable in-memory SQLite database."""

from __future__ import annotations

import sqlite3
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent


def execute_file(connection: sqlite3.Connection, relative_path: str) -> None:
    sql = (ROOT / relative_path).read_text(encoding="utf-8")
    connection.executescript(sql)


def main() -> None:
    connection = sqlite3.connect(":memory:")
    connection.execute("PRAGMA foreign_keys = ON")
    connection.row_factory = sqlite3.Row

    for script in (
        "01-relational/01-schema.sql",
        "01-relational/02-crud.sql",
        "01-relational/03-querying.sql",
        "02-query-design/04-indexes-views.sql",
        "02-query-design/05-joins.sql",
    ):
        execute_file(connection, script)

    counts = connection.execute(
        "SELECT (SELECT COUNT(*) FROM students), "
        "       (SELECT COUNT(*) FROM courses), "
        "       (SELECT COUNT(*) FROM enrollments)"
    ).fetchone()
    assert tuple(counts) == (5, 3, 6), tuple(counts)
    print(f"rows: students={counts[0]} courses={counts[1]} enrollments={counts[2]}")

    print("course summaries:")
    summaries = connection.execute(
        "SELECT course_title, learner_count, average_score "
        "FROM course_summary ORDER BY course_title"
    ).fetchall()
    for row in summaries:
        print(f"- {row['course_title']}: learners={row['learner_count']} avg={row['average_score']}")

    joined = connection.execute(
        "SELECT s.name, c.title, e.score "
        "FROM enrollments e "
        "JOIN students s ON s.student_id = e.student_id "
        "JOIN courses c ON c.course_id = e.course_id "
        "ORDER BY e.score DESC LIMIT 3"
    ).fetchall()
    print("top joined rows:")
    for row in joined:
        print(f"- {row['name']} / {row['title']} / {row['score']}")

    connection.close()


if __name__ == "__main__":
    main()
