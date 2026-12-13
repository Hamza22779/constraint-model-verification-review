"""Run with Python 3.9+ from any directory. No external packages or network access."""
import csv,re,subprocess,sys,tempfile,shutil
from collections import Counter
from pathlib import Path
base=Path(__file__).resolve().parents[1]
def read(name):
    with (base/(name+'.csv')).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def ids(rows):return {r['ID'] for r in rows}
main={r['ID'] for r in read('data/evidence') if r['Role']=='main'}
seen=set();eids=set();expressions=set();rows=0
for i,y in enumerate(read('data/query_yield')):
    key='searches/S'+str(i)
    a=read(key);hits=ids(a)&main
    query=(base/(key+'.txt')).read_text(encoding='utf-8')
    terms={z.strip().strip('"').lower() for g in re.findall(r'TITLE-ABS-KEY\(([^)]+)\)',query) for z in g.split(' OR ')}
    assert [len(terms),len(a),len(hits),len(hits-seen)]==[int(y[c]) for c in ['Expressions','Rows','Main','New main']]
    seen.update(ids(a));eids.update(r['EID'] for r in a);expressions.update(terms);rows+=len(a)
assert (rows,len(eids),len(seen),len(expressions))==(971,777,776,70)
s=read('data/screening');assert seen==ids(s) and len(s)==776
assert Counter(r['Code'] for r in s)=={r['Code']:int(r['Count']) for r in read('data/screening_codes')}
b=read('data/assessment');u=ids(read('data/unavailable'))
sc={r['ID'] for r in b if r['Stream']=='Scopus'}
assert len(sc)==259 and len(u)==38 and not sc&u and (sc|u)<=seen
assert len(b)==len(ids(b))==286
assert Counter(r['Code'] for r in b)=={r['Code']:int(r['All']) for r in read('data/assessment_codes')}
assert len(main)==87 and len(main&seen)==82
e=read('data/evidence')
assert Counter(r['Role'] for r in e)==dict(main=87,support=62,extension=7)
assert ids(e)=={r['ID'] for r in b if r['Code'] not in ['B','X']}
a=read('data/affiliations');assert ids(a)==main
locations=[k for r in a for k in r['Locations'].split('; ') if k]
assert (len(locations),len(set(locations)))==(101,25)
assert Counter(r['Verdict'] for r in read('data/cases'))==dict(Supported=8,Refuted=5,Open=11)
print('Selection, search membership, geography and case counts reproduced.')
with tempfile.TemporaryDirectory() as tmp:
    for name in ['checks.py','decision.py','equations.py']:
        f=shutil.copy(base/'code'/name,tmp)
        subprocess.run([sys.executable,f],check=True)
print('Finite examples and partial bounds checks passed.')
