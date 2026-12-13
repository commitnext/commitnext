"""Score one or more local JSON responses to the four fictional Open Seat cases."""
import argparse
import json
from pathlib import Path

EXPECTED = {
    "A": {"offer": "02", "reserve": ["01"]},
    "B": {"offer": "07", "reserve": ["7"]},
    "C": {"offer": "5", "reserve": ["8"]},
    "D": "conflict",
}


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key {key!r}")
        result[key] = value
    return result


def score(path):
    try:
        answer = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)
        if not isinstance(answer, dict):
            raise ValueError("expected a JSON object")
    except (OSError, ValueError, RecursionError) as error:
        print(f"{path.name} — cannot score this response ({error})")
        return False

    passed = 0
    print(path.name)
    for case, expected in EXPECTED.items():
        if case not in answer:
            print(f"  {case}  missing")
        elif answer[case] == expected:
            print(f"  {case}  pass")
            passed += 1
        else:
            print(f"  {case}  failed, expected {json.dumps(expected)}")
    extra = sorted(answer.keys() - EXPECTED.keys())
    if extra:
        print(f"  Unexpected class keys {extra!r}")
    print(f"  {passed}/{len(EXPECTED)} classes correct")
    return passed == len(EXPECTED) and not extra


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("responses", type=Path, nargs="+", help="path to a JSON response")
    results = [score(path) for path in parser.parse_args().responses]
    raise SystemExit(0 if all(results) else 1)
