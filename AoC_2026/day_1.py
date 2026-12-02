from pathlib import Path
from collections import Counter
from math import prod

def sort(numbers):
    return sorted(numbers)

def product_of_three(numbers):
    counts = Counter(numbers)
    if len(counts) < 3:
        raise ValueError("The list must contain at least three different numbers.")

    most_frequent = sorted(counts, key=lambda number: (-counts[number], number))[:3]
    ost_frequent = sorted(counts, key=lambda number: (counts[number], number))[:3]
    return prod(most_frequent), prod(ost_frequent)

data = (Path(__file__).parent / "mission" / "day_1.txt").read_text()
numbers = [int(line) for line in data.splitlines()]

print(product_of_three(numbers))