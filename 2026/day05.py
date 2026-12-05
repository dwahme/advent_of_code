from helpers import *
from grid import *
from interval import *
from functools import cache

def press(x, instr):
    if instr[1] == "*":
        return x * int(instr[2])
    if instr[1] == "/":
        return x // int(instr[2])
    if instr[2] == "-":
        return int(str(x).replace(instr[1], instr[4]))
    if instr == "[oct]":
        return int(f"{x:o}")
    if instr == "[bksp]":
        return x // 10
    return x * 10 + int(instr[1])


def task1(instrs):
    return sum(set(
        press(press(press(0, a), b), c)
        for a in instrs
        for b in instrs
        for c in instrs
    ))

def task2(instrs):
    vals = set()

    to_search = {0}
    while to_search:
        x = to_search.pop()
        presses = { v for i in instrs if (v := press(x, i)) not in vals and v < 10000 }
        to_search |= presses
        vals |= presses

    return sum(vals)

if __name__ == "__main__":
    # lines = get_input("sample-05")
    lines = get_input("05")
    lines = [l.strip() for l in lines]

    instrs = lines[0].split()
    
    print(task1(instrs))
    print(task2(instrs))
