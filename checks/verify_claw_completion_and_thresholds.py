"""Exact finite model/coefficient checks, not a proof of every family."""
from itertools import combinations, product
from collections import Counter
from math import comb

def C(n,k):
    return comb(n,k) if 0<=k<=n else 0

cases=0
for m in range(2,7):
    for sizes in [(2,)*m,(3,)*m,tuple(2+i%3 for i in range(m))]:
        owners={}
        n=0
        for i,d in enumerate(sizes):
            owners.update({j:i for j in range(n+1,n+d+1)})
            n+=d+1
        centres=set(range(n))-set(owners)
        c_owner={v:i for i,v in enumerate(sorted(centres))}
        for r in range(1,(m+3)//2+1):
            actual=Counter()
            for S in combinations(range(n),r):
                T=frozenset(v for v in S if v in owners)
                if {owners[v] for v in T}.isdisjoint(c_owner[v] for v in S if v in centres):
                    actual[T]+=1
            for s in range(r+1):
                for Q in combinations(owners,s):
                    Q=frozenset(Q)
                    assert actual[Q]==C(m-len({owners[v] for v in Q}),r-s)
                    if Q:
                        for z in set(owners)-Q:
                            q=actual[Q|{z}]
                            if q>actual[Q]:
                                assert 2*r==m+3 and s==1 and owners[next(iter(Q))]==owners[z]
                    cases+=1
print(f'PASS: {cases} real trace completion and local monotonicity checks')
