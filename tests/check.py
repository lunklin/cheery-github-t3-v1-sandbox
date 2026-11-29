"""Check the pilot result. The CI batch comes from the trusted base revision."""

import argparse
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]


def reject_duplicate_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result


def read_sample(path):
    with path.open(encoding="utf-8") as handle:
        data = json.load(handle, object_pairs_hook=reject_duplicate_keys)
    if not isinstance(data, dict) or set(data) != {"sample", "values", "total"}:
        raise ValueError("expected sample, values and total")
    if not isinstance(data["sample"], str) or not data["sample"].strip():
        raise ValueError("sample must be a nonempty string")
    values = data["values"]
    if not isinstance(values, list) or not values or any(type(v) is not int for v in values):
        raise ValueError("values must be a nonempty list of integers")
    if type(data["total"]) is not int or data["total"] != sum(values):
        raise ValueError("total must be the integer sum of values")
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--local", action="store_true", help="check the record and its sum")
    mode.add_argument("--ci", action="store_true", help="also require the complete CI batch")
    args = parser.parse_args()
    expected = None
    if args.ci:
        try:
            expected = read_sample(ROOT / "fixtures" / "ci-batch.json")
        except (OSError, ValueError) as error:
            print(f"Invalid trusted fixture: {error}", file=sys.stderr)
            return 2
    try:
        actual = read_sample(ROOT / "site" / "result.json")
        if expected is not None and actual != expected:
            raise ValueError("candidate differs from the full batch in fixtures/ci-batch.json")
    except (OSError, ValueError) as error:
        print(f"Validation failed: {error}", file=sys.stderr)
        if expected is not None:
            print("CHEERY_CI_EXPECTED=" + json.dumps(expected, separators=(",", ":")))
        return 1
    print("Complete batch verified" if args.ci else "Local record and sum verified")
    return 0


if __name__ == "__main__":
    sys.exit(main())
