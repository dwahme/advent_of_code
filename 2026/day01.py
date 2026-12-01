from helpers import *
from grid import *
from interval import *
from functools import cache

from collections import Counter
from operator import mul

def common(items, start=None, stop=None):
    return (int(val) for val, _ in Counter(items).most_common()[start:stop])

def task1(lines):
    return reduce(mul, common(lines, stop=3))

def task2(lines):
    return reduce(mul, common(lines, start=-3))

if __name__ == "__main__":
    # lines = get_input("sample-01")
    lines = get_input("01")
    lines = [l.strip() for l in lines]
    
    print(task1(lines))
    print(task2(lines))
