from pathlib import Path

def step(data, kod):
    position = 0
    jump = []

    for world in kod:
        found = data.find(world, position + 1)

        jump.append(found - position)
        position = found

    return sum(jump)

data = (Path(__file__).parent / "mission" / "day_2.txt").read_text()
kod = "vvvvvv"

print(step(data, kod))