with open("data/input-3.txt") as f:
    grid = f.read()


def find_squares(grid: str) -> int:
    grid = grid.splitlines()
    tally = 0
    # count the number of square shapes with trees.
    # so for every #, look Nx steps and Ny steps and N(+x,+y) away. If all conditions apply, then count it as a grid.
    # Doing only positive increments, then we won't double count squares.
    #
    gsize = len(grid)
    for y, row in enumerate(grid):
        for x, c in enumerate(row):
            if c == "#":
                # now look for squares
                for n in range(1, gsize - max(x, y)):
                    if (
                        grid[y + n][x + n] == "#"
                        and grid[y + n][x] == "#"
                        and grid[y][x + n] == "#"
                    ):
                        tally += 1
    # print()
    # print('\n'.join(grid),tally)
    return tally


assert (
    find_squares("""#.#.#
.....
#.#.#
.....
#.#.#""")
    == 5
)

assert (
    find_squares("""#####
#####
#####
#####
#####""")
    == 30
)

assert (
    find_squares("""#...#
.....
.....
.....
#...#""")
    == 1
)

assert (
    find_squares(""".#..#
.....
.....
.#..#
.....""")
    == 1
)

assert (
    find_squares(""".....
.....
.##..
.##..
.....""")
    == 1
)


assert (
    find_squares(
        """#.###
.##.#
##.##
.#.#.
.##.#"""
    )
    == 1
)

# print(find_squares(grid=grid))


def find_rotated_squares(grid: str) -> int:
    # also does the general case of non rotated squares.

    points = {
        (x, y)
        for y, row in enumerate(grid.splitlines())
        for x, c in enumerate(row)
        if c == "#"
    }

    tally = 0

    for x, y in points:
        for x2, y2 in points:
            a = x2 - x
            b = y2 - y

            if a<=0 or b<0:
                continue
            if (
                (x - b, y + a) in points
                and (x2 - b, y2 + a) in points
            ):
                tally += 1

    return tally


assert (
    find_rotated_squares("""#...#
.....
.....
.....
#...#""")
    == 1
)

assert (
    find_rotated_squares(""".#...
....#
.....
#....
...#.""")
    == 1
)

assert (
    find_rotated_squares("""..#..
.....
#...#
.....
..#..""")
    == 1
)

assert (
    find_rotated_squares("""....#..
.......
#......
.......
......#
.......
..#....""")
    == 1
)


assert (
    find_rotated_squares("""#..#..#
.......
.......
#..#..#
.......
.......
#..#..#""")
    == 6
)

assert (
    find_rotated_squares("""..#....
....#..
.#....#
...#...
#....#.
..#....
....#..""")
    == 6
)

assert (
    find_rotated_squares("""#.###
.##.#
##.##
.#.#.
.##.#""")
    == 5
)

assert (
    find_rotated_squares("""#######
#######
#######
#######
#######
#######
#######""")
    == 196
)

print(find_rotated_squares(grid))