"""Certified rational intervals, no gamma digits. Python 3.11+."""
from fractions import Fraction as F
from math import comb, lcm, factorial, gcd, isqrt
from check38 import euler, moment, shifted_rows, primitive, det3


def delta_interval(T=511):
    # integral exp(-t)/(1+t), log(1+T) via 2 atanh(1/3)
    b=(T+1).bit_length()-1
    assert 2**b==T+1
    L=2*b*sum(F(1,(2*i+1)*3**(2*i+1)) for i in range(T))
    c=F(0)
    a=F(0)
    p=f=1
    for j in range(4*T+1):
        if j:
            p*=T
            f*=j
            c=F(p,j)-c
        a+=F(1,f)
        if not j: val=L
        else: val+=((-1)**j*c+L)/f
    return val-F(p*T*T,f*(j+1)*(j+2)),val+3*a*b*F(1,3**(2*T+1))+F(3,8)**T


def bracket(x,K):
    # neighbors in the order-K Farey sequence, accelerated mediants
    n=x.numerator//x.denominator
    a,b,c,d=n,1,n+1,1
    while b+d<=K:
        l=x.numerator*b-a*x.denominator
        r=c*x.denominator-x.numerator*d
        assert min(l,r)>0 and l!=r
        if l>r:
            t=min((K-b)//d,(l-1)//r)
            a,b=a+t*c,b+t*d
        else:
            t=min((K-d)//b,(r-1)//l)
            c,d=c+t*a,d+t*b
    assert b*c-a*d==1 and b+d>K
    return F(a,b),F(c,d)


def cf(x,K):
    a,b=0,1
    out=[]
    while b<=K:
        n=int(x)
        out.append(n)
        if len(out)>1:a,b=b,a+n*b
        if b>K:break
        x=1/(x-n)
    return out


def solve(lo,hi,K):
    def test(t):
        L,U=bracket(lo,t)
        assert (L,U)==bracket(hi,t)
        v=[]
        for x in (L,U):
            u,k=x.numerator,x.denominator
            a,b=sorted((abs(u-k*lo),abs(u-k*hi)))
            assert not a<=F(1,K)<=b
            if b<F(1,K):v.append(x)
        return v,L,U
    v,L,U=test(K)
    assert v
    a,b=0,K
    while b-a>1:
        t=(a+b)//2
        if test(t)[0]:b=t
        else:a=t
    return test(b)[0][0],L,U


def dyadic(x):
    return x.numerator.bit_length()-x.denominator.bit_length()


def cross(x,y):
    return tuple(x[i]*y[j]-x[j]*y[i] for i,j in ((1,2),(2,0),(0,1)))


def check_jet(rows):
    A,B,C=zip(*rows)
    D=det3(*rows)
    F,G,H=cross(A,C),cross(B,A),cross(B,C)
    prod=[F[i]*G[i] for i in range(3)]+[
        F[i]*G[j]+F[j]*G[i] for i,j in ((1,2),(2,0),(0,1))]
    assert gcd(*prod)==gcd(*F)*gcd(*G)
    assert D*gcd(*A)%gcd(*prod)==0
    assert D*gcd(F[2],G[2])%gcd(prod[2],prod[3],prod[4])==0
    for a,b in ((1,2),(0,1),(-3,5),(4,7)):
        P=[-a*x-b*y for x,y in zip(F,H)]
        Q=[b*z for z in G]
        assert all(abs(x)==abs(b*D*(a*y+b*z))
                   for x,y,z in zip(cross(P,Q),A,B))
        h=gcd(a*A[0]+b*B[0],a*A[1]+b*B[1])
        k=gcd(P[2],Q[2])
        assert k%h==0 and b*D%(k//h)==0
        for i in range(3):
            assert b*D**2%gcd(P[i],P[i-1],Q[i],Q[i-1])==0


def check_multi(m, rows):
    row=[0]*3
    for i in range(m+1):
        for j in range(m+1):
            w=(-1)**(i+j)*comb(m,i)*comb(m,j)
            for r,z in enumerate(moment(2*m+2+i,2*m+j)):
                row[r]+=w*z
    assert all(t.denominator==1 for t in row)
    assert gcd(*map(int,row))*lcm(*range(1,2*m+1))%factorial(m)**2==0
    V=rows+[primitive(tuple(map(int,row)))[0]]
    A,B,C=zip(*V)
    for a,b in ((1,0),(0,1),(2,-3)):
        W={}
        for j,k,l in ((0,1,2),(1,2,3)):
            for x,y,z in ((j,k,l),(k,l,j),(l,j,k)):
                W[x,y]=W.get((x,y),0)+(j+1)*(b*A[z]-a*B[z])
        def form(X,Y):
            return sum(w*(X[i]*Y[j]-X[j]*Y[i]) for (i,j),w in W.items())
        u,v=form(A,C),form(B,C)
        assert form(A,B)==0 and u*b==v*a
        for i in range(4):
            assert A[i]*v-B[i]*u==sum(w*det3(V[i],V[j],V[k]) for (j,k),w in W.items())


def check_local(D,R,Z):
    s=gcd(D,R,Z)
    t=abs(D*R)//s
    for g in range(2,21):
        image={(d*D%g,(u*R+d*Z)%g) for u in range(g) for d in range(g)}
        ker=[(u,d) for u in range(g) for d in range(g)
             if d*D%g==0 and (u*R+d*Z)%g==0]
        assert len(image)*len(ker)==g*g
        assert len(ker)==gcd(s,g)*gcd(t,g)
        assert all((0,7*d*D%g) in image for u,d in ker)
        if gcd(s,g)==1 and t%g==0:
            lifts=sum((0,u) in image for u,d in ker)
            assert len(ker)*gcd(g,D)==lifts*g


def check_window(m,D,R,Z):
    data=[]
    for j in range(3*m//2+1,2*m+1):
        B,U=euler(j)
        c=gcd(B,U)
        assert c==gcd(B,factorial(j)**2)
        d,u=B//c,U//c
        q=F(d*Z+u*R,d*D).denominator
        assert R*q%d==0
        for i,X,Y,r,w in data:
            T,z=divmod(X*U-Y*B,factorial(i)**2)
            assert z==0 and 0<T<=(5*m)**(j-i-1)
            assert T%gcd(r,d)==0 and q*w*R*T>=r*d
        data.append((j,B,U,d,q))


def main():
    lo,hi=delta_interval()
    assert 0<hi-lo<F(1,2**509)
    prev=None
    print("m K min_k CF_next lower_k upper_k error_bits_L_U repeated")
    for m in range(3,31):
        rows=[primitive(v)[0] for v in shifted_rows(m)]
        (a,b,c),(x,y,z),_=rows
        D,R,Z=a*z-x*c,b*x-y*a,b*z-y*c
        assert D>R>0 and det3(*rows)
        check_local(D,R,Z)
        check_jet(rows)
        check_multi(m,rows)
        check_window(m,D,R,Z)
        K=isqrt(factorial(m))
        l,h=R*lo,R*hi
        assert cf(l,K)==cf(h,K)
        f,L,U=solve(l,h,K)
        u,k=f.numerator,f.denominator
        target=F(-k*Z-u,k*D)
        assert target.denominator%k==0
        if K<10000:
            assert all(abs(t*l-round(t*l))>=F(1,K) for t in range(1,k))
        errors=[]
        for v in (L,U):
            bounds=[abs(v.numerator-v.denominator*t) for t in (l,h)]
            errors.append((dyadic(min(bounds))-1,dyadic(max(bounds))+1))
        print(m,K,k,cf(l,K)[-1],L.denominator,U.denominator,*errors,prev==target)
        prev=target


if __name__=="__main__":
    main()
