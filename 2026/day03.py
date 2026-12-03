from helpers import *
from grid import *
from interval import *
from functools import cache

def has_square(g: Grid, x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1

    return g.get(x1 - dy, y1 + dx) == g.get(x2 - dy, y2 + dx) == "#"

def task1(lines):
    g = Grid(lines)
    trees = g.find("#")

    return sum(
        has_square(g, x1, y1, x2, y2)
        for idx, (x1, y1) in enumerate(trees)
        for x2, y2 in trees[idx + 1:]
        if x2 == x1
    )

def task2(lines):
    g = Grid(lines)
    trees = g.find("#")

    return sum(
        has_square(g, x1, y1, x2, y2)
        for idx, (x1, y1) in enumerate(trees)
        for x2, y2 in trees[idx + 1:]
        if x2 > x1
    )

if __name__ == "__main__":
    # lines = get_input("sample-03-06")
    lines = get_input("03")
    lines = [l.strip() for l in lines]
    
    print(task1(lines))
    print(task2(lines))
