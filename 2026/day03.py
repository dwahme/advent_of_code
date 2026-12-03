from helpers import *
from grid import *
from interval import *
from functools import cache

def is_square(g: Grid, x, y, l):
    points = g.get_many([(x, y), (x + l, y), (x, y + l), (x + l, y + l)])
    if None in points: return False
    return all(p == "#" for p in points)

def is_square_2(g: Grid, x, y, l1, l2):
    points = [(x, y), (x + l1, y + l2), (x - l2, y + l1), (x + l1 - l2, y + l2 + l1)]
    return tuple(sorted(points)) if all(v == "#" for v in g.get_many(points)) else None

def task1(lines):
    g = Grid(lines)
    x_max = len(g.grid)
    y_max = len(g.grid[0])

    tot = 0

    for x, y in g.iterate_xy():
        for i in range(1, min(x_max - x, y_max - y)):
            if is_square(g, x, y, i):
                tot += 1

    return tot

def task2(lines):
    g = Grid(lines)
    x_max = len(g.grid)
    y_max = len(g.grid[0])

    squares = set()

    for x, y in g.iterate_xy():
        for i in range(min(x_max - x, y_max - y)):
            for j in range(y_max - y):
                if i == 0 and j == 0:
                    continue

                ret = is_square_2(g, x, y, i, j)
                if ret is not None:
                    print(f"({x}, {y}) ({i}, {j})")
                    squares.add(ret)

    return len(squares)

if __name__ == "__main__":
    # lines = get_input("sample-03-07")
    lines = get_input("03")
    lines = [l.strip() for l in lines]
    
    print(task1(lines))
    print(task2(lines))
