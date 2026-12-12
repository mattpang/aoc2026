data = """Room "T":

92tt9
2929t
TTt2T
ttt29
99t9t

##.##
##..#
..#..
#...#
##.##


Room "t":

t9tt9
9t2tt
t9t9t
tt22t
9tt29

##.##
##..#
..#..
#..##
##.##


Room "9":

92229
ttt9t
t2ttt
t9t29
9tt9t

##.##
###.#
..#..
#.###
##.##


Room "2":

92299
222t2
222t2
9t222
29229

##.##
#..##
..#..
##..#
##.##"""



def parse(grid):
    return {
        complex(x, y): char for y, line in enumerate(grid) for x, char in enumerate(line) if char != "#"
    }


data = open('data/input-12.txt').read()
rows = data.split("\n\n")
names = [x.split('"')[1][0] for x in rows[::3]]
letters_map = rows[1::3]
template = rows[2::3]
recursive = {n: parse(m.split()) for n, m in zip(names, letters_map)}
mundane = {n: parse(m.split()) for n, m in zip(names, template)}
size = len(letters_map[0].split("\n"))

L, R, U, D = -1, 1, -1j, 1j
DIRS = L, R, U, D

doors = {d: size // 2 * (d + R + D) for d in DIRS}
steps = {".": {d: {e: 1 for e in DIRS if e != d} for d in DIRS}}

def get_dist(room, steps, doors, direction):
    distances = {}
    pending = [(doors[direction], direction, 0)]

    for position, entry, cost in pending:
        state = (position, entry)
        if cost >= distances.get(state, float("inf")):
            continue

        distances[state] = cost

        if position in room:
            exits = steps[room[position]][entry]
            for movement, step_cost in exits.items():
                pending.append((
                    position + movement,
                    -movement,
                    cost + step_cost,
                ))

    return {
        direction: distances[position + direction, -direction]
        for direction, position in doors.items()
        if (position + direction, -direction) in distances
    }

for rooms in [mundane] + [recursive] * 9:
    steps = {r: {d: get_dist(rooms[r], steps, doors, d) for d in DIRS} for r in rooms}

ans = steps["T"][L][R] - 1

if "92tt9" in data:
    assert ans == 19472200

print(ans)
