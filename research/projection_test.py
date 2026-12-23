"""Adversarial projection check at n=m^3, varying signs, offsets and columns."""
from arithmetic import B
from cmf_gap_check import mul
from itertools import product
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def mv(A,u):return [dot(a,u) for a in A]
def det(u,v,w):
    return sum(u[i]*(v[i-2]*w[i-1]-v[i-1]*w[i-2]) for i in range(3))
def test():
    for m in [10,20,40,80,160,320,640]:
        n=m**3
        H=m//5
        I=[[1,0,0],[0,1,0],[0,0,1]]
        T=[I]
        for j in range(H):T.append(mul(T[-1],B(n+j)))
        count=mixed=0
        for a,b in sorted({(1,2),(1,H),(H-1,H),(H//2,H)}):
            for i in range(3):
                corners=[[0]*i+[1]+list(s) for s in product([-m,m],repeat=2-i)]
                # Normalize first nonzero entry to 1. Extremes suffice by multilinearity.
                triples=product(corners,[mv(T[a],u) for u in corners],[mv(T[b],u) for u in corners])
                vals=[det(*t) for t in triples]
                count+=len(vals)
                if min(vals)<=0<=max(vals):mixed+=1
        print('n',n,'H',H,'vertex tests',count,'boxes not certified',mixed)
if __name__=='__main__':test()
