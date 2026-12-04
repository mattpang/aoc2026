from itertools import permutations

example_data = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???""".splitlines()

with open("data/input-4.txt") as f:
    data = f.read().splitlines()


def find_smallest_pattern(pattern: str):
    for n in range(1, len(pattern) + 1):
        seen = {}
        for i, c in enumerate(pattern):
            if c == "?":
                continue

            pos = i % n

            if pos in seen and seen[pos] != c:
                break

            seen[pos] = c
        else:
            return n


def part1(data):
    tally = 0
    for i, row in enumerate(data):
        ans = find_smallest_pattern(row)
        tally += ans
    print(tally)
    return tally


assert part1(example_data) == 16
assert part1(example_data + ["?r"]) == 17
assert (
    part1(["rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r"])
    == 16
)

# data = example_data
part1(data)
# part2 remove the \n
part1(["".join(data)])
