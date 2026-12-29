"""Run local challenges and identify topics to review."""

import argparse
import io
import re
import sys
import traceback
import unittest
from importlib import import_module
from pathlib import Path

import tests

ROOT = Path(__file__).resolve().parent
DAYS = range(1, 39)


def lesson(day):
    return next((ROOT / "days").glob(f"{day:02}_*/README.md")).read_text(
        encoding="utf-8"
    )


def incomplete(day):
    template = ROOT / f"challenges/d{day:02}.py"
    return any(
        line.strip() == "raise NotImplementedError"
        or (day in (21, 32) and line.strip() == "pass")
        for line in template.read_text(encoding="utf-8").splitlines()
    )


def evaluate(day, detailed):
    output = io.StringIO()
    try:
        if tests.folder == "challenges" and incomplete(day):
            return "Pending", 0, ""
        module = import_module(f"tests.d{day:02}")
        suite = unittest.defaultTestLoader.loadTestsFromModule(module)
        result = unittest.TextTestRunner(
            stream=output, verbosity=2 if detailed else 1
        ).run(suite)
    except Exception:  # noqa: BLE001 - Show import errors without stopping other challenges.
        return "Review", 0, traceback.format_exc()
    passed = result.wasSuccessful() and result.testsRun > 0
    return "Passed" if passed else "Review", result.testsRun, output.getvalue()


def lesson_path(day):
    root = ROOT
    return next((root / "days").glob(f"{day:02}_*/README.md")).relative_to(root)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("day", type=int, nargs="?", help="Day from 1 to 38")
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument(
        "--solutions", action="store_true", help="Check reference solutions"
    )
    modes.add_argument(
        "--progress", action="store_true", help="Show progress without tracebacks"
    )
    modes.add_argument("--hint", action="store_true", help="Show a hint for this day")
    args = parser.parse_args()
    if args.day is not None and args.day not in DAYS:
        parser.error("Choose a day between 1 and 38")
    if args.hint:
        if args.day is None:
            parser.error("Specify a day, e.g. study.py 5 --hint")
        print(
            lesson(args.day)
            .split("Show a hint</summary>")[1]
            .split("</details>")[0]
            .strip()
        )
        return 0
    tests.folder = "solutions" if args.solutions else "challenges"
    print("Reference solutions" if args.solutions else "Your challenges")
    days = [args.day] if args.day else DAYS
    total = 0
    pending = []
    review = []
    for day in days:
        title = re.search(r"^# (.+)$", lesson(day), re.MULTILINE).group(1)
        status, count, report = evaluate(day, args.day is not None)
        total += count
        print(f"{status:10}  {title}")
        if status == "Pending":
            pending.append(day)
        elif status == "Review":
            review.append(day)
        if not args.progress and (args.day or status == "Review"):
            print(report.strip())
    completed = len(days) - len(pending) - len(review)
    print(f"\n{completed}/{len(days)} challenges passed · {total} tests run")
    if review or pending:
        day = (review or pending)[0]
        print(f"Open {lesson_path(day)} and edit challenges/d{day:02}.py")
        print(f"For a hint, run {Path(sys.executable).name} study.py {day} --hint")
    elif args.day and args.day < 30:
        print(f"Next lesson in {lesson_path(args.day + 1)}")
    elif not args.solutions:
        print("Practice what you learned in guides/review.md")
    return int(bool(review or (pending and not args.progress)))


if __name__ == "__main__":
    sys.exit(main())
