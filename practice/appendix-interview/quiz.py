"""Run repeatable, category-filtered CS interview speaking drills."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import random
from typing import Any


QUESTIONS_PATH = Path(__file__).with_name("questions.json")


def load_questions() -> list[dict[str, Any]]:
    questions = json.loads(QUESTIONS_PATH.read_text(encoding="utf-8"))
    ids = [item["id"] for item in questions]
    if ids != list(range(1, 51)):
        raise ValueError("questions.json must contain IDs 1 through 50 exactly once")
    return questions


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--count", type=int, default=5, help="number of questions")
    parser.add_argument("--seed", type=int, help="repeatable shuffle seed")
    parser.add_argument("--category", help="only one category")
    parser.add_argument("--reveal", action="store_true", help="show answer cues")
    parser.add_argument("--non-interactive", action="store_true", help="do not wait for Enter")
    parser.add_argument("--list-categories", action="store_true")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    questions = load_questions()
    categories = sorted({item["category"] for item in questions})
    if args.list_categories:
        print("\n".join(categories))
        return

    if args.category:
        if args.category not in categories:
            raise SystemExit(f"unknown category {args.category!r}; choose from {', '.join(categories)}")
        questions = [item for item in questions if item["category"] == args.category]

    if args.count < 1:
        raise SystemExit("--count must be at least 1")
    random.Random(args.seed).shuffle(questions)
    selected = questions[: min(args.count, len(questions))]

    for position, item in enumerate(selected, start=1):
        print(f"\n[{position}/{len(selected)}] Q{item['id']} ({item['category']})")
        print(item["question"])
        if not args.non_interactive:
            input("60초 답변 후 Enter를 누르세요... ")
        if args.reveal:
            print("핵심 단서:", " / ".join(item["cues"]))


if __name__ == "__main__":
    main()
