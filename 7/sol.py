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

pos = {}
delta = {}
mid = {}
import sympy
#xs = []
#ys = []
xys = [[],[]]
v = sympy.var
for y,line in enumerate(flns):
    ps = line.split()
    if "at" in ps:
        pos[ps[0]] = Pt(ints(ps[-1]))
        for i,x in enumerate(ints(ps[-1])):
            xys[i].append(v(ps[0])-x)
    elif "from" in ps:
        delta[ps[0]] = (ps[-1],Pt(ints(ps[2])))
        for i,x in enumerate(ints(ps[2])):
            xys[i].append(v(ps[0])-v(ps[-1])-x)
    elif "between" in ps:
        mid[ps[0]] = (ps[-3],ps[-1])
        for i in range(2):
            xys[i].append(v(ps[0])*2-v(ps[-1])-v(ps[-3]))
flag=True
while flag:
    flag=False
    for x in delta:
        if x not in pos:
            c,d =delta[x]
            if c in pos:
                pos[x]=pos[c]+d
                flag=True
    for x in mid:
        if x not in pos:
            c,d = mid[x]
            if c in pos and d in pos:
                pos[x]=0.5*(pos[c]+pos[d])
                flag=True
print(tot)
print(",".join(map(str,map(int,pos["SHOVEL"])) ))
#print(",".join(map(str,map(int,pos["X"])) ))
def solvelin(eqns):
    import sympy
    from sympy.solvers.solveset import linsolve
    es= [sympy.sympify(e) for e in eqns]
    sympy
    vs = list(set(y for x in es for y in x.free_symbols))
    r = linsolve(xys[0],vs)
    if len(r)!=1:
        import sys
        print("warning, not a single solution ("+str(len(r))+")",file=sys.stderr)
    return {k:v for k,v in zip(vs,list(r)[0])}

# why is solve so much slower than linsolve?
#xs = sympy.solve(xys[0])
xs = solvelin(xys[0])
print("half way done")
#ys = sympy.solve(xys[1])
ys = solvelin(xys[1])
print(",".join(map(str, [xs[v("X")],ys[v("X")]]) ))

























