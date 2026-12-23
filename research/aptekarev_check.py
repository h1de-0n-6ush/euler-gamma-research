"""Independent checks for aptekarev_gap.md. Run without -O."""
from fractions import Fraction as R
from math import comb, factorial, gcd, isqrt
from sympy import Matrix, symbols, simplify
def D(s):return 16*s-15
def U(s):return 128*s**3+40*s*s-82*s-45
def K(s):return s*s*(256*s**3-240*s*s+64*s-7)
def W(s):return s*s*(s-1)**2*(16*s+1)
def step(old,s):
    a,b,c=old
    return [b,c,(W(s)*a-K(s)*b+U(s)*c)/D(s)]
def check_t():
    s=symbols('s')
    a,b,c,d,e,f=symbols('a b c d e f')
    g,h=step([a,b,c],s)[-1],step([d,e,f],s)[-1]
    assert simplify(D(s)*(c*h-g*f)-(K(s)-W(s)*a/b)*(b*f-c*e)+W(s)*c/b*(a*e-b*d))==0
    # verify uniform lower bounds by shifting the variable
    from sympy import Poly
    for expr in [K(s)-W(s)-14*s**4*D(s),13*s**4*(s-1)**4*D(s)-W(s)*(2*s**3+4*s**2)]:
        assert all(u>0 for u in Poly(expr.subs(s,s+20),s).all_coeffs())
def values(N):
    H=[R(0)]
    for n in range(1,2*N+1):H.append(H[-1]+R(1,n))
    P=[];Q=[];A=[];b=[]
    for n in range(N+1):
        q=p=0
        for k in range(n+1):
            term=comb(n,k)**2*factorial(n+k)
            q+=term
            p+=term*(H[n+k]+2*H[n-k]-2*H[k])
        assert p.denominator==1
        p=int(p)
        P.append(p);Q.append(q);A.append(q//factorial(n));b.append(q//gcd(p,q))
        assert q%factorial(n)==0 and (p-3*H[n]*q)%factorial(n)==0
        if n>=3:
            for y in (P,Q):
                assert D(n-1)*y[n]==U(n-1)*y[n-1]-K(n-1)*y[n-2]+W(n-1)*y[n-3]
    return P,Q,A,b,H
def det(r,s):return r[1]*s[2]-r[2]*s[1]
def matrows(n,L):
    a,b,c=[1,0,0],[0,1,0],[0,0,1]
    yield a
    for s in range(n+2,n+2+L):
        a,b,c=([D(s)*x for x in b],[D(s)*x for x in c],
               [W(s)*x-K(s)*y+U(s)*z for x,y,z in zip(a,b,c)])
        yield a
if __name__=='__main__':
    check_t()
    N=300
    P,Q,A,b,H=values(N)
    L=25
    primes=[p for p in range(19,N+1) if all(p%k for k in range(2,isqrt(p)+1))]
    triples=local=forced=0
    for n in range(20,N-L+1):
        R0=list(matrows(n,L))
        g=1
        for j,row in enumerate(R0):
            if j:g*=D(n+j+1)
            assert sum(x*y for x,y in zip(row,Q[n:n+3]))==g*Q[n+j]
        for i in range(1,L):
            for j in range(i+1,L+1):
                t=det(R0[i],R0[j])
                assert t!=0
                triples+=1
        for p in primes:
            if p>n or n+L>=p*p or (16*n+17)%p==0:continue
            r=n%p
            if r+2>=p:continue
            assert any(A[n+i]%p for i in range(3))
            if (3*H[n//p].numerator)%p==0:continue
            zeros=[]
            for j in range(min(L+1,p-r)):
                assert (A[n+j]-A[r+j])%p==0
                if b[n+j]%p:
                    assert A[n+j]%p==0
                    zeros.append(j)
                local+=1
            if 0 in zeros:
                for i in zeros[1:]:
                    for j in zeros[1:]:
                        if j>i:
                            assert det(R0[i],R0[j])%p==0
                            forced+=1
    print('symbolic identities and bounds OK; finite sums through',N)
    print('triples',triples,'local cases',local,'forced determinants',forced)
