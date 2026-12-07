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

d=defaultdict(set)
for y,line in enumerate(flns):
    ins = ints(line)
    k = ins[0]
    for j in ins[1:]:
        d[k].add(j)
        d[j].add(k)

#print(sorted(d.items(),key=lambda x:len(d[x[0]])))
s=sorted(d.items(),key=lambda x:len(d[x[0]]))
c1 = s[0][0]
c2 = s[2][0]
c3 = s[1][0]
sets= [{x[0]} for x in s[:4]]
poss = [{},{}]
print(sets)
cn=0
for i in range(int(2*(len(d)**0.5)+1)):
    for i in range(2):
        for x in sets[i]:
            if x not in poss[i]:
                poss[i][x]=cn
    cn+=1
    ns = [set() for x in sets]
    for s,ss in zip(sets,ns):
        for x in s:
            for y in d[x]:
                ss.add(y)
    sets = ns
def geth(j):
    return poss[0][j],poss[1][j]
def getp(j):
    a,b = geth(j)
    return -((a+b)//2)+33+47 , -((a-b)//2)+16+30

p1 = (getp(1))
p2 = (getp(2))
p3=(getp(3))
print(getp(1))
print(getp(2))
print(getp(3))
print(getp(2026))
#print(sets[0].intersection(sets[1]).intersection(sets[2]))        
#print(sets[0].intersection(sets[1]).intersection(sets[2]).intersection(sets[3]))
#print(list(sets[0].intersection(sets[1]).intersection(sets[2]).intersection(sets[3]))[0])






























