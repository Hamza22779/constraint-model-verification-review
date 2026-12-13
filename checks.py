"""Exact finite illustrations. Standard library only. No benchmark or LLM data."""
from itertools import product,combinations
from collections import Counter
from pathlib import Path
import csv
def sets(u):
 return [frozenset(v) for j in range(len(u)+1) for v in combinations(u,j)]
def verdict(extra,missing):
 # SAT must be a checked witness in the common domain
 if 'SAT' in [extra,missing]:return 'refuted'
 if extra==missing=='UNSAT':return 'supported'
 return 'open'
def run():
 stats=[]
 def add(test,pairs,pred,bad,expect):
  a=[p for p in pairs if pred(*p)];b=[p for p in a if bad(*p)]
  assert (len(a),len(b))==expect,(test,len(a),len(b))
  stats.append([test,len(a),len(b)])
 X=range(3);U=sets(X);pairs=list(product(U,repeat=2))
 add('Same SAT status / different feasible sets',pairs,lambda c,r:bool(c)==bool(r),lambda c,r:c!=r,(50,42))
 add('Same solution count / different feasible sets',pairs,lambda c,r:len(c)==len(r),lambda c,r:c!=r,(20,12))
 add('Candidate implies reference / missing valid decisions',pairs,lambda c,r:c<=r,lambda c,r:bool(r-c),(27,19))
 add('Nonempty candidate implies reference / missing decisions',pairs,lambda c,r:c and c<=r,lambda c,r:bool(r-c),(19,12))
 add('Both differences empty / different feasible sets',pairs,lambda c,r:not(c-r or r-c),lambda c,r:c!=r,(8,0))
 # One extra Boolean auxiliary per model. Existential projection, independent names
 Z=sets(list(product(X,range(2))));P=list(product(Z,repeat=2))
 project=lambda a:{x for x,y in a}
 add('Equal projections / different raw relations',P,lambda c,r:project(c)==project(r),lambda c,r:c!=r,(1000,936))
 for c,r in P:
  extra={x for x,y in c if all((x,z) not in r for z in range(2))}
  assert extra==project(c)-project(r)
  assert (project(c)==project(r))==(not extra and not(project(r)-project(c)))
 # Distinct constraint goals with the same base and one added constraint
 add('At least one witness retained / strict restriction',pairs,lambda b,t:bool(b&t),lambda b,t:(b&t)!=b,(37,18))
 for b,t in pairs:assert (not b-t)==(b&t==b)
 cost=list(product(range(3),repeat=3));Q=list(product(cost,repeat=2))
 opt=lambda f:{i for i in X if f[i]==min(f)}
 order=lambda f:{(i,j) for i in X for j in X if f[i]<=f[j]}
 for c,r in Q:
  assert order(c)!=order(r) or opt(c)==opt(r)
  assert opt(c)==opt(r) or any((i in opt(c))!=(i in opt(r)) for i in X)
 # Independent counts for min level with k larger values: ((k+1)^3-k^3)^2 pairs.
 # Same min and same minimizers: sum over k of 3*k^4 + 3*k^2 + 1 = 69.
 # Same minimizers: 3*5^2 + 3*3^2 + 3^2 = 111. Same order: 9 + 6*9 + 6 = 69.
 assert sum(((k+1)**3-k**3)**2 for k in X)==411 and sum(3*k**4+3*k**2+1 for k in X)==69
 add('Equal minimum value / different minimizers',Q,lambda c,r:min(c)==min(r),lambda c,r:opt(c)!=opt(r),(411,342))
 add('Same minimizers / different order',Q,lambda c,r:opt(c)==opt(r),lambda c,r:order(c)!=order(r),(111,42))
 statuses=['SAT','UNSAT','unknown','timeout','error']
 tally=Counter(verdict(a,b) for a,b in product(statuses,repeat=2))
 assert tally=={'refuted':9,'supported':1,'open':15}
 # Equal conjunction, unequal atom matches on binary variables
 grid=list(product(range(2),repeat=2))
 eq1=[{v for v in grid if v[j]==1} for j in (0,1)]
 eq2=[{v for v in grid if sum(v)==2},{v for v in grid if v[0]==v[1]}]
 assert set.intersection(*eq1)==set.intersection(*eq2)=={(1,1)}
 assert not all(any(a<=b for a in eq1) for b in eq2)
 with (Path(__file__).resolve().parent/'Finite_checks.csv').open('w',newline='') as f:
  w=csv.writer(f);w.writerow(['Condition / outcome of interest','Pairs meeting condition','Pairs also exhibiting outcome']);w.writerows(stats)
 print(*stats,sep='\n');print('Two-query status table',tally)
if __name__=='__main__':run()
