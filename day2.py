from collections import deque


def run(program: str) -> int:
    total = 0
    pos = 0
    colours = "roygbv"
    while True:
        total += 1
        if pos == len(program):
            break
        if colours[total % len(colours)] == program[pos]:
            pos += 1

    return total - 1


# print(run("obbvb"),run("roygbv"))
assert run("roygbv") == 11
assert run("vbgyor") == 30
assert run("vvvvvv") == 35

with open("data/input-2.txt") as f:
    code = f.read().strip()

print(run(code))


def max_steps(program: str) -> str:
    # cycle this so
    # pop off from program.
    raw_colours = "roygbv"
    colours = deque(raw_colours)
    prog = list(program)
    total = 0

    while len(prog) > 0:
        colours.rotate(-1)

        for dist, c in zip(range(len(colours), 0, -1), list(colours)[::-1]):
            if c in prog:
                total += dist
                prog.remove(c)
                colours.rotate(-dist + 1)
                break

    return total


# print(max_steps("rybryb"))
# print(max_steps("rvvvbg"))

assert max_steps("vrvbvg") == 33
assert max_steps("groovyyoyo") == 55
assert max_steps("roygbvroygbvroygbv") == 103

print(max_steps(code))
