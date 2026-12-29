import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description="Summarize orders in cents")
    parser.add_argument("file", type=Path)
    parser.add_argument("--solution", action="store_true")
    args = parser.parse_args()
    if args.solution:
        from solutions.d30 import report
    else:
        from challenges.d30 import report

    with args.file.open(encoding="utf-8") as lines:
        print(json.dumps(report(lines), ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
