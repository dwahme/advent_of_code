from helpers import *
from grid import *
from interval import *
from functools import cache

from collections import Counter
from operator import mul

def task1(lines):
    c = Counter(int(l) for l in lines)
    return reduce(mul, (val for val, _ in c.most_common(3)))

def task2(lines):
    c = Counter(int(l) for l in lines)
    return reduce(mul, (val for val, _ in c.most_common()[-3:]))

if __name__ == "__main__":
    # lines = get_input("sample-01")
    lines = get_input("01")
    lines = [l.strip() for l in lines]
    
    print(task1(lines))
    print(task2(lines))
