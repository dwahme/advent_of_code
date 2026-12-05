from helpers import *
from grid import *
from interval import *
from functools import cache

class Microwave:

    def __init__(self, val=0):
        self.val = val

    def copy(self):
        return Microwave(self.val)

    def append(self, a):
        if self.val == 0:
            self.val = int(a)
        else:
            self.val = self.val * 10 + int(a)
        return self

    def mul(self, a):
        self.val *= int(a)
        return self

    def div(self, a):
        self.val //= int(a)
        return self

    def repl(self, a, b):
        self.val = int(str(self.val).replace(a, b))
        return self

    def oct(self):
        self.val = int(oct(self.val)[2:])
        return self
    
    def bksp(self):
        if len(str(self.val)) <= 1:
            self.val = 0
        else:
            self.val = int(str(self.val)[:-1])
        return self

    def press(self, instr):
        if instr[1] == "*":
            return self.mul(re.search("\\d+", instr).group(0))
        elif instr[1] == "/":
            return self.div(re.search("\\d+", instr).group(0))
        elif ">" in instr:
            return self.repl(*re.findall("\\d+", instr))
        elif instr == "[oct]":
            return self.oct()
        elif instr == "[bksp]":
            return self.bksp()
        else:
            return self.append(re.search("\\d+", instr).group(0))


def task1(lines):
    instrs = lines[0].split()

    vals = set()
    for a in instrs:
        for b in instrs:
            for c in instrs:
                m = Microwave()
                vals.add(m.press(a).press(b).press(c).val)

    return sum(vals)

def task2(lines):
    instrs = lines[0].split()

    vals = set()

    to_search = [Microwave()]
    while to_search:
        m = to_search.pop()

        for i in instrs:
            m2 = m.copy().press(i)
            if m2.val not in vals and m2.val < 10000:
                to_search.append(m2)
                vals.add(m2.val)

    return sum(vals)

if __name__ == "__main__":
    # lines = get_input("sample-05")
    lines = get_input("05")
    lines = [l.strip() for l in lines]
    
    print(task1(lines))
    print(task2(lines))
