from helpers import *
from grid import *
from interval import *
from functools import cache

from collections import Counter
from math import prod

def common(items):
    return [int(val) for val, _ in Counter(items).most_common()]

def task1(lines):
    return prod(common(lines)[:3])

def task2(lines):
    return prod(common(lines)[-3:])

if __name__ == "__main__":
    # lines = get_input("sample-01")
    lines = get_input("01")
    lines = [l.strip() for l in lines]
    
    print(task1(lines))
    print(task2(lines))
