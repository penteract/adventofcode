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
flns=[line.strip() for line in fgroups[-1].split("\n")[:-1]]
print(len(flns))
print(flns[-1])
l=[]
for g in fgroups[:-1]:
    p = g.split("\n")[1:]
    s=set()
    l.append([])
    for x,r in enumerate(p):
        for y,c in enumerate(r):
           if c=="#":
               s.add(pt(x-1,y-1))
    for i in range(4):
        l[-1].append(s)
        ss=set()
        for x in s:
            ss.add(x.left())
        s=ss
for r in l: print(r)
import z3
d={}
for i in range(50):
    for j in range(50):
        for k in range(len(l)*4):
            d[(i+1,j+1,k)] = z3.Bool("b"+str(i)+","+str(j)+"-"+str(k))
ks = []
for dx in range(-2,3):
    for dy in range(-2,3):
        #print(x,y,dx,dy)
        p=pt(dx,dy)
        for i in range(len(l)*4):
            for j in range(len(l)*4):
                if dx==0 and dy==0 and i==j:
                    continue
                if any(p+x in l[i//4][i%4] for x in l[j//4][j%4]):
                    ks.append((dx,dy,i,j))

w=12
h=5
tot=0
for ii,ln in  enumerate(flns):
    xs = ints(ln)
    w,h = xs[:2]
    xs=xs[2:]
    #print("#",ii)
    if w*h < sum(xs[i]*len(l[i][0]) for i in range(len(xs))):
        tot+=0
    else:
        tot+=1
        print( w*h, sum(xs[i]*len(l[i][0]) for i in range(len(xs))))
        print( w*h - sum(xs[i]*len(l[i][0]) for i in range(len(xs))))
        #print(l)
##    
##    slv = z3.Solver()
##    for x in range(1,w-1):
##        for y in range(1,h-1):
##            print(x,y)
##            for dx,dy,i,j in ks:
##                if (x+dx,y+dy,0) in d:
##                    slv.add(z3.Or(z3.Not(d[x,y,i]), z3.Not(d[x+dx,y+dy,j])))
##    #slv.push()
##    for k in range(len(l)):
##        slv.add(z3.Sum(z3.If(d[x,y,k*4+m],1,0) for x in range(1,w-1) for y in range(1,h-1) for m in range(4)) >= xs[k])
##    r = slv.check()
##    print(r)
##    tot+=(str(r)=="sat")
    #slv.pop()
    
##            for dx in range(-2,3):
##                for dy in range(-2,3):
##                    print(x,y,dx,dy)
##                    if (x+dx,y+dy,0) in d:
##                        for i in range(len(l)*4):
##                            for j in range(len(l)*4):
##                                if dx==0 and dy==0 and i==j:
##                                    continue
##                                slv.add(z3.Not(z3.And(d[x,y,i], d[x+dx,y+dy,j])))
print(tot)






























