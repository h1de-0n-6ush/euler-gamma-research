"""Round 42: integer transfer, rational enclosure and uniform-grid tests."""
from itertools import product
from math import factorial, gcd, lcm, comb
from fractions import Fraction as F
from collections import Counter
from sympy import Matrix, Rational, factorint, cancel
from check38 import euler
from check41 import U,V,P,m,vp,shifted_rows

def interval(T=2047):
    # Same integrated Taylor polynomial as check39, with a common denominator.
    b=(T+1).bit_length()-1
    assert 2**b==T+1
    J=4*T
    D=lcm(*range(1,J+1))
    L=2*b*sum((D//(2*i+1))*3**(2*T-2*i-2) for i in range(T))
    H=3**(2*T-1)
    # I_j = T^j/j - I_(j-1), I_0 = log(1+T)
    a=1
    integral=val=0
    power=1
    for j in range(1,J+1):
        power*=T
        integral=power*(D//j)-integral
        val=val*j+(-1)**j*integral
        a=a*j+1
    f=factorial(J)
    mid=F(val*H+a*L,D*H*f)
    return mid-F(power*T*T,f*(J+1)*(J+2)),mid+F(3*a*b,f*3**(2*T+1))+F(3,8)**T

def grid(n):
    B=1
    for i in range(2,2*n):
        if lcm(B,i)>=2*n-1:break
        B=lcm(B,i)
    return B

def minor():
    from sympy import eye, prod
    keys=sorted([(i,j) for i in range(12) for j in range(i+1) if i+j<=11],
                key=lambda t:(sum(t),t[0]),reverse=True)
    def e(i,j):
        return eye(len(keys)).row(keys.index((max(i,j),min(i,j))))
    M=Matrix.vstack(*[(2*m+i+1)*e(i,j)-(3*m+i+2)*e(i+1,j)-e(i+1,j+1)+e(i+2,j+1)
                     for i in range(9) for j in range(9-i)])
    r=[i for i in range(45) if i not in (19,26,27,32,33,34,37,38,41)]
    c=[i for i in range(1,39) if i not in (6,12)]
    assert cancel(M.extract(r,c).det(method="domain-ge")-prod(m+j for j in range(2,9)))==0
    assert Matrix(shifted_rows(1)).det()==2
    print('transfer minor and determinant seed verified')

def extra_certificates(T,W):
    from sympy import eye, symbols, degree, prod
    # Reconstruct the two cyclic relations, removing common denominator degrees.
    for A,i,expected in [(T,0,[10,10,7,4]),(P.inv()*W*P,2,[8,9,10,8])]:
        rows=[eye(3).row(i)]
        for j in range(3):
            rows.append((rows[-1].subs(m,m+1)*A).applyfunc(cancel))
        C=Matrix.vstack(*rows)
        rel=[cancel((-1)**j*C.extract([k for k in range(4) if k!=j],range(3)).det(method='domain-ge')) for j in range(4)]
        assert all(rel) and all(cancel(t)==0 for t in Matrix([rel])*C)
        deg=[degree(a,m)-degree(b,m) for a,b in (t.as_numer_denom() for t in rel)]
        assert [d-deg[0] for d in deg]==[d-expected[0] for d in expected]
        t=(deg[0]-deg[3])/3
        assert max(d+j*t for j,d in enumerate(deg))>deg[0]
    # Positive leading coordinate and determinant-one lift, with either sign.
    u,v,e,g,theta,j=symbols("u v e g theta j")
    R,D,Z=eye(3).columnspace()
    for sign in (-1,1):
        r=sign*(v*R+D)
        d=j*r-sign*R
        z=Z+u*R-theta*d
        assert Matrix.hstack(r,d,z).det()==1
        assert (sign*g*r+theta*d+z-(u+v*g)*R-g*D-Z).applyfunc(cancel)==Matrix.zeros(3,1)
        assert (d-(j-1/(e+v))*r-sign*(D-e*R)/(e+v)).applyfunc(cancel)==Matrix.zeros(3,1)
    # Endpoint coefficients of the elementary e approximants.
    prev=0
    for k in range(1,41):
        a=sum(comb(k,i)*factorial(k+i)//factorial(k) for i in range(k+1))
        assert prev<a<=2**k*factorial(2*k)//factorial(k)
        prev=a
    print('cyclic degree gaps, SL signs, and 40 endpoint bounds verified')

def check():
    minor()
    # Independent half-open box labels, including wrap-around and exact nodes.
    for prime in (5,13,19,61):
        for j in range(-prime,2*prime):
            for t in (F(j),F(10*j+3,10)):
                u=(t/prime)%1
                for sign in (1,-1):
                    y=sign*t
                    label=sign*((y.numerator-1)//y.denominator)%prime
                    offset=(prime*u-label)%prime
                    assert (0<offset<=1) if sign==1 else offset>=prime-1
    print('signed boxes and endpoints verified')
    W=(U.inv()*V).applyfunc(cancel)
    T=((P.inv()*W*P).inv().T*4*(m+1)*(2*m+1)**2/(m+2)).applyfunc(cancel)
    extra_certificates(T,W)
    v=Matrix([61,26,-38])
    carries=list(product((0,1),(0,-1),(0,1)))
    assert [gcd(*map(int,Matrix(c).cross(v))) for c in carries[1:]]==[1,1,1,2,1,1,3]
    z=-Rational(1,2)
    assert 4*W.subs(m,z)==v*Matrix([[1,0,-1]])
    A=W.diff(m).subs(m,z)
    assert A[:,1]==v and A[:,0]==-A[:,2]
    lo,hi=interval()
    H=10**770
    lo,hi=lo*H//1,hi*H//1+1
    assert 0<hi-lo<=2
    L=60
    M=P*Matrix(shifted_rows(3)).cofactor_matrix()*L/factorial(3)**4
    raw=Matrix(shifted_rows(3))
    totals=Counter()
    print('n B Omega!=0 p k valuations(Z,D,R) modNonzero jumps(B=2..2^n) jumps(B=2j,j=1..2^(n-1)) jumps(B=B_n*j)')
    for n in range(3,81):
        assert all(x.is_Integer for x in M)
        if n in (3,10,13,80):
            assert M==P*Matrix(shifted_rows(n)).cofactor_matrix()*L/factorial(n)**4
        Z,D,R=M[:,0],-M[:,1],-M[:,2]
        B=grid(n);g=gcd(*map(int,D))
        if n==3:
            assert D==Matrix([-207086576400,-9396404400,22502089200])
            assert g==1200 and all(x%5==0 for x in D/g-3*v)
        assert (L**2*(comb(2*n,n)**2//(n+1)))%g==0
        def coord(r,s,b):
            a,c=sorted((int(r)*s*b*lo,int(r)*s*b*hi))
            assert (a-1)//H==(c-1)//H
            return (a-1)//H
        signs=(1,-1,1)
        N=Matrix([s*coord(r,s,B) for s,r in zip(signs,R)])
        O=(D/g).cross(N+B*Z)
        assert not O.is_zero_matrix
        def jumps(b):
            end=2**n//b
            def stable(j):
                return all(coord(r,s,b*j)==j*coord(r,s,b) for r,s in zip(R,signs))
            a,c=1,end+1
            while c-a>1:
                h=(a+c)//2
                if stable(h):a=h
                else:c=h
            assert stable(a) and (a==end or not stable(a+1))
            return end-max(a,2 if b==1 else 1)
        j1,j2=jumps(1),jumps(2)
        totals['layers']+=1
        totals['all_changes']+=j1==2**n-2
        totals['even_changes']+=j2==2**(n-1)-1
        fac=factorint(2*n-1)
        p=k=0; vals=hit='-'
        if len(fac)==1 and 3 not in fac:
            p,k=next(iter(fac.items()))
            vals=tuple(min(vp(x,p) for x in col) for col in (Z,D,R))
            assert vals==(k,2*k,3*k) and vp(g*Rational(1),p)==2*k
            q=p**k
            a,b,c=[raw[:,i]/factorial(n)**2 for i in range(3)]
            harm=lambda j:sum(Rational(1,i) for i in range(1,j+1))
            basis=Matrix.hstack(a/q,(b+(harm(q)+2*harm(n))*a)/q,c)
            assert all(vp(x,p)>=0 for x in basis) and vp(basis.det(),p)==0
            assert all(x%p==0 for x in Z/q+D/q**2)
            assert all(x%p==0 for x in (D/g).cross(v))
            assert all(x%q==0 for x in (D/q**2).cross(v))
            d0,u0=euler(2*n)
            c0=gcd(d0,u0)
            d0//=c0;u0//=c0
            assert d0%p
            if n==10:
                assert tuple(int(x)%19 for x in (Z[2]/19**2,-D[2]/19**3,-R[2]/19**3))==(6,6,11)
                assert tuple(x%19 for x in euler(20))==(2,11)
            num=d0*Z[2]+u0*R[2]
            denom=d0*D[2]
            assert vp(num,p)==k+(p==19)
            assert vp(denom,p)-vp(num,p)==k
            totals['Euler_exact']+=1
            hit=int(any(x%p for x in O))
            assert hit==int(any(x%p for x in N.cross(v)))
            if k==1:
                prev=N
                count=0
                for j in range(1,n+1):
                    current=Matrix([s*coord(r,s,B<<j) for s,r in zip(signs,R)])
                    change=current-2*prev
                    assert tuple(change) in carries
                    detected=any(x%p for x in change.cross(v))
                    assert detected==bool(any(change))
                    if detected:
                        assert any(x%p for x in prev.cross(v)) or any(x%p for x in current.cross(v))
                        count+=1
                    prev=current
                totals['prime_layers']+=1
                totals['prime_with_carry']+=count>0
                totals['dyadic_steps']+=n
                totals['nonzero_carries']+=count
            totals['jumps']+=1;totals['noncollinear']+=hit
        j3=jumps(B)
        totals['grid_jump_layers']+=j3>0
        print(n,B,1,p,k,vals,hit,j1,j2,j3)
        raw=T.subs(m,n)*raw
        L2=lcm(L,2*n+1,2*n+2)
        M=U.subs(m,n).inv()*(L2//L)*V.subs(m,n)*M
        L=L2
    assert totals['jumps']==totals['noncollinear']==39
    assert totals['Euler_exact']==39
    print(totals)

if __name__=='__main__':check()
