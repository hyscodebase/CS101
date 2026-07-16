#!/usr/bin/env python3
"""Evaluate the CS101 learning repository without third-party packages.

Fast mode checks structure, source coverage, links, syntax, buildability, and
publication safety. ``--full`` also executes the complete Python lab suites,
the C system-programming suite, SQL labs, and the interview quiz smoke test.
"""

from __future__ import annotations

import argparse
import ast
from dataclasses import asdict, dataclass
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import time
from typing import Iterable, Literal


ROOT = Path(__file__).resolve().parent.parent
Status = Literal["PASS", "WARN", "FAIL"]


@dataclass
class Check:
    name: str
    status: Status
    detail: str
    seconds: float = 0.0


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true", help="execute all safe lab suites")
    parser.add_argument("--json-out", type=Path, help="write a machine-readable report")
    return parser.parse_args()


def project_files(suffix: str) -> list[Path]:
    ignored = {".git", "tmp", "build", "__pycache__", ".venv"}
    return sorted(
        path
        for path in ROOT.rglob(f"*{suffix}")
        if not any(part in ignored or part.endswith(".dSYM") for part in path.parts)
    )


def check_required_structure() -> Check:
    required = [
        ".codex/config.toml",
        "AGENTS.md",
        "GOAL.md",
        "PROJECT_AUDIT.md",
        "README.md",
        "book/00-learning-guide.md",
        "book/01-computer-architecture.md",
        "book/02-operating-systems.md",
        "book/03-network.md",
        "book/04-system-programming.md",
        "book/05-databases.md",
        "book/06-interview-workbook.md",
        "practice/part1-computer-architecture/README.md",
        "practice/part2-operating-systems/README.md",
        "practice/part3-network/README.md",
        "practice/part4-system-programming/README.md",
        "practice/part5-databases/README.md",
        "practice/appendix-interview/README.md",
    ]
    missing = [relative for relative in required if not (ROOT / relative).exists()]
    if missing:
        return Check("required structure", "FAIL", "missing: " + ", ".join(missing))

    config = (ROOT / ".codex/config.toml").read_text(encoding="utf-8")
    if not re.search(r"(?m)^goals\s*=\s*true\s*$", config):
        return Check("required structure", "FAIL", ".codex/config.toml does not enable goals")
    return Check("required structure", "PASS", f"{len(required)} required files present; goals enabled")


def check_inventory() -> tuple[Check, dict[str, int]]:
    inventory = {
        "markdown": len(project_files(".md")),
        "python": len(project_files(".py")),
        "c": len(project_files(".c")),
        "sql": len(project_files(".sql")),
        "section_readmes": len(list((ROOT / "practice").glob("part*/**/README.md"))),
    }
    minimums = {"markdown": 30, "python": 80, "c": 21, "sql": 5, "section_readmes": 20}
    short = [f"{key}={inventory[key]}<{minimum}" for key, minimum in minimums.items() if inventory[key] < minimum]
    detail = ", ".join(f"{key}={value}" for key, value in inventory.items())
    return Check("learning material inventory", "FAIL" if short else "PASS", detail if not short else "; ".join(short)), inventory


def check_source_catalog() -> Check:
    pdfs = [path for path in ROOT.rglob("*.pdf") if "tmp" not in path.parts]
    catalog = ROOT / "tmp/pdfs/catalog.tsv"
    if not pdfs and not catalog.exists():
        return Check("local source catalog", "WARN", "source PDFs are intentionally absent from this checkout")
    if len(pdfs) != 129:
        return Check("local source catalog", "FAIL", f"expected 129 local PDFs, found {len(pdfs)}")
    if not catalog.exists():
        return Check("local source catalog", "WARN", "129 PDFs present; temporary extracted catalog is absent")

    rows = catalog.read_text(encoding="utf-8").splitlines()
    if len(rows) != 130:
        return Check("local source catalog", "FAIL", f"catalog should have header + 129 rows, found {len(rows)} lines")
    empty_pages = 0
    pages = 0
    for row in rows[1:]:
        fields = row.split("\t")
        if len(fields) != 6:
            return Check("local source catalog", "FAIL", f"malformed catalog row: {row[:80]}")
        pages += int(fields[2])
        empty_pages += int(fields[4])
    status: Status = "PASS" if empty_pages == 0 else "WARN"
    return Check("local source catalog", status, f"129/129 PDFs indexed, pages={pages}, empty_pages={empty_pages}")


