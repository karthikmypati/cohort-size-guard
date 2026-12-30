"""Group rows by selected attributes and list row indices belonging to groups smaller than k. This checks only the specified grouping, without guaranteeing anonymity."""
import argparse
import json
import sys
from pathlib import Path
from collections import defaultdict


def analyze(data):
    """Process a decoded JSON value and return a JSON-compatible result."""
    groups = defaultdict(list)
    for i, row in enumerate(data["rows"]):
        groups[tuple(row[key] for key in data["keys"])].append(i)
    return {"small_rows": sorted(i for group in groups.values() if len(group) < data["k"] for i in group),
            "minimum": min(map(len, groups.values()), default=0)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", default=Path(__file__).with_name("example.json"),
                        help="JSON input path, or - to read standard input")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf-8-sig")
        result = analyze(json.loads(raw))
        print(json.dumps(result, indent=2, allow_nan=False))
    except (OSError, ValueError, TypeError, LookupError, ArithmeticError, AttributeError) as exc:
        parser.error(f"Check the input file and field types ({type(exc).__name__})")


if __name__ == "__main__":
    main()
