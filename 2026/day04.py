from helpers import *
from grid import *
from interval import *
from functools import cache
import itertools

colors = "roygbv"

def barcode_length(goal):

    for prefix_len in range(1, len(goal) + 1):
        known = {}

        for idx, v in enumerate(goal):
            expected = known.get(idx % prefix_len, None)

            if expected is not None and v not in {expected, "?"}:
                break

            if expected is None and v != "?":
                known[idx % prefix_len] = v

        else:
            return prefix_len

    return None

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
