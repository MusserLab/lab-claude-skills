"""Synthetic setup exercise: return twice the sum; fix the deliberate error."""
from pathlib import Path


def doubled_total(values):
    return sum(values)  # Exercise: correct this to return twice the sum.


if __name__ == "__main__":
    values = [int(line) for line in Path("input.txt").read_text().splitlines()]
    print(f"rows={len(values)} doubled_total={doubled_total(values)}")
