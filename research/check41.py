"""Round 41. Run from repo root with assertions enabled."""
from fractions import Fraction as F
from math import lcm, factorial, comb, gcd
from collections import Counter
from sympy import Integer, Matrix, eye, symbols, factor, cancel, Poly, factorint, Rational
from check38 import shifted_rows
from check39 import bracket, delta_interval

m,z=symbols('m z')
l=m+1
P=eye(3); P[0,2]=1
U=Matrix([[m+2,-9*m*l,0],[0,l,0],[0,3*l*(l+1),l*(l+1)]])
V=Matrix([[918*m*m+1372*m+494,612*m*m+762*m+228,408*m*m+408*m+102],
 [81*m*m+120*m+43,54*m*m+67*m+20,36*m*m+36*m+9],
 [198*m*m+288*m+102,132*m*m+162*m+48,88*m*m+88*m+22]])*P.inv()
assert factor(U.det())==l**2*(l+1)**2
def vp(x,p):
    if not x:return float('inf')
    a,b=map(int,x.as_numer_denom())
    v=0
    while a%p==0:a//=p;v+=1
    while b%p==0:b//=p;v-=1
    return v

def carries():
    lo,hi=delta_interval(1023)
    scale=10**410
    lo,hi=F(lo*scale//1,scale),F(hi*scale//1+1,scale)
    assert 0<lo<hi
    L=60
    M=P*Matrix(shifted_rows(3)).cofactor_matrix()*L/factorial(3)**4
    hist=Counter()
    wedge=Counter()
    local=Counter()
    print('m t D!=0 closedToy!=0 strictToy!=0 p:[vD1,vD2,vD3]/vStrictToy(min)')
    for n in range(3,62):
        assert all(t.is_Integer for t in M)
        if n in (4,12,61):
            assert M==P*Matrix(shifted_rows(n)).cofactor_matrix()*L/factorial(n)**4
        Y=[];toy=[];strict=[]
        K=n**4
        for h,s in enumerate((1,-1,1)):
            r=-s*int(M[h,2])
            a,b=sorted((r*lo,r*hi))
            left,right=bracket(a,K)
            assert left<a<b<right and (left,right)==bracket(b,K)
            Y.append(s*left)
            # Rational toy x=1/2, both conventions at a node.
            q=F(r,2); d=q.denominator
            j=K if d==1 or K%2 else K-1
            prev=q-F(1,d*j)
            assert prev.denominator==j and d+j>K
            toy.append(s*q);strict.append(s*prev)
        cols=Matrix.hstack(*map(Matrix,(Y,toy,strict)))
        # Cofactors in order Z, -Delta, -R. All tests are exact.
        Delta,Z=-M[:,1],M[:,0]
        g=gcd(*map(int,Delta))
        C=comb(2*n,n)**2//(n+1)
        assert (L**2*C)%g==0 and M.det()==L**3*C**2
        den=lcm(*(y.denominator for y in Y))
        omega=Delta.cross(cols[:,0]+Z)
        assert all(x.is_Integer for x in omega*den/g)
        prime=len(factorint(2*n+1))==1 and factorint(2*n+1).get(2*n+1)==1
        wedge[prime,not omega.is_zero_matrix]+=1
        if n>3:
            D=u*cols-t*v*old
            assert D[:,1].is_zero_matrix
            stats=[]
            for p in factorint(t):
                vals=[vp(x,p) for x in D[:,0]]
                hist[min(vals)]+=1
                if p>=5:
                    assert all(x%p==0 for x in M)
                    raw=min(vp(x,p) for x in omega)
                    cleared=raw+vp(Integer(den),p)
                    reduced=cleared-vp(Integer(g),p)
                    assert cleared>=1 and reduced>=0
                    local[raw<1,reduced==0]+=1
                    if raw<1:print("raw exception (layer,p,raw,cleared,reduced)",n,p,raw,cleared,reduced)
                stats.append((p,vals,min(vp(x,p) for x in D[:,2])))
            print(n-1,t,*[int(not D[:,i].is_zero_matrix) for i in range(3)],stats)
        old=cols
        u,v=U.subs(m,n),V.subs(m,n)
        L2=lcm(L,2*n+1,2*n+2)
        t=L2//L;L=L2
        M=u.inv()*t*v*M
    print('local p>=5 (raw<1,reduced=0)',local)
    print('jump histogram',hist)
    print('m=3..61 (2m+1 prime, Omega nonzero)',wedge)

if __name__=='__main__':
    carries()

def prototypes():
    from itertools import combinations_with_replacement
    from sympy import zeros, prod, binomial
    def scan(name,A):
        # Cyclic observation rows. Nonzero determinant at 3 certifies
        # full rank over Q(m). Triangular flags hold symbolically.
        h=A.rows
        assert A.is_upper and A.det()!=0
        row=eye(h).row(0);rows=[]
        for i in range(h):
            rows.append(row)
            row=row.subs(m,m+1)*A
        B=Matrix.vstack(*rows)
        assert B.subs(m,3).det()!=0
        assert A[1:,0].is_zero_matrix and A[2:,:2].is_zero_matrix
        print(name,'formal order',h,'flag 1,2; diagonal',A.diagonal())
    J=Matrix([[l,-1,0],[0,l,-1],[0,0,1]])
    for d in range(3):
        B=eye(4)
        B[1:,1:]=J.subs(m,m+d)
        B[0,0]=l+d;B[0,1]=-1
        scan('xyz shift '+str(d),B)
        for a0 in (1,2):
            B[0,0]=-a0;B[0,1]=1
            scan('pole '+str((d,a0)),B)
    pairs=list(combinations_with_replacement(range(3),2))
    Q=zeros(6)
    for h,(i,j) in enumerate(pairs):
        for k in range(3):
            for b in range(3):
                Q[h,pairs.index(tuple(sorted((k,b))))]+=J[i,k]*J[j,b]
    scan('I squared',Q)
    W=(P.inv()*U.inv()*V*P).applyfunc(cancel)
    detT=4*l**5*(2*m+1)**2/(m+2)
    T=(W.inv().T*detT/l**4).applyfunc(cancel)
    assert cancel(T.det()-detT)==0
    for A,h,d,root,mult in [(T,0,3,27,2),(W,2,2,729,1),(W,2,-1,Rational(16,27),2)]:
        rows=[eye(3).row(h)]
        for i in range(3):
            rows.append((rows[-1].subs(m,m+1)*A).applyfunc(cancel))
        C=Matrix.vstack(*rows)
        coeff=[cancel((-1)**i*C.extract([j for j in range(4) if j!=i],range(3)).det(method='domain-ge')*prod((m+b)**d for b in range(1,i+1))) for i in range(4)]
        assert coeff[3]!=0
        data=[tuple(Poly(v,m) for v in c.as_numer_denom()) for c in coeff]
        top=max(a.degree()-b.degree() for a,b in data)
        sig=factor(sum(a.LC()/b.LC()*z**(3-i) for i,(a,b) in enumerate(data) if a.degree()-b.degree()==top))
        assert not cancel(sig/(z**(1 if d==-1 else 0)*(1-root*z)**mult)).has(z)
        print('factorial slope',d,'ODE leading polynomial up to z powers',sig,'slit radius',4/Rational(root))
    # Conditional rational change of basis in control41.md.
    u,v,k,t,a,e,b=symbols('u v k theta gamma e sigma')
    R,D,Z=eye(3).columnspace()
    r=v*R+D
    delta=k*r-b*R
    zz=Z+u*R-t*delta
    assert factor(Matrix.hstack(r,delta,zz).det())==b
    assert (a*r+t*delta+zz-((u+v*a)*R+a*D+Z)).applyfunc(cancel)==zeros(3,1)
    assert (delta-(k-b/(e+v))*r-b/(e+v)*(D-e*R)).applyfunc(cancel)==zeros(3,1)
    print('basis, eta and E identities verified')
    print('det U at 1,2,3',[U.det().subs(m,i) for i in (1,2,3)])

if __name__=='__main__':
    prototypes()
