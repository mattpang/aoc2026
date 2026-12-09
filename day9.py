def build_grid(program: str) -> dict[complex, set[complex]]:
    directions = {
        "|": {-1, 1},
        "-": {-1j, 1j},
        "F": {1, 1j},
        "7": {1, -1j},
        "L": {-1, 1j},
        "J": {-1, -1j},
        ".": {-1, 1, -1j, 1j},
        "#": set(),
    }

    grid = {}
    for row, line in enumerate(program.splitlines()):
        for col, char in enumerate(line.strip()):
            pos = row + col * 1j
            grid[pos] = {pos + direction for direction in directions[char]}

    return grid


def run(grid: dict[complex, set[complex]], part: int) -> int:
    previous = {}
    while previous != grid:
        previous = grid.copy()

        for pos in grid:
            if len(grid[pos]) == 2:
                continue

            neighbours = set()
            for neighbour in grid[pos]:
                if neighbour in grid and pos in grid[neighbour]:
                    neighbours.add(neighbour)

            grid[pos] = neighbours

            connected = set()
            for neighbour in neighbours:
                if len(grid[neighbour]) == 2:
                    connected.add(neighbour)

            if len(connected) == 2:
                grid[pos] = connected

            if len(connected) == 1 and part == 2:
                previous_pos = pos
                current_pos = next(iter(connected))

                while len(grid[current_pos]) == 2:
                    next_pos = next(iter(grid[current_pos] - {previous_pos}))
                    previous_pos = current_pos
                    current_pos = next_pos

                grid[pos] = grid[pos] - {current_pos}

    costs = {
        frozenset({-1, 1}): 2,
        frozenset({-1j, 1j}): 3,
        frozenset({1, 1j}): 5,
        frozenset({1, -1j}): 7,
        frozenset({-1, 1j}): 11,
        frozenset({-1, -1j}): 13,
    }

    total = 0
    for pos, neighbours in grid.items():
        directions = frozenset(neighbour - pos for neighbour in neighbours)
        cost = costs.get(directions, 0)
        total += cost * (1 + pos.real + pos.imag * 1000)

    return int(total)


sample = '''..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........'''

assert run(build_grid(sample), 1) == 1853455
assert run(build_grid(sample), 2) == 2663193


with open("data/input-9.txt") as f:
    code = f.read()

grid = build_grid(code)

print(run(grid, 1))
print(run(grid, 2))