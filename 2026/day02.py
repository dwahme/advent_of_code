from helpers import *
from grid import *
from interval import *
from functools import cache

waypoints = { w: i for i, w in enumerate("roygbv") }
waypoints["r"] = len(waypoints)

def dist(a, b):
    return (waypoints[a] - waypoints[b]) % len(waypoints) if a != b else len(waypoints)

def path_len(path):
    return sum(dist(p, path[i]) for i, p in enumerate(path[1:]))

def task1(lines):
    return path_len("r" + lines[0])

def task2(lines):
    return path_len("r" + "".join(sorted(lines[0], key=lambda w: -waypoints[w])))

if __name__ == "__main__":
    # lines = get_input("sample-02")
    lines = get_input("02")
    lines = [l.strip() for l in lines]
    
    print(task1(lines))
    print(task2(lines))
