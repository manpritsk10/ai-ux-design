"""Calculate the Kalsify journey index using the ten ordered review checks."""
import argparse


def score(ratings, outcome=False):
    if len(ratings) != 10 or any(v not in ("0", "1", "2", "3", "X") for v in ratings):
        raise ValueError("Provide ten ratings from 0, 1, 2, 3 or X")
    values = [int(v) for v in ratings if v != "X"]
    count = len(values)
    result = f"Coverage {count}/10"
    if 0 in values:
        result += " | BLOCKED"
    if count < 7 or not outcome:
        return result + " | Index withheld"
    return result + f" | Index {round(100 * sum(values) / (3 * count))}/100"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ratings", nargs=10, choices=list("0123X"))
    parser.add_argument("--outcome", action="store_true",
                        help="Primary success or block observed interactively")
    args = parser.parse_args()
    print(score(args.ratings, args.outcome))
