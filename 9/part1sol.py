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
k = {
    "|":"UD",
    "-":"LR",
    "F":"DR",
    "F":"DR",
    "7":"DL",
    "L":"UR",
    "J":"UL"
    }
def ts(x):
    return tuple(sorted(x))
k = {a:ts(dirs[c] for c in k[a]) for a in k}
kinv = {b:a for a,b in k.items()}
all_dirs = set(dirs.values())
k2 = {a:(set(b),all_dirs-set(b)) for a,b in k.items()}#must_in, must_ex
k2["."] = (set(),set())
k2["#"] = (set(),all_dirs)
for y,line in enumerate(flns):
    ins = ints(line)
    for x,c in enumerate(line):
        d[Pt((x,y))]=c

d2 = {p:[set(mustin),set(mustout)] for p,c in d.items() for mustin,mustout in [k2[c]]}
flag=True
import sys
sys.setrecursionlimit(100000)
checked = defaultdict(int)
def check(pt,rec=True):
    if rec:
        return None
    if rec and (sum(len(x) for x in d2[pt])<=checked[pt]) :
        return None
    sin,sex = d2[pt]
    for dr in all_dirs:
        if pt+dr not in d2:
            sex.add(dr)
    print(pt)
    print(d[pt],d2[pt])
    if d[pt]==".":
        if len(sin)==2 and len(sex)!=2:
            sex = all_dirs-set(sin)
            d2[pt][1] = sex
        elif len(sex)==2 and len(sin)!=2:
            sin = all_dirs-set(sex)
            d2[pt][1] = sin
    checked[pt]=sum(len(x) for x in d2[pt])
    for dr in list(sin):
        neg = (-1)*dr
        assert pt+dr in d2
        d2[pt+dr][0].add(neg)
        check(pt+dr)
    for dr in list(sex):
        neg = (-1)*dr
        #assert pt+dr in d2
        if pt+dr in d2:
            d2[pt+dr][1].add(neg)
            check(pt+dr)
tms = defaultdict(int)
for x in """| takes 2 microseconds to print.
- takes 3 microseconds to print.
F takes 5 microseconds to print.
7 takes 7 microseconds to print.
L takes 11 microseconds to print.
J takes 13 microseconds to print.""".split("\n"):
    j=x.split()
    tms[k[j[0]]]= int(j[2])
for pt in d2:
    check(pt,False)
for pt in d2:
    check(pt,False)
for pt in d2:
    check(pt,False)
for pt in d2:
    check(pt,False)
for pt in d2:
    check(pt,False)
for pt in d2:
    check(pt,False)
for pt in d2:
    check(pt,False)
for pt in d2:
    check(pt,False)
for pt in d2:
    check(pt,False)
for pt in d2:
    check(pt,False)
tot=0
nt=1
while nt>tot:
    for pt in d2:
        check(pt,False)
    tot=nt
    nt=0
    for (x,y),(a,b) in d2.items():
        nt+=tms[ts(a)]*(1+1000*x+y)
print(tot)






























