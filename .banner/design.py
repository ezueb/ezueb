from life import *
R=flipx
LANES=[
 (R(LWSS), 0, [6, 30, 52]),        # right
 (MWSS,    7, [14, 46, 70]),       # left
 (R(HWSS),16, [2, 40]),            # right
]
def run():
    a=build(LANES); s=[a]
    for _ in range(160): s.append(step(s[-1]))
    return s
if __name__=="__main__":
    s=run(); pops=[int(x.sum()) for x in s]
    print("loops:", np.array_equal(s[0],s[160]), "pop min/max", min(pops), max(pops))
    rows=sorted(set(np.argwhere(np.any(np.array(s),0))[:,0])); print("rows used",rows)
