import json, math, collections, itertools, sys
SIM='data/processed/killer/schema_v03/similarity'
S={o['key']:o for o in map(json.loads,open(f'{SIM}/hybrid/summaries.jsonl'))}
pairs={frozenset((p['X'],p['Y'])):p for p in map(json.loads,open(f'{SIM}/all_pairs.jsonl'))}
def grams(o):
    t=(o['라벨']+' ')*2+' '.join(o.get('성질',[]))*2+' '+o['요약']
    t=''.join(t.split())
    return collections.Counter(t[i:i+2] for i in range(len(t)-1))
V={k:grams(o) for k,o in S.items()}
df=collections.Counter(g for v in V.values() for g in v)
N=len(V)
W={k:{g:c*math.log(N/df[g]) for g,c in v.items()} for k,v in V.items()}
nrm={k:math.sqrt(sum(x*x for x in w.values())) for k,w in W.items()}
def cos(a,b):
    A,B=W[a],W[b]
    if len(A)>len(B):A,B=B,A
    return sum(x*B.get(g,0) for g,x in A.items())/(nrm[a]*nrm[b])
K=int(sys.argv[1])
cand=set()
for k in S:
    others=[j for j in S if j!=k and S[j]['종류']==S[k]['종류'] and frozenset((k,j)) in pairs]
    for j in sorted(others,key=lambda j:-cos(k,j))[:K]: cand.add(frozenset((k,j)))
llm={frozenset((p['X'],p['Y'])) for p in map(json.loads,open(f'{SIM}/hybrid/candidates.jsonl'))}
U=cand|llm
gold=[json.loads(l) for l in open(f'{SIM}/gold_pairs.jsonl')]
for name,C in (('lex',cand),('union',U)):
    r=[f"{c}:{sum(frozenset((g['X'],g['Y'])) in C for g in gold if g['gold']==c)}/{sum(g['gold']==c for g in gold)}" for c in 'ABC']
    byid={p['pair_id']:p for p in pairs.values()}
    pos=[o for o in map(json.loads,open(f'{SIM}/full/tile_H_03_07.jsonl')) if o['유사']]
    t=sum(frozenset((byid[o['pair_id']]['X'],byid[o['pair_id']]['Y'])) in C for o in pos)
    print(name,len(C),r,f'tile {t}/{len(pos)}')
if len(sys.argv)>2:
    byid={p['pair_id']:p for p in pairs.values()}
    with open(f'{SIM}/hybrid/candidates.jsonl','w') as f:
        for fs in sorted(U,key=lambda s:pairs[s]['pair_id']): f.write(json.dumps(pairs[fs],ensure_ascii=False)+'\n')
