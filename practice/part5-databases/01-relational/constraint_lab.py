"""Observe constraints and transaction rollback instead of only reading about them."""

from __future__ import annotations

import sqlite3


def expect_integrity_error(connection: sqlite3.Connection, sql: str, parameters: tuple) -> None:
    try:
        connection.execute(sql, parameters)
    except sqlite3.IntegrityError as error:
        print(f"expected rejection: {error}")
    else:
        raise AssertionError(f"constraint should reject: {sql}")


def balances(connection: sqlite3.Connection) -> dict[int, int]:
    return dict(connection.execute("SELECT account_id, balance FROM accounts ORDER BY account_id"))


def transfer(connection: sqlite3.Connection, sender: int, receiver: int, amount: int) -> None:
    with connection:
        connection.execute(
            "UPDATE accounts SET balance = balance - ? WHERE account_id = ?",
            (amount, sender),
        )
        connection.execute(
            "UPDATE accounts SET balance = balance + ? WHERE account_id = ?",
            (amount, receiver),
        )


def main() -> None:
    connection = sqlite3.connect(":memory:")
    connection.execute("PRAGMA foreign_keys = ON")
    connection.executescript(
        """
        CREATE TABLE accounts (
            account_id INTEGER PRIMARY KEY,
            owner TEXT NOT NULL UNIQUE,
            balance INTEGER NOT NULL CHECK (balance >= 0)
        );
        CREATE TABLE ledger (
            entry_id INTEGER PRIMARY KEY,
            account_id INTEGER NOT NULL REFERENCES accounts(account_id),
            note TEXT NOT NULL
        );
        INSERT INTO accounts VALUES (1, 'Ada', 100), (2, 'Grace', 50);
        """
    )

    expect_integrity_error(connection, "INSERT INTO accounts VALUES (?, ?, ?)", (1, "Other", 10))
    expect_integrity_error(connection, "INSERT INTO accounts VALUES (?, ?, ?)", (3, None, 10))
    expect_integrity_error(connection, "INSERT INTO ledger VALUES (?, ?, ?)", (1, 999, "missing parent"))

    transfer(connection, 1, 2, 80)
    print("after valid transfer:", balances(connection))
    before_failure = balances(connection)
    try:
        transfer(connection, 1, 2, 50)
    except sqlite3.IntegrityError as error:
        print(f"failed transfer rolled back: {error}")
    else:
        raise AssertionError("negative balance should fail")

    after_failure = balances(connection)
    print("after rollback:", after_failure)
    assert before_failure == after_failure == {1: 20, 2: 130}
    connection.close()


if __name__ == "__main__":
    main()
