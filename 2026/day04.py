from helpers import *
from grid import *
from interval import *
from functools import cache

def barcode_length(goal):

    for step in range(1, len(goal) + 1):

        if all(len(set(goal[start::step]) - {"?"}) <= 1 for start in range(step)):
            return step

    raise ValueError

def task1(lines):
    return sum(barcode_length(l) for l in lines)

def task2(lines):
    return barcode_length("".join(lines))

if __name__ == "__main__":
    # lines = get_input("sample-04-02")
    lines = get_input("04")
    lines = [l.strip() for l in lines]
    
    print(task1(lines))
    print(task2(lines))
