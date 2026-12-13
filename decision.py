"""Small finite reference implementation for partial verification. Python 3. No solver dependencies."""
from itertools import product
from collections import Counter
from pathlib import Path
import csv
def assess(rows):
    # Input is a dictionary keyed by ALL visible decisions. None denotes an unresolved membership.
    d=a=0
    extra=[];missing=[]
    for x,(c,r) in rows.items():
        if c is None or r is None:continue
        if c==r:a+=1
        else:
            d+=1
            (extra if c else missing).append(x)
    u=len(rows)-a-d
    return dict(lower=d,upper=d+u,open_decisions=u,extra=extra,missing=missing,
                verdict='refuted' if d else 'open' if u else 'supported')
def test():
    symbols=list(product([False,True,None],repeat=2))
    records=[]
    for items in product(symbols,repeat=3):
        got=assess(dict(enumerate(items)))
        options=[[pair for pair in symbols[: ] if None not in pair and all(x is None or x==y for x,y in zip(row,pair))] for row in items]
        outcomes=[sum(c!=r for c,r in p) for p in product(*options)]
        assert min(outcomes)==got['lower'] and max(outcomes)==got['upper']
        assert got['verdict']==('refuted' if min(outcomes)>0 else 'supported' if max(outcomes)==0 else 'open')
        records.append([str(items),min(outcomes),max(outcomes),got['verdict']])
    assert len(records)==729
    with open(Path(__file__).resolve().parent/'Partial_bounds.csv','w',newline='') as fh:
        w=csv.writer(fh);w.writerow(['Membership pairs (candidate, reference)','Min differences','Max differences','Verdict']);w.writerows(records)
    print('All patterns',Counter(i[-1] for i in records))
    ex=assess(dict(enumerate([(1,1)]*5+[(1,0),(0,None),(None,None)])))
    assert (ex['lower'],ex['upper'])==(1,3)
    # Wrong existential witness versus correct extension check for a hidden Boolean bit.
    assert any(not (u==0) for u in [0,1]) and not (not any(u==0 for u in [0,1]))
    # Two soft clauses with exchanged weights
    assert [max(w) for w in [(2,1),(1,2)]]==[2,2]
    assert [w.index(max(w)) for w in [(2,1),(1,2)]]==[0,1]
    paired=[(b,75-b,66-b,101-75-66+b) for b in range(102) if min(75-b,66-b,101-75-66+b)>=0]
    assert paired[0]==(40,35,26,0) and paired[-1]==(66,9,0,26)
    print('Extreme paired tables',paired[0],paired[-1])
if __name__=='__main__':test()
