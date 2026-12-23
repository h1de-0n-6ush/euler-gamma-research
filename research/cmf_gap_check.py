"""Finite tests for cmf_gap.md. No asymptotic claims rely on numerical fitting."""
from arithmetic import B,rows
from math import gcd
from fractions import Fraction
from sympy import Matrix,eye,diag,symbols,limit,oo
def check_limit():
    x=symbols('x')
    def F(x):return diag(1,x,x**2)
    G=F(x).inv()*Matrix(B(x))*F(x+1)/x**2
    L=G.applyfunc(lambda y:limit(y,x,oo))
    assert L==Matrix([[6,-8,3],[3,-3,1],[1,0,0]])
    N=L-eye(3)
    assert N**3==Matrix.zeros(3)
    assert [Matrix.hstack(u,N*u,N*N*u).det() for u in eye(3).columnspace()]==[8,-64,8]
def mul(A,T):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*T)] for row in A]
def test():
    H=Fraction(0)
    I=[[1,0,0],[0,1,0],[0,0,1]]
    den=[];d=[]
    for n,p,q in rows(500):
        if n:H+=Fraction(1,n)
        d.append((3*H).denominator)
        a,b,c=[abs(y)//gcd(x,y) for x,y in zip(p,q)]
        den.append((a,b,c))
        assert a*b*c%d[-1]==0
    checked=zero=0
    for n in list(range(1,481))+[1000,10000,100000,1000000,10**9]:
        T=[I]
        for j in range(20):
            T.append(mul(T[-1],B(n+j)))
        for i in range(3):
            x,y=(i+1)%3,(i+2)%3
            for a in range(1,20):
                for b in range(a+1,21):
                    val=T[a][x][i]*T[b][y][i]-T[a][y][i]*T[b][x][i]
                    if not val:
                        zero+=1
                        if zero<5:print('zero',n,i,a,b)
                    if n<=480:
                        assert val*den[n][i]*den[n+a][i]*den[n+b][i]%d[n]==0
                    checked+=1
    print('CMF determinants',checked,'zero',zero,'divisibility cases',480*3*190)
if __name__=='__main__':
    check_limit()
    test()
