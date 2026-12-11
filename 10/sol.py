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
        #print(p)
        return [p+x for x in ods if d[p+x]!="#"]
    return ns

from heapq import heappush,heappop

def dj(starts,pths,done=None):
    """
Djikstra's algorithm. given an initial vertex and a function from nodes to lists of neighbours with distances,
return a dictionary of shortest paths from the initial vertex.
"""
    seen=set()
    pq = [(0,start) for start in starts]
    results={}
    while pq:
        k,x = heappop(pq)
        results[x]=k
        if done and done(x):
            return results
        if x not in seen:
            seen.add(x)
            for d,y in pths(x):
                if y not in seen:
                    heappush(pq,(k+d,y))
    return results
import itertools


def findpath2(d):
    def ns(ps):
        #print(p)
        l=[]
        for x in ods:
            yield tuple([(p+x if d[p+x]!="#" else p) for p in ps]) 
        #return [tuple([p+x for p in ps]) for x in ods if d[p+x]!="#"]
    return ns
def bfs(d,init):
    neighbs = findpath(d)
    hh = dj([k for k in d if d[k]=="S"],(lambda x:[(1,y) for y in neighbs(x)]))
    def h(pts):
        """ lower bound on number of steps left"""
        return max(hh[x] for x in pts)
    frontier=[(h(init),0,init)] # h,-distance,
    print(frontier)
    #seen=set(frontier)
    i=0
    dists={init:0}
    def ns(xs):
        #return map(tuple,itertools.product(*map(neighbs,xs)))
        return map(tuple,itertools.product(*map(neighbs,xs)))
    ns = findpath2(d)
    print("ns",list(ns(init)))
    while len(frontier):
        (hx,d,x)=heappop(frontier)#[i]
        #print(x)
        #print(x)
        for k in ns(x):
            if k not in dists or dists[k]<d-1:
                dists[k]=d-1
                hv = h(k)
                if hv==0:
                    print("r",d)
                    return 1-d
                    
            #if k not in seen:
                heappush(frontier,(hv-(d-1),d-1,k))
                #frontier.append()
                #seen.add(k)
        i+=1
tot=1
for d in ds:
    ss = tuple([k for k in d if d[k]=="@"])
    print(ss)
    t=bfs(d,ss)
    print(t)
    tot*=t

scores = []

print(21*16*34)
print(tot)
























