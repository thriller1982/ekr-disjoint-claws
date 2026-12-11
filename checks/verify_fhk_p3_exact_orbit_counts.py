"""Actual independent-set enumeration checks projected multiplicities/stars.
The Nagy theorem, not any finite set census, proves the uniform EKR bound."""
from itertools import combinations,product
from collections import Counter,defaultdict
from math import comb
from random import Random


def real(m,r):
    choices=((0,),)
    options=[0,1,2,4,5] # empty, two leaves, middle, both leaves
    return [sum(s<<(3*i)for i,s in enumerate(T))for T in product(options,repeat=m)
            if sum(s.bit_count()for s in T)==r]


def shift(F,a,b):
    out=set()
    for s in F:
        if s>>b&1:
            t=s^(1<<b)^(1<<a)
            if t not in F:
                out.add(t)
                continue
        out.add(s)
    return out



def set_star_for_check(m,S):
    # Cheap genuine original graph validation in the main witness; S
    # is not rebuilt for each member when this wrapper checks membership.
    return Membership(m)


class Membership:
    def __init__(self,m):self.m=m
    def __contains__(self,s):
        return all(((s>>(3*i))&7)in (0,1,2,4,5)for i in range(self.m))

if __name__=='__main__':
    N=0;R=Random(2112)
    for m in range(1,9):
        leaves=sum(5<<(3*i)for i in range(m))
        for r in range(1,m+1):
            S=real(m,r);N+=len(S)
            per=Counter(x&leaves for x in S)
            for b,v in per.items():
                o=sum(bool(b&(5<<(3*i)))for i in range(m))
                assert v==comb(m-o,r-b.bit_count())
            e=Counter((b.bit_count(),sum(b&(5<<(3*i))==(5<<(3*i))for i in range(m)))for b in per)
            for (k,p),v in e.items():
                z=k-2*p
                assert v==comb(m,p)*comb(m-p,z)*2**z
            cs=sum(x&1!=0 for x in S)
            assert cs==sum(v for b,v in per.items()if b&1)
            # Exact inverse-compression witness at any center set.
            if r>=2:
                for g in S:
                    if g&2:
                        q=5
                        for i in range(1,r-1):
                            q|=(((7<<(3*i))&~g)&-((7<<(3*i))&~g))
                        assert q.bit_count()==r and not q&g and q in set_star_for_check(m,S)
            if m<=5:
                for _ in range(14):
                    pool=S[:];R.shuffle(pool);F=set()
                    for s in pool:
                        if all(s&a for a in F):F.add(s)
                    k=len(F)
                    for i in range(m):F=shift(F,3*i,3*i+1)
                    assert len(F)==k and all((a&b&leaves)for a,b in combinations(F,2))
                    assert all(a&leaves for a in F)
    print('Exact actual rank instances through m=8:',N,'independent sets',flush=True)

