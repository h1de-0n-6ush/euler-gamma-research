"""Exact checks for the diagonal CMF. Run with Python 3.10+ and SymPy."""
from math import factorial, comb, gcd
from fractions import Fraction as F
from arithmetic import rows
def check_transfer():
    from sympy import symbols, Matrix
    from verify import n, M
    x=symbols('x')
    def w(n,x):
        return Matrix([x*x+(3*n-1)*x+3*n*n+1,1-3*n-x,1])
    def t(x):
        return Matrix([1-x,1,0])
    assert (M*w(n+1,x)-x*x*w(n,x+1)-(x+n+1)**3*t(x)+x*x*t(x+1)).expand()==Matrix.zeros(3,1)
    assert M.det().factor()==(n+1)**6

def finite(n,H):
    A=[0]*3
    C=[F(0)]*3
    for r in range(n+1):
        b=factorial(r)*comb(n,r)**3
        w=[r*r-(3*n-1)*r+3*n*n+1,1-3*n+r,1]
        dw=[2*r-3*n+1,1,0]
        s=3*(H[n-r]-H[n])-2*H[r]
        for j in range(3):
            A[j]+=b*w[j]
            C[j]+=b*(s*w[j]+dw[j])
    assert all(c.denominator==1 for c in C)
    return A,list(map(int,C))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def cross(a,b):return [a[i-2]*b[i-1]-a[i-1]*b[i-2] for i in range(3)]
def Mstep(v,n):
    a,b,c=v
    return [a+2*b+c,a*n**3+b*(1-3*n*n)+c*(3*n+2),3*a*(n*n-1)*(n*n+n+1)-b*(n+1)*(8*n*n+n+5)+6*c*n*(n+1)]
def check(N=400):
    H=[F(0)]
    V=[1,-1,0]
    hist=[]
    us=[[1,0,0],[0,1,0],[0,0,1],[1,-1,0],[3,-2,7]]
    for n,p,q in rows(N):
        if n:H.append(H[-1]+F(1,n))
        f=factorial(n)
        h=3*H[n]
        a,d=h.as_integer_ratio()
        assert gcd(*p,*q)*d==f
        assert all(b%f==0 for b in q)
        A=[b//f for b in q]
        C=[(b-h*c)/f for b,c in zip(p,q)]
        assert all(c.denominator==1 for c in C)
        C=list(map(int,C))
        if n<=90:assert (A,C)==finite(n,H)
        assert cross(C,A)==V
        for u in us:
            g=gcd(*cross(V,u))
            x,y=dot(A,u),dot(C,u)
            assert gcd(x,y)==g
            if g:
                b=x//g
                r=y//g
                e=gcd(d,b)
                j=gcd(e,a*(b//e)+r*(d//e))
                assert gcd(dot(p,u),dot(q,u))==f//d*g*e*j
        for m in range(1,n+1):
            v0,a0=hist[n-m]
            assert all((x-y)%m==0 for x,y in zip(V+A,v0+a0))
        hist.append((V,A))
        V=Mstep(V,n)
    print('Verified finite sums through 90, Smith and projection formulas and periods through',N)
if __name__=='__main__':
    check_transfer()
    check()
