from itertools import combinations_with_replacement
from collections import deque

raw_cmd = "[9] [*9] [/2] [1->9] [oct] [bksp]"
raw_cmd = "[1->9] [5] [/3] [0->1] [oct] [9] [*7] [bksp] [*9]"

cmds = raw_cmd.split(" ")

combos = combinations_with_replacement(cmds, 3)


def compute(commands: list[str], buf: int = 0):
    for command in commands:
        if "*" in command:
            digit = int(command[-2])
            buf *= digit
        elif "/" in command:
            digit = int(command[-2])
            buf = int(buf / digit)
        elif "->" in command:
            left = command[1]
            right = command[-2]
            buf = int(str(buf).replace(left, right))
        elif "oct" in command:
            buf = int(str(oct(buf)[2:]))
        elif "bksp" in command:
            if buf < 10:
                buf = 0
            else:
                buf = int(str(buf)[:-1])
        else:
            digit = int(command[1])
            if buf == 0:
                buf = int(digit)
            else:
                buf = int(str(buf) + str(digit))

    return buf


if raw_cmd == "[9] [*9] [/2] [1->9] [oct] [bksp]":
    assert compute("[9] [oct] [bksp]".split(" "), 0) == 1
    assert compute("[9] [oct] [/2]".split(" "), 0) == 5
    assert compute("[9] [*9] [1->9]".split(" "), 0) == 89
    assert compute("[9] [*9]".split(" ")) == 81
    assert compute("[9] [oct] [9]".split(" ")) == 119
    assert compute("[9] [*9] [9]".split(" ")) == 819


res = set([0])
for i in cmds:
    for j in cmds:
        for k in cmds:
            res.add(compute([i, j, k]))

print(sum(res))

# Consider the above example again. Starting from 0, you could obtain many different numbers with any number of button presses. The sum of every distinct number you could obtain is 35332647.
# part 2 we need to memorise values so we don't recompute. things halt when they are 4 digits anyway.
seen = {0}
todo = deque([0])

while todo:
    buf = todo.pop()

    for command in cmds:
        value = compute([command],buf)

        if 0 <= value < 10_000 and value not in seen:
            seen.add(value)
            todo.append(value)

print(sum(seen))
