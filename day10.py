import heapq
from collections import deque

data = '''###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################'''

data = open('data/input-10.txt').read()

def solve_maze(grid, start):
    heap = [(0, start)]
    seen = set()

    while heap:
        moves, position = heapq.heappop(heap)
        if position in seen:
            continue
        seen.add(position)

        if grid[position] == 'S':
            return moves

        x, y = position
        for neighbor in ((x + 1, y), (x - 1, y),
                        (x, y + 1), (x, y - 1)):
            if neighbor not in seen and grid.get(neighbor) in ('.', 'S'):
                heapq.heappush(heap, (moves + 1, neighbor))

def part1():
    moves_total = [] 
    for maze in data.split('\n\n'):
        total = 0 
        grid = dict()
        starting_pos = []

        for y ,row in enumerate(maze.splitlines()):
            for x, c in enumerate(row):
                grid[(x,y)] = c
                if c == '@':
                    starting_pos.append((x,y))

        # if I used a heap approach, then I need to pass in the deepcopy(grid) each time. 
        # @ are the starting points, need to go to S. 
        # @ can't move over # or @. but all the sub mazes are fenced in. 
        # each tick we can move @ until they reach S. 
        # so give each @ an idea, then we can track it in the heap. 

        # The leftmost robot can move to a shelter in 8 instructions: DDDDRRRR
        # The middle robot can move to a shelter in 8 instructions: RRRRDDDD
        # The last robot can move to a shelter in 12 instructions: DDDDRRUURRDD

        # count total @ moves to S. 
        # starting position
        for robot_pos in starting_pos:
            total+=solve_maze(grid,robot_pos)
        # print(total)
        moves_total.append(total)


    ans = 1 
    for p in moves_total:
        ans *= p 
    print(ans)

part1()


DIRECTIONS = {
    "U": (0, -1),
    "D": (0, 1),
    "L": (-1, 0),
    "R": (1, 0),
}


def p2_solver(maze):
    grid = {
        (x, y): tile
        for y, row in enumerate(maze.splitlines())
        for x, tile in enumerate(row)
    }
    start = tuple(pos for pos, tile in grid.items() if tile == "@")
    shelters = {pos for pos, tile in grid.items() if tile == "S"}
    walkable = {pos for pos, tile in grid.items() if tile in ".@S"}

    moves = {}
    for x, y in walkable:
        moves[x, y] = {}
        for command, (dx, dy) in DIRECTIONS.items():
            target = (x + dx, y + dy)
            moves[x, y][command] = target if target in walkable else (x, y)

    distance = dict.fromkeys(shelters, 0)
    queue = deque(shelters)
    while queue:
        pos = queue.popleft()
        for neighbor in moves[pos].values():
            if neighbor not in distance:
                distance[neighbor] = distance[pos] + 1
                queue.append(neighbor)

    if any(pos not in distance for pos in start):
        return None

    def estimate(state):
        return max((distance[pos] for pos in state), default=0)

    heap = [(estimate(start), 0, start)]
    best = {start: 0}
    previous = {}

    while heap:
        _, negative_ticks, state = heapq.heappop(heap)
        ticks = -negative_ticks
        if ticks != best[state]:
            continue

        if all(pos in shelters for pos in state):
            commands = []
            while state != start:
                state, command = previous[state]
                commands.append(command)
            return "".join(reversed(commands))

        next_ticks = ticks + 1
        for command in DIRECTIONS:
            next_state = tuple(moves[pos][command] for pos in state)
            if next_ticks >= best.get(next_state, float("inf")):
                continue

            best[next_state] = next_ticks
            previous[next_state] = (state, command)
            priority = next_ticks + estimate(next_state)
            heapq.heappush(heap, (priority, -next_ticks, next_state))

    return None


def part2():
    total = 1
    for maze in data.split('\n\n'):
        res = p2_solver(maze)
        # print(len(res))
        total*=len(res)
    print(total)

part2()