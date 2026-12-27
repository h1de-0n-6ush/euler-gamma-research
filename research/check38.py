"""Exact moment arithmetic. Run with Python 3.10+, no gamma data."""
from fractions import Fraction as F
from math import factorial,comb,lcm,gcd,log
from functools import cache

@cache
def diag(i):
    if not i:return (1,0,0)
    a,b,c=diag(i-1)
    return i*a,i*b-a,i*c+u(i-1)

@cache
def u(i):
    return i*u(i-1)+1 if i else 1

def moment(i,j):
    if i==j:return diag(i)
    if i>j:i,j=j,i
    return 0,F(factorial(i)-factorial(j),j-i),F(u(j)-u(i),j-i)

def kernel(n,h,k,extra=0,variant=1,offset=0):
    H=h+k
    s=n+2*H+2*extra+offset
    # First expand only the low-degree directions.
    w={(0,0):1}
    factor=[(1,1,3),(0,0,-1)] if variant==1 else [(1,1,4),(1,0,-2),(0,1,-2),(0,0,1)]
    for f in [[(1,0,1),(0,1,-1)]]*(2*h)+[[(1,0,1),(0,1,1),(0,0,-1)]]*(2*k)+[factor]*(2*extra):
        v={}
        for (i,j),a in w.items():
            for x,y,b in f:
                idx=(i+x,j+y)
                v[idx]=v.get(idx,0)+a*b
        w=v
    beta=[F(1,(n+s+i+1)*comb(n+s+i,n)) for i in range(2*(H+extra)+1)]
    mass=sum(d*beta[x]*beta[y] for (x,y),d in w.items())
    assert mass>0
    H+=extra
    z=[(-1)**i*comb(n,i) if 0<=i<=n else 0 for i in range(-2*H,n+2*H+1)]
    a=b=c=0
    for i in range(n+2*H+1):
        for j in range(i+1):
            t=sum(d*z[i-x+2*H]*z[j-y+2*H] for (x,y),d in w.items())
            if i==j:
                x,y,q=diag(i+s)
                a+=t*x
                b+=t*y
                c+=t*q
            elif t:
                p,q=i+s,j+s
                b+=2*t*F(factorial(q)-factorial(p),i-j)
                c+=2*t*F(u(p)-u(q),i-j)
    assert (-1)**h*a>0 and c.denominator==1
    assert b.denominator==1
    modulus=factorial(n)**2
    # (2n)! is divisible by (n!)^2.
    V=sum((-1)**i*factorial(i) for i in range(2*n))
    assert (int(c)+a*V)%modulus==0
    if s<=2*n:
        assert gcd(a,int(b),int(c))%(factorial(s)//lcm(*range(1,s+1)))==0
    return (a,int(b),int(c)),mass

def primitive(v):
    l=lcm(*(x.denominator for x in v))
    w=tuple(int(l*x) for x in v)
    g=gcd(*w)
    return tuple(x//g for x in w),F(g,l)

def euler(n):
    d,b,v,w=1,2,0,1
    for i in range(n):
        d,b,v,w=b,2*(i+2)*b-(i+1)**2*d,w,2*(i+2)*w-(i+1)**2*v
    return d,v

def eliminate(p,q,N):
    d,u0=euler(N)
    a,b,c=p
    x,y,z=q
    v,w=d*c+a*u0,d*z+x*u0
    g=gcd(v,w)
    if not g:return None
    A,B,C=((w*i-v*j)//g for i,j in zip(p,q))
    assert A*u0+C*d==0 and g*A==d*(a*z-x*c)
    if not A:return None
    den=d//gcd(d,u0)
    R=b*x-y*a
    pair=primitive((A,B))[0]
    assert abs(pair[0])*gcd(R,den)>=den
    return pair

def shifted_rows(m):
    # Independent expansion without exploiting symmetry.
    rows=[]
    for x,y in ((0,0),(1,0),(1,1)):
        row=[0]*3
        for i in range(m+1):
            for j in range(m+1):
                w=(-1)**(i+j)*comb(m,i)*comb(m,j)
                for k,b in enumerate(moment(2*m+i+x,2*m+j+y)):
                    row[k]+=w*b
        assert all(b.denominator==1 for b in row)
        rows.append(tuple(map(int,row)))
    (a,b,c),(d,f,h),(u0,v,w)=rows
    det=a*(f*w-v*h)-b*(d*w-u0*h)+c*(d*v-u0*f)
    q=gcd(factorial(2*m)//lcm(*range(1,2*m+1)),factorial(m)**2)
    assert all(gcd(*r)%q==0 for r in rows)
    assert det and det%q**3==0
    assert d<0 and u0>=(2*m+1)*a and a*h-d*c>0 and b*d-f*a>0
    return rows

def check_fixed_euler():
    # Compare rational slopes exactly. No gamma or delta digits.
    for N in (9,16,25):
        slopes=[]
        for m in range(int(N**0.5),2*N+1):
            p,q,_=shifted_rows(m)
            a,b=eliminate(p,q,N)
            slopes.append(-F(b,a))
        assert all(x<y for x,y in zip(slopes,slopes[1:]))
        width=slopes[-1]-slopes[0]
        print("N, rows, log width",N,len(slopes),
              round(log(width.numerator)-log(width.denominator),3))


def det3(x,y,z):
    a,b,c=x
    d,f,h=y
    u,v,w=z
    return a*(f*w-v*h)-b*(d*w-u*h)+c*(d*v-u*f)


def check_mixed_bound():
    from itertools import combinations
    count=0
    for j in range(1,25):
        V=[kernel(i,0,0)[0] for i in range(j,j+3)]
        assert abs(det3(*V))==(factorial(j)*factorial(j+1))**2*(16*j+17)
        for N in (1, j, 2*j, (2*j+2)//3):
            D,U=euler(N)
            tail=sum((-1)**a*factorial(a) for a in range(2*N))
            assert (D*tail-U)%factorial(N)**2==0
            for q,p in ((1,0),(2,1),(7,4)):
                Z=[det3((q*D,-p*D,-q*U),x,y) for x,y in combinations(V,2)]
                assert any(Z)
                factor=factorial(j)**2*gcd(factorial(j),factorial(N)**2)
                assert all(z*lcm(*range(1,j+3))**2%factor==0 for z in Z)
                count+=1
    print("38X determinant checks",count)


def check_single_column():
    from itertools import combinations
    count=0
    for j in range(1,26):
        V=[]
        L=lcm(*range(1,j+2))
        f=factorial(j)
        for x,y in ((0,0),(1,0),(1,1)):
            row=[0]*3
            for i in range(j+1):
                for k in range(j+1):
                    c=(-1)**(i+k)*comb(j,i)*comb(j,k)
                    for l,z in enumerate(moment(j+i+x,j+k+y)):
                        row[l]+=c*z
            A,B,C=row
            assert A.denominator==C.denominator==(L*B).denominator==1
            assert A%f==L*B%f==0
            V.append((A,B,C))
        assert det3(*V)
        for N in sorted({1,(j+1)//2,j-1,j,j+1,2*j}):
            D,U=euler(N)
            factor=f*f*gcd(f,factorial(N)**2)
            for q,p in ((1,0),(2,1),(7,4)):
                Z=[det3((q*D,-p*D,-q*U),x,y) for x,y in combinations(V,2)]
                assert any(Z) and all(z*L%factor==0 for z in Z)
                count+=1
    print("38Y single-column checks",count)


def integer_boundary(m):
    target=factorial(3*m)*27**(2*m)
    j=0
    left=4**(2*m)
    while left*16*(2*j+1)*(2*j+2)<=target:
        left*=16*(2*j+1)*(2*j+2)
        j+=1
    L=lcm(*range(1,j+2))
    target2=factorial(j)*4**j
    N=0
    left=L
    while left*(N+1)<=target2:
        N+=1
        left*=N
    assert 16**j*factorial(2*j)*4**(2*m)<=target<16**(j+1)*factorial(2*j+2)*4**(2*m)
    assert factorial(N)*L<=target2<factorial(N+1)*L
    return j,N


def audit_z():
    from math import isqrt
    from decimal import Decimal as Dec, localcontext
    with localcontext() as ctx:
        ctx.prec=45
        a=(Dec(32)/27).ln()
        b=Dec(4).ln()-1
        c=Dec("1.5").ln()
        f=Dec(12).ln()
        k=Dec("1.5")*b-a
        v=a*f-a*b-c*(k+a)
        w=-a*f*f-a*a/3
        omega=w+a*f*b-c*(v-a*f)-(k*k-a*a)/3
        assert abs(v+a*c-Dec("0.1904970104"))<Dec("1e-10")
        print("kappa, nu, omega",k,v,omega)
    for m in (8,16,32):
        V=[primitive(v)[0] for v in shifted_rows(m)]
        (a,b,c),(x,y,z),_=V
        delta,R,Z=a*z-x*c,b*x-y*a,b*z-y*c
        for N in (int(1.5*m+m/log(m)),2*m,3*m,isqrt(m**3),m*m):
            D,U=euler(N)
            d,u=D//gcd(D,U),U//gcd(D,U)
            h=gcd(d,R)
            w0=gcd(d*c+u*a,d*z+u*x)
            G=gcd(d*delta,d*Z+u*R)
            assert G==h*gcd(delta,(d*Z+u*R)//h)
            assert G%lcm(w0,h)==0 and h*w0*det3(*V)%G==0
            q=d*delta//G
            assert q==eliminate(V[0],V[1],N)[0]
            print("m N log(d) log(G) log(q)",m,N,*[round(log(i),3) for i in (d,G,q)])


if __name__=="__main__":
    audit_z()
    for m in (100,1000,10000):
        print("m, j, Nstar",m,*integer_boundary(m))
    check_mixed_bound()
    check_single_column()
    check_fixed_euler()
    for s in range(2,31):
        l=lcm(*range(1,s+1))
        assert gcd(*(int(moment(s,s+d)[1]*l/factorial(s)) for d in range(1,s+1)),l)==1
        def edge(j):
            return tuple((s+1)*a-b for a,b in zip(moment(s,j),moment(s+1,j+1)))
        assert tuple((s+1)*a-b for a,b in zip(edge(s),edge(s+1)))==(0,0,1)
    def report(args):
        t,mass=kernel(*args)
        p,g=primitive(t)
        # mass <= J <= e*mass. Floating logs are for display only.
        q=mass/g
        low=log(q.numerator)-log(q.denominator)
        print(args,'log g, Hprim, Jprim lower/upper',*[round(x,3) for x in
              (log(g.numerator),log(max(map(abs,p))),low,low+1)])
        return p
    for m in (5,10,20,40,80,128):
        p=report((m,0,0,0,1,m))
        v,_=kernel(m,0,0,offset=m)
        if m<=40:
            rows=shifted_rows(m)
            assert rows[0]==v
            pair=eliminate(rows[0],rows[1],m)
            assert pair and pair[0]>0
        assert gcd(*v)%(factorial(m)**2//gcd(factorial(m)**2,lcm(*range(1,2*m+1))))==0
        assert v[0]==sum(comb(m,i)**2*factorial(2*m+i) for i in range(m+1))
    for j in range(1,20):
        H=[F(0)]
        for i in range(1,2*j+1):
            H.append(H[-1]+F(1,i))
        a,b,c=kernel(j,0,0)[0]
        w=[comb(j,i)**2*factorial(j+i) for i in range(j+1)]
        assert a==sum(w)
        assert -b==sum(v*(H[j+i]+2*H[j-i]-2*H[i]) for i,v in enumerate(w))
        assert -c==sum(v*sum((-1)**l*factorial(l) for l in range(j-i)) for i,v in enumerate(w))
    for v in (1,2):report((30,2,1,1,v))
    report((30,2,1))
    for H in (2,4):
        triples=[]
        for n,h,k in ((66*H,0,0),(64*H,H,0),(64*H,H//2,H//2)):
            triples.append(report((n,h,k)))
        for N in (1,2,8,32):
            v=eliminate(triples[1],triples[2],N)
            print('Euler',N,'log primitive A',round(log(abs(v[0])),3) if v else 'degenerate')
