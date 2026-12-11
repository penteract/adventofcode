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
ds=[]
for txt in fgroups:
    d={}
    for y,line in enumerate(txt.split("\n")):
        ins = ints(line)
        for x,c in enumerate(line):
            d[x,y]=c
    ds.append(d)


def findpath(d):
    def ns(p):
        print(p)
        return [p+x for x in ods if d[p+x]!="#"]
    return ns

def bfs(d,init):
    neighbs = findpath(d)
    frontier=[init]
    seen=set(frontier)
    i=0
    dists={init:0}
    while i<len(frontier):
        x=frontier[i]
        print(x)
        for k in neighbs(x):
            if k not in dists:
                dists[k]=dists[x]+1
                
            #if k not in seen:
                frontier.append(k)
                #seen.add(k)
                if d[k]=="@":
                    return dists[k]
        i+=1
tot=1
for d in ds:
    ss = [k for k in d if d[k]=="S"]
    print(ss)
    t=sum(bfs(d,s) for s in ss)
    tot*=t

scores = []


print(tot)
























