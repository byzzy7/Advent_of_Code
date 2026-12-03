from pathlib import Path
from itertools import combinations

def count_squares(grid: list[str]) -> int:
    if not grid:
        return 0

    height = len(grid)
    width = len(grid[0])
    total = 0

    for top in range(height - 1):
        for left in range(width - 1):
            if grid[top][left] != "#":
                continue

            for side in range(1, min(height - top, width - left)):
                right = left + side
                bottom = top + side
                if (
                    grid[top][right] == "#"
                    and grid[bottom][left] == "#"
                    and grid[bottom][right] == "#"
                ):
                    total += 1

    return total


def count_rotated_squares(grid: list[str]) -> int:
    trees = {
        (column, row)
        for row, line in enumerate(grid)
        for column, cell in enumerate(line)
        if cell == "#"
    }
    diagonal_count = 0

    for (x1, y1), (x2, y2) in combinations(trees, 2):
        dx = x2 - x1
        dy = y2 - y1
        if abs(dx) == abs(dy) or (dx - dy) % 2:
            continue

        x3 = (x1 + x2 - dy) // 2
        y3 = (y1 + y2 + dx) // 2
        x4 = (x1 + x2 + dy) // 2
        y4 = (y1 + y2 - dx) // 2
        if (x3, y3) in trees and (x4, y4) in trees:
            diagonal_count += 1

    return diagonal_count // 2


data = (Path(__file__).parent / "mission" / "day_3.txt").read_text().splitlines()
print(count_squares(data), count_rotated_squares(data))