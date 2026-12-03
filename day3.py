with open("data/input-3.txt") as f:
    grid = f.read()


def find_squares(grid:str)->int:
    grid = grid.splitlines()
    tally=0
    # count the number of square shapes with trees. 
    # so for every #, look Nx steps and Ny steps and N(+x,+y) away. If all conditions apply, then count it as a grid. 
    # Doing only positive increments, then we won't double count squares. 
    #  
    gsize = len(grid)
    for y,row in enumerate(grid):
        for x,c in enumerate(row):
            if c=='#':
                # now look for squares
                for n in range(1,gsize-max(x,y)):
                    if grid[x+n][y+n]=='#' and grid[y+n][x]=='#' and grid[y][x+n]=='#':
                        print(x,y)
                        tally+=1
    print()
    print('\n'.join(grid),tally)
    return tally


assert find_squares("""#.#.#
.....
#.#.#
.....
#.#.#""") == 5

assert find_squares("""#####
#####
#####
#####
#####""") == 30

assert find_squares("""#...#
.....
.....
.....
#...#""") == 1

assert find_squares(""".#..#
.....
.....
.#..#
.....""") == 1

assert find_squares(""".....
.....
.##..
.##..
.....""") == 1


assert find_squares(
"""#.###
.##.#
##.##
.#.#.
.##.#""") == 1

print(find_squares(grid=grid))
