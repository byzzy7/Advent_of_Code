from pathlib import Path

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


data = (Path(__file__).parent / "mission" / "day_3.txt").read_text().splitlines()
print(count_squares(data))