import numpy as np
W,H=80,25
def parse(rows): return [(x,y) for y,r in enumerate(rows) for x,c in enumerate(r) if c=='O']
LWSS=parse([".O..O","O....","O...O","OOOO."])
MWSS=parse(["...O..",".O...O","O.....","O....O","OOOOO."])
HWSS=parse(["...OO..",".O....O","O......","O.....O","OOOOOO."])
def flipx(p):
    m=max(x for x,_ in p); return [(m-x,y) for x,y in p]
def step(a):
    n=sum(np.roll(np.roll(a,dy,0),dx,1) for dy in(-1,0,1) for dx in(-1,0,1) if dx or dy)
    return ((n==3)|((n==2)&(a==1))).astype(np.uint8)
def place(a,p,x0,y0):
    for x,y in p: a[(y0+y)%H,(x0+x)%W]=1
def build(lanes):
    a=np.zeros((H,W),np.uint8)
    for pat,y0,xs in lanes:
        for x0 in xs: place(a,pat,x0,y0)
    return a
