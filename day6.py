from collections import Counter, defaultdict

data = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3""".splitlines()

with open("data/input-6.txt") as f:
    data = f.read().splitlines()

network = set()
grid = defaultdict(list)
corners = set()
n_connected = Counter()
for line in data:
    node, connected = line.split("-")
    conns = connected.split(",")
    for point in conns:
        network.add((node, point))
        network.add((point, node))
        grid[node].append(point)
        grid[point].append(node)
        n_connected[node] += 1
        n_connected[point] += 1

todo = set([k for k, v in n_connected.items() if v == 2])

# corners would have 2 connections. So need to find those and work inwards
# mark off each node traveled until its the last, and that's the middle one.
# if its always a square
seen = set(todo)
all_points = set(grid.keys())
while todo:
    next_todo = set()
    for this in todo:
        for neighbour in grid[this]:
            if neighbour not in seen:
                seen.add(neighbour)
                next_todo.add(neighbour)

    if not next_todo:
        break
    todo = next_todo

print(todo.pop())

coords = dict()
coords["1"] = (47, 30)
coords["2"] = (29, 59)
coords["3"] = (56, 35)

# coords[2026] = ?


def distances(start):
    d, queue = {start: 0}, [start]
    for node in queue:
        for n in grid[node]:
            if n not in d:
                d[n] = d[node] + 1
                queue.append(n)
    return d


corners = [n for n in grid if len(set(grid[n])) == 2]
a = distances(corners[0])
b = distances(min(corners[1:], key=a.get))
width = a[min(corners[1:], key=a.get)]

positions = {}
for n in grid:
    x = (a[n] - b[n] + width) // 2
    positions[n] = complex(x, a[n] - x)

known = {str(n): complex(*p) for n, p in coords.items()}
answers = set()
for reflect in (False, True):
    for rotation in (1, 1j, -1, -1j):
        p = {
            n: rotation * (z.conjugate() if reflect else z)
            for n, z in positions.items()
        }
        offset = known["1"] - p["1"]
        if all(p[n] + offset == z for n, z in known.items()):
            z = p["2026"] + offset
            answers.add((int(z.real), int(z.imag)))

coords[2026] = answers.pop()
print(','.join(map(str,coords[2026])))