def check_topic_coverage() -> Check:
    coverage = [
        ("practice/part1-computer-architecture/README.md", range(6, 31)),
        ("practice/part2-operating-systems/README.md", range(31, 59)),
        ("practice/part3-network/README.md", range(59, 93)),
        ("practice/part4-system-programming/README.md", range(93, 113)),
        ("practice/part5-databases/README.md", range(113, 130)),
    ]
    missing: list[str] = []
    for relative, identifiers in coverage:
        text = (ROOT / relative).read_text(encoding="utf-8")
        for identifier in identifiers:
            if re.search(rf"\|\s*{identifier:03d}\s*\|", text) is None:
                missing.append(f"{identifier:03d}")

    questions_path = ROOT / "practice/appendix-interview/questions.json"
    try:
        questions = json.loads(questions_path.read_text(encoding="utf-8"))
        question_ids = [item["id"] for item in questions]
    except (OSError, json.JSONDecodeError, KeyError, TypeError) as error:
        return Check("source topic coverage", "FAIL", f"invalid interview questions: {error}")
    if question_ids != list(range(1, 51)):
        missing.append("interview-1..50")

    if missing:
        return Check("source topic coverage", "FAIL", "missing IDs: " + ", ".join(missing))
    return Check("source topic coverage", "PASS", "PDF IDs 006-129 and interview questions 1-50 mapped")


LINK_PATTERN = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")


def check_markdown_links() -> Check:
    broken: list[str] = []
    inspected = 0
    for markdown in project_files(".md"):
        text = markdown.read_text(encoding="utf-8")
        for raw_target in LINK_PATTERN.findall(text):
            target = raw_target.strip().strip("<>")
            if not target or target.startswith(("#", "http://", "https://", "mailto:")):
                continue
            target = target.split("#", 1)[0]
            if not target:
                continue
            inspected += 1
            resolved = (markdown.parent / target).resolve()
            try:
                resolved.relative_to(ROOT.resolve())
            except ValueError:
                broken.append(f"{markdown.relative_to(ROOT)} -> outside root: {target}")
                continue
            if not resolved.exists():
                broken.append(f"{markdown.relative_to(ROOT)} -> {target}")
    if broken:
        preview = "; ".join(broken[:8])
        suffix = f" (+{len(broken) - 8} more)" if len(broken) > 8 else ""
        return Check("Markdown local links", "FAIL", preview + suffix)
    return Check("Markdown local links", "PASS", f"{inspected} local links resolve")


def check_python_syntax() -> Check:
    failures: list[str] = []
    files = project_files(".py")
    for path in files:
        try:
            source = path.read_text(encoding="utf-8")
            compile(source, str(path), "exec")
        except (OSError, SyntaxError, UnicodeError) as error:
            failures.append(f"{path.relative_to(ROOT)}: {error}")
    if failures:
        return Check("Python syntax", "FAIL", "; ".join(failures[:6]))
    return Check("Python syntax", "PASS", f"{len(files)} files compile")


def compile_c_sources(run_non_part4: bool) -> Check:
    compiler = shutil.which("cc") or shutil.which("gcc") or shutil.which("clang")
    if compiler is None:
        return Check("C build", "WARN", "no C compiler available")
    sources = project_files(".c")
    failures: list[str] = []
    executed = 0
    started = time.monotonic()
    with tempfile.TemporaryDirectory(prefix="cs101-c-") as directory:
        for index, source in enumerate(sources):
            output = Path(directory) / f"program-{index}"
            command = [
                compiler,
                "-D_DARWIN_C_SOURCE",
                "-std=c11",
                "-Wall",
                "-Wextra",
                "-Wpedantic",
                "-pthread",
                str(source),
                "-o",
                str(output),
            ]
            result = subprocess.run(command, capture_output=True, text=True, timeout=30, check=False)
            if result.returncode != 0:
                failures.append(f"{source.relative_to(ROOT)} build: {(result.stderr or result.stdout)[-500:]}")
                continue
            if run_non_part4 and "part4-system-programming" not in source.parts:
                result = subprocess.run([str(output)], cwd=ROOT, capture_output=True, text=True, timeout=30, check=False)
                executed += 1
                if result.returncode != 0:
                    failures.append(f"{source.relative_to(ROOT)} run: {(result.stderr or result.stdout)[-500:]}")
    seconds = time.monotonic() - started
    if failures:
        return Check("C build", "FAIL", "; ".join(failures[:5]), seconds)
    detail = f"{len(sources)} files built with warnings enabled"
    if run_non_part4:
        detail += f"; {executed} non-Part4 programs executed"
    return Check("C build", "PASS", detail, seconds)


