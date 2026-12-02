from pathlib import Path
from collections import Counter
from math import prod

def sort(numbers):
    return sorted(numbers)

def sum(numbers):
    counts = Counter(numbers)
    if len(counts) < 3:
        raise ValueError("The list must contain at least three different numbers.")

    least_frequent = sorted(counts, key=lambda number: (counts[number], number))[:3]
    return prod(least_frequent)


data = (Path(__file__).parent / "mission" / "day_2.txt").read_text()
numbers = [int(line) for line in data.splitlines()]

print(sum(numbers))