import re
from typing import Tuple, Callable, Iterable, Optional
import sys
import math,functools,itertools
fname=sys.argv[1] if len(sys.argv)>1 else "input"
f = open(fname)
ftext=f.read()

from collections import defaultdict

#copied from https://github.com/joefarebrother/adventofcode/blob/master/misc_utils.py
def lmap(f: Callable, *xs) -> list:
    return list(map(f, *xs))
def mint(x, default=None):
    try: return int(x)
    except ValueError: return default
def ints(x: str) -> list[int]:
    ex = r'(?:(?<!\d)-)?\d+'
    return lmap(int,re.findall(ex, x))

def ints_locs(x: str) -> list[tuple[int,tuple[int,int]]]:
    ex = r'(?:(?<!\d)-)?\d+'
    return [(int(x.group()),x.span()) for x in re.finditer(ex, x)]

class Pt(tuple):
    def __add__(self,other):
        return Pt([x+y for x,y in zip(self,other,strict=True)])
    def __sub__(self,other):
        return Pt([x-y for x,y in zip(self,other,strict=True)])
    def __rsub__(self,other):
        return Pt([y-x for x,y in zip(self,other,strict=True)])
    def __radd__(self,other):
        return Pt([y+x for x,y in zip(self,other,strict=True)])
    def __rmul__(self,other):
        return Pt([other*x for x in self])
    def left(self):
        x,y=self
        return Pt((y,-x))
    def right(self):
        x,y=self
        return Pt((-y,x))
def pt(*args):
    if len(args)==1: return Pt(args[0])
    else: return Pt(args)
dirs = {
    "R":Pt((1,0)),
    "U":Pt((0,-1)),
    "L":Pt((-1,0)),
    "D":Pt((0,1))
    }
ods = list(dirs.values())

#odirs = [(0,1),(1,0),(0,-1),(-1,0)]
ddirs = lmap(Pt,[(0,1),(1,1),(1,0),(1,-1),(0,-1),(-1,-1),(-1,0),(-1,1)])

##Input handling
flns=[line.strip() for line in ftext.split("\n")[:-1]]
f=flns

fgroups = ftext.split("\n\n")
if len(fgroups)>1:
    fgs = [g.split("\n") for g in fgroups]
    fgns = [lmap(ints,g) for g in fgs]

try: xs = lmap(int,f)
except Exception: pass
try: xss = lmap(ints,f)
except Exception: pass

tot=0
d=defaultdict(int)
ins = []
for c in flns[0].split():
    assert c.startswith("[") and c.endswith("]")
    i=c[1:-1]
    if i=="bksp":
        ins.append(lambda x:x//10)
    elif i=="oct":
        ins.append(lambda x:int(oct(x)[2:]))
    elif i.startswith("*"):
        ins.append((lambda n: (lambda x:x*n))(int(i[1:])))
    elif i.startswith("/"):
        ins.append((lambda n: (lambda x:x//n))(int(i[1:])))
    elif "->" in i:
        a,b = i.split("->")
        print(a,b)
        ins.append((lambda n,m: (lambda x:int(str(x).replace(n,m)) ) )(a,b))
    else:
        assert len(i)==1
        ins.append((lambda n: (lambda x:x*10+n))(int(i)))
    #else:
    #    print(i)
    #    assert False
s={0}
print(ins)
k = len(s)
ols = 0
while ols!=(ols:=len(s)):
    ns ={0}
    for op in ins:
        for x in s:
            j=op(x)
            if j<=9999:
                ns.add(j)
    s=ns
tot=sum(s)
print(s)
print(tot)






























