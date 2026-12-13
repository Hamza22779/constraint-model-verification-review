"""Independent finite checks of displays 1–6. Standard Python only."""
from itertools import product
def project(rows):
    return {x for x,aux in rows}
space=list(product('ABC',range(2)))
models=[{z for z,b in zip(space,mask) if b} for mask in product([0,1],repeat=6)]
for c,r in product(models,repeat=2):
    C,R=map(project,(c,r))
    extra,missing=C-R,R-C
    # Evaluate quantified queries from raw relation tables.
    def witnesses(t,s):
        return {x for x in 'ABC' if any((x,j) in t for j in range(2))
                and not any((x,j) in s for j in range(2))}
    assert extra==witnesses(c,r) and missing==witnesses(r,c)
    assert (not (extra or missing))==(C==R)
    assert len(extra|missing)==len(C)+len(R)-2*len(C&R)
# Each integer overlap corresponds to four nonnegative paired cell counts.
possible=[b for b in range(102) if min(b,75-b,66-b,101-75-66+b)>=0]
assert possible==list(range(40,67))
# For all partially observed pairs, find every attainable count by completion.
for raw in product([0,1,None],repeat=6):
    fixed=[(x,y) for x,y in zip(raw[::2],raw[1::2]) if None not in (x,y)]
    d=sum(x!=y for x,y in fixed)
    a=len(fixed)-d
    counts=set()
    for vals in product(*[[0,1] if v is None else [v] for v in raw]):
        counts.add(sum(x!=y for x,y in zip(vals[::2],vals[1::2])))
    assert counts==set(range(d,3-a+1))
print('Equations 1–6 passed for 4,096 ordered model pairs, 27 overlap values and 729 observation patterns.')