def check_network_safety() -> Check:
    violations: list[str] = []
    for path in [*project_files(".py"), *project_files(".c"), *project_files(".conf")]:
        text = path.read_text(encoding="utf-8", errors="replace")
        if path.suffix == ".py":
            try:
                tree = ast.parse(text, filename=str(path))
            except SyntaxError:
                continue
            for node in ast.walk(tree):
                if not isinstance(node, ast.Call) or not isinstance(node.func, ast.Attribute):
                    continue
                if node.func.attr != "bind" or not node.args:
                    continue
                address = node.args[0]
                if isinstance(address, (ast.Tuple, ast.List)) and address.elts:
                    host = address.elts[0]
                    if isinstance(host, ast.Constant) and isinstance(host.value, str):
                        if host.value not in {"127.0.0.1", "localhost", "::1"}:
                            violations.append(f"{path.relative_to(ROOT)} binds to {host.value!r}")
        elif path.suffix == ".c" and "INADDR_ANY" in text:
            violations.append(f"{path.relative_to(ROOT)} uses INADDR_ANY")
        elif path.suffix == ".conf":
            for match in re.finditer(r"(?m)^\s*listen\s+([^;\s]+)", text):
                endpoint = match.group(1)
                if endpoint.isdigit() or endpoint.startswith(("0.0.0.0:", "[::]:", "*:")):
                    violations.append(
                        f"{path.relative_to(ROOT)} has a non-loopback listen directive: {endpoint}"
                    )
    if violations:
        return Check("localhost network safety", "FAIL", "; ".join(violations))
    return Check("localhost network safety", "PASS", "literal socket binds and nginx listen directives stay on loopback")


def check_publication_safety() -> Check:
    gitignore = (ROOT / ".gitignore").read_text(encoding="utf-8")
    required_ignores = ["*.pdf", "tmp/", ".venv/"]
    missing = [pattern for pattern in required_ignores if pattern not in gitignore]
    if missing:
        return Check("publication safety", "FAIL", "missing .gitignore rules: " + ", ".join(missing))

    secret_patterns = {
        "OpenAI-style key": re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b"),
        "GitHub token": re.compile(r"\b(?:ghp|github_pat)_[A-Za-z0-9_]{20,}\b"),
        "AWS access key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
        "private key": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    }
    findings: list[str] = []
    candidates = [
        path
        for path in ROOT.rglob("*")
        if path.is_file()
        and not any(part in {".git", "tmp", "build", "__pycache__"} or part.endswith(".dSYM") for part in path.parts)
        and path.suffix.lower() not in {".pdf", ".png", ".jpg", ".jpeg", ".gif", ".o"}
    ]
    for path in candidates:
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for label, pattern in secret_patterns.items():
            if pattern.search(text):
                findings.append(f"{label} in {path.relative_to(ROOT)}")
    if findings:
        return Check("publication safety", "FAIL", "; ".join(findings))
    return Check("publication safety", "PASS", "source PDFs/temp files ignored; no common secret patterns found")


def run_command(name: str, command: list[str], *, timeout: int = 120, cwd: Path = ROOT) -> Check:
    started = time.monotonic()
    try:
        result = subprocess.run(command, cwd=cwd, capture_output=True, text=True, timeout=timeout, check=False)
    except subprocess.TimeoutExpired:
        return Check(name, "FAIL", f"timed out after {timeout}s", time.monotonic() - started)
    seconds = time.monotonic() - started
    if result.returncode != 0:
        output = (result.stderr or result.stdout or "no output").strip()
        return Check(name, "FAIL", f"exit={result.returncode}: {output[-1000:]}", seconds)
    output_lines = [line for line in result.stdout.splitlines() if line.strip()]
    tail = " | ".join(output_lines[-3:]) if output_lines else "completed with no output"
    return Check(name, "PASS", tail[:1000], seconds)


