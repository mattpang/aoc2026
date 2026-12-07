from fractions import Fraction

with open("data/input-7.txt") as f:
    instructions = f.read().splitlines()

definitions = [line.split() for line in instructions if line.strip()]
equations = {}
grid = {}

for parts in definitions:
    target = parts[0]
    terms = [(target, 1)]

    if parts[2] == "at":
        result = tuple(map(Fraction, parts[3].split(",")))

    elif parts[2] == "between":
        terms = [(target, 2), (parts[3], -1), (parts[5], -1)]
        result = (Fraction(0), Fraction(0))

    elif parts[-2] == "from":
        terms.append((parts[-1], -1))
        result = tuple(map(Fraction, parts[2].split(",")))

    # Combine clues to remove circular dependencies before resolving points.
    row = {}
    for point, value in terms:
        row[point] = row.get(point, 0) + value
    row = {point: Fraction(value) for point, value in row.items() if value}

    while row:
        point = min(row)
        factor = row[point]
        if point not in equations:
            equations[point] = (
                {name: value / factor for name, value in row.items()},
                tuple(value / factor for value in result),
            )
            break

        other, coords = equations[point]
        for name, value in other.items():
            row[name] = row.get(name, 0) - factor * value
            if not row[name]:
                del row[name]
        result = tuple(a - factor * b for a, b in zip(result, coords))


def simplify(target):
    if target not in equations:
        return {target: Fraction(1)}, (Fraction(0), Fraction(0))

    row, result = equations[target]
    for point in list(row):
        if point == target or point not in equations:
            continue
        factor = row.pop(point)
        other, coords = simplify(point)
        for name, value in other.items():
            if name != point:
                row[name] = row.get(name, 0) - factor * value
                if not row[name]:
                    del row[name]
        result = tuple(a - factor * b for a, b in zip(result, coords))

    equations[target] = row, result
    return row, result


def resolve(target):

    _, result = simplify(target)

    grid[target] = result
    return result


ans = resolve("SHOVEL")
print(",".join(map(str, ans)))

ans = resolve("X")
print(",".join(map(str, ans)))
