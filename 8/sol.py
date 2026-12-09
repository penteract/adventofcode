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


try: xs = lmap(int,f)
except Exception: pass
try: xss = lmap(ints,f)
except Exception: pass

tot=0
d=defaultdict(int)

seed = flns[0].split()[-1]
st = int(flns[1].split()[-1])
ln = int(flns[2].split()[-1])


i = st+ln-1 # index we care about
k = st+ln-1-len(seed)
print("a")
def getc(i,seed):
    """get character i"""
    print(i)
    l = len(seed)
    if i<l:
        return seed[i]
    tri = i-l+1#inverse triangle (n*n+n)/2 -tri=0
    j = int((2*tri)**0.5)
    print("tri",tri)
    while (j*(j+1))//2>=tri:
        j-=1
    print("j",j)
    #at step j+1, position i is created by reversing seed[j:j+(j+1)]
    tri -= (j*(j+1))//2
    return getc(j+j+1-tri,seed)

for i in range(9):
    print( getc(i,seed))
#print("".join(getc(i,seed) for i in range(30)))

print("".join(getc(i,seed) for i in range(100000000000000+st-1,100000000000000+st+ln-1)))
"""
i=0
j=1
print(st+ln+1)


while len(seed)<st+ln+1:
    seed=seed+"".join(reversed(seed[i:i+j]))
    print(seed)
    i+=1
    j+=1

print(seed[st-1:st+ln-1])



"""


























