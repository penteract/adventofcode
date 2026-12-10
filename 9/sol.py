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
    def var(self):
        return z3.Int("p"+str(self[0])+","+str(self[1]))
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

st={x:x for x in d}

def prgrid(d):
    for y in range(int(min(x[1] for x in d)),  int(max(x[1] for x in d ))+1):
        print()
        for x in range(int(min(x[0] for x in d)),int(max(x[0] for x in d )+1)):
            print(d[x,y] if (x,y) in d else "?",end="")
    print("\n")
def ufdsget(x,st=st):
    k = st[x]
    if k==x:
        return x
    else:
        k=ufdsget(k,st)
        st[x]=k
        return k

def ufdsjoin(x,y,st=st):
    st[ufdsget(x,st)]=ufdsget(y,st)
origd={k:v for k,v in d.items()}
def check(pt,rec=True):
    if rec:
        return None
    if pt==(1,0):
        print("1,0",pt,d2[pt])
        print("ufds",ufdsget(pt),ufdsget(pt+(0,1)))
    if rec and (sum(len(x) for x in d2[pt])<=checked[pt]) :
        return None
    sin,sex = d2[pt]
    for dr in all_dirs:
        if pt+dr not in d2:
            sex.add(dr)
        elif dr not in sin and ufdsget(pt+dr)==ufdsget(pt):
            sex.add(dr)
    if origd[pt]==".":
        if pt==(1,0):print("1,0",pt,d2[pt])
        if len(sin)==2 and len(sex)!=2:
            sex = all_dirs-set(sin)
            d2[pt][1] = sex
            for dr in sex:
                if pt+dr in d2:
                    d2[pt+dr][1].add((-1)*dr)
        elif len(sex)==2 and len(sin)!=2:
            sin = all_dirs-set(sex)
            d2[pt][0] = sin
            for dr in sin:
                if (0,0) not in [pt,pt+dr]:
                    ufdsjoin(pt,pt+dr)
                d2[pt+dr][0].add((-1)*dr)
    checked[pt]=sum(len(x) for x in d2[pt])
    for dr in list(sin):
        if pt==(1,0):print(pt,dr)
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
for x in d:
    if d[x]=="." and ts(d2[x][0]) in kinv:
        d[x]=kinv[ts(d2[x][0])]
prgrid(d)
for p in d:
    for dr in d2[p][0]:
        if (0,0) not in [p,p+dr]:
            if ufdsget(p)!=ufdsget(p+dr):
                ufdsjoin(p,p+dr,st)
                d2[p+dr][0].add((-1)*Pt(dr))
r=""
l=str(d2[2,0])
print(d[1,0],d2[1,0])
for pt in d2:
    check(pt,False)
    l=str(d2[2,0])
    if r!=l:
        print(pt,d2[2,0])
        r=l
for x in d:
    if x[0]>3 or x[1]>3:
        continue
    if d[x]=="." and ts(d2[x][0]) in kinv:
        d[x]=kinv[ts(d2[x][0])]
prgrid(d)
#exit()

for pt in d2:
    check(pt,False)


if True:
    tot=0
    nt=1
    while nt>tot:
        for pt in d2:
            check(pt,False)
        tot=nt
        nt=0
        for (x,y),(a,b) in d2.items():
            nt+=tms[ts(a)]*(1+1000*x+y)
    print(d2,file=open(fname+".tmp-b",mode="w"))
#d2 = eval(open(fname+".tmp").read())
d2 = {Pt(k):[set(map(Pt,v1)),set(map(Pt,v2))] for k,(v1,v2) in d2.items()}
for x in d:
    if d[x]=="." and ts(d2[x][0]) in kinv:
        d[x]=kinv[ts(d2[x][0])]
prgrid(d)
nt=0
for (x,y),(a,b) in d2.items():
    nt+=tms[ts(a)]*(1+1000*x+y)
print(nt)

print(ufdsget((0,1)),ufdsget((0,0)))

for p in d:
    for dr in d2[p][0]:
        if (0,0) not in [p,p+dr]:
            ufdsjoin(p,p+dr,st)
#print(ufdsget((67,139))==ufdsget((68,139)))
#print(ufdsget((0,1)),ufdsget((0,0)))
tot=0
nt=1
while nt>tot:
    print("l")
    #print(d2[68,139])
    #if ufdsget((67,139))==ufdsget((68,139)):
        #print("breaking")
        #break
    for pt in d2:
        for dr in d2[pt][0]:
            if (len(dr)!=2):
                print("!")
                assert False
    for pt in d2:
        check(pt,False)
        #if ufdsget((67,139))==ufdsget((68,139)):
            #print(pt,"!")
            #break
    tot=nt
    nt=sum(sum(len(x) for x in v) for v in d2.values())
    z=0
    for (x,y),(a,b) in d2.items():
        z+=tms[ts(a)]*(1+1000*x+y)
print(d2,file=open(fname+".tmp2",mode="w"))

for p,(a,b) in d2.items():
    if d[p]=="." and ts(a) in kinv:
        d[p]=kinv[ts(a)]
print(ufdsget((0,1)),ufdsget((0,0)))
#if fname=="input1":
#    d[6,6]="|"
#    d[6,5]="7"
prgrid(d)
nt=0
# tms[ts(a)]
for (x,y),(a,b) in d2.items():
    if d[x,y] in k:
        nt+=tms[k[d[x,y]]]*(1+1000*x+y)
    if d[x,y]==".":
        #print(x,y)
        pass
print(nt,"don't")


import z3
sz = len(d2) - len([x for x in d.values() if x=="#"])
wid=len(flns[0])
slv = z3.Solver()
slv.add(Pt([1,0]).var()==sz-1) # don't worry about the edge (0,0)-(1,0) # assumes d[0,0]!="#"
slv.add(Pt([0,1]).var()==1)
for p in d2:
    p=Pt(p)
    sin,sex = d2[p]
    v=p.var()
    if d[p]!="#" and p!=(0,0):
        if p!=(1,0):
            slv.add(z3.Or(
                (p+dr).var() == p.var()+1 for dr in all_dirs if (dr not in sex and p+dr in d2)
                ))
            slv.add(z3.Or(
                (p+dr).var()+1 == p.var() for dr in all_dirs if (dr not in sex and p+dr in d2)
                ))
#print(slv)
print(slv.check())
m = slv.model()


vals = {}
for k in m:
    vals[tuple(map(int,str(k)[1:].split(",")))] = m[k].as_long()

for p in d:
    if d[p]=="." :
        for dr in all_dirs:
            if p+dr in vals and abs(vals[p+dr]-vals[p])==1:
                d2[p][0].add(dr)




nt=0
for (x,y),(a,b) in d2.items():
    nt+=tms[ts(a)]*(1+1000*x+y)
print(nt)