def run_python_directory(name: str, directory: Path, *, timeout_each: int = 30) -> Check:
    scripts = sorted(path for path in directory.rglob("*.py") if path.name not in {"run_all.py", "hello_app.py"})
    failures: list[str] = []
    started = time.monotonic()
    for script in scripts:
        try:
            result = subprocess.run(
                [sys.executable, str(script)],
                cwd=ROOT,
                capture_output=True,
                text=True,
                timeout=timeout_each,
                check=False,
            )
        except subprocess.TimeoutExpired:
            failures.append(f"{script.relative_to(ROOT)} timeout")
            continue
        if result.returncode != 0:
            output = (result.stderr or result.stdout or "no output").strip()
            failures.append(f"{script.relative_to(ROOT)}: {output[-400:]}")
    seconds = time.monotonic() - started
    if failures:
        return Check(name, "FAIL", "; ".join(failures[:6]), seconds)
    return Check(name, "PASS", f"{len(scripts)}/{len(scripts)} scripts executed", seconds)


def full_execution_checks() -> list[Check]:
    checks = [
        run_python_directory(
            "Part 1 Python execution",
            ROOT / "practice/part1-computer-architecture",
            timeout_each=60,
        ),
        run_command(
            "Part 2 Python execution",
            [sys.executable, "practice/part2-operating-systems/run_all.py"],
            timeout=180,
        ),
        run_python_directory(
            "Part 3 Python execution",
            ROOT / "practice/part3-network",
            timeout_each=45,
        ),
        run_command(
            "Part 4 C execution",
            ["make", "run"],
            cwd=ROOT / "practice/part4-system-programming",
            timeout=180,
        ),
        run_command(
            "Part 5 SQL execution",
            [sys.executable, "practice/part5-databases/01-relational/run_sql_labs.py"],
            timeout=60,
        ),
    ]
    for relative in (
        "01-relational/constraint_lab.py",
        "02-query-design/query_plan.py",
        "02-query-design/partitioning.py",
        "03-nosql/document_store.py",
        "03-nosql/redis_model.py",
        "03-nosql/cache_aside.py",
        "03-nosql/pubsub_demo.py",
    ):
        checks.append(
            run_command(
                f"Part 5 {Path(relative).stem}",
                [sys.executable, str(ROOT / "practice/part5-databases" / relative)],
                timeout=60,
            )
        )
    checks.append(
        run_command(
            "interview quiz smoke test",
            [
                sys.executable,
                "practice/appendix-interview/quiz.py",
                "--count",
                "5",
                "--seed",
                "101",
                "--reveal",
                "--non-interactive",
            ],
            timeout=30,
        )
    )
    return checks


def print_checks(checks: Iterable[Check]) -> None:
    for check in checks:
        timing = f" ({check.seconds:.2f}s)" if check.seconds else ""
        print(f"[{check.status}] {check.name}{timing}: {check.detail}")


def main() -> int:
    args = parse_args()
    checks: list[Check] = []

    checks.append(check_required_structure())
    inventory_check, inventory = check_inventory()
    checks.append(inventory_check)
    checks.extend(
        [
            check_source_catalog(),
            check_topic_coverage(),
            check_markdown_links(),
            check_python_syntax(),
            compile_c_sources(run_non_part4=args.full),
            check_network_safety(),
            check_publication_safety(),
        ]
    )
    if args.full and not any(check.status == "FAIL" for check in checks):
        checks.extend(full_execution_checks())

    summary = {status: sum(check.status == status for check in checks) for status in ("PASS", "WARN", "FAIL")}
    print_checks(checks)
    print(f"\nSummary: {summary['PASS']} PASS, {summary['WARN']} WARN, {summary['FAIL']} FAIL")

    if args.json_out:
        output = args.json_out if args.json_out.is_absolute() else ROOT / args.json_out
        output.parent.mkdir(parents=True, exist_ok=True)
        report = {
            "mode": "full" if args.full else "fast",
            "summary": summary,
            "inventory": inventory,
            "checks": [asdict(check) for check in checks],
        }
        output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"Report: {output}")

    return 1 if summary["FAIL"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
