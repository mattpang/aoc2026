code = """acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359"""
acc = 2026

code = open('data/input-11.txt').read()

for line in code.splitlines():
    if "if" in line:
        line += " else acc"
    exec(line)

print(acc)

# part 2 need to hold in inequalities working backwards will end up producing 2026
# we can't just loop it across all numbers as dataset is too large

ranges = [(2026, 2026)]
inf = float("inf")

for line in reversed(code.splitlines()):
    s = line.split()
    a, b = (1, int(s[4])) if s[2] == "acc" else (-1, int(s[2]))

    a = 1 if "= acc +" in line else -1
    branches = [(a, b, -inf, inf)]
    if "if" in s:
        t = int(s[-1])
        yes, no = ((-inf, t-1), (t, inf)) if "<" in line else ((t+1, inf), (-inf, t))
        branches = [(a, b, *yes), (1, 0, *no)]

    prev = []
    for a, b, lower, upper in branches:
        for lo, hi in ranges:
            x, y = sorted((a*(lo-b), a*(hi-b)))
            x = max(x, lower)
            y = min(y, upper)
            if x <= y:
                prev.append((x, y))

    ranges = []
    for lo, hi in sorted(prev):
        if ranges and lo <= ranges[-1][1] + 1:
            lo, hi = ranges[-1][0], max(hi, ranges.pop()[1])
        ranges.append((lo, hi))

print(sum(hi - lo + 1 for lo, hi in ranges))