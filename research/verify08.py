"""Exact checks for gamma08. Standard Python only."""
from fractions import Fraction as F
from math import factorial, comb, lcm, prod

def val(x,p):
    assert x
    m=0
    while x%p==0:
        m+=1
        x//=p
    return m

def residue(x,p,k):
    return x.numerator*pow(x.denominator,-1,p**k)%p**k

def test_simple():
    qs=[F(0)]+[F(1,1+factorial(j)**2) for j in range(1,32)]
    ds=[F(0)]+[(-1)**(j-1)*j*(qs[j]-qs[j-1]) for j in range(1,32)]
    fs=[sum(comb(n,k)*ds[k] for k in range(n+1)) for n in range(32)]
    for n in range(1,32):
        assert sum((-1)**(n-k)*comb(n,k)*fs[k] for k in range(n+1))==ds[n]
        assert sum(F((-1)**(k-1),k)*ds[k] for k in range(1,n+1))==qs[n]
    assert lcm(*(x.denominator for x in fs))==lcm(*(x.denominator for x in ds))
    print("Newton inversion, derivative and common denominator OK through 31")

def test_height():
    # beta_{p_j}=2^-j, a chosen so c=3 log 2; alpha=0, all s_p=1
    primes=[j for j in range(2,1000) if all(j%d for d in range(2,j))]
    q=1
    i=0
    prev=F(0)
    D=1
    for n in range(1,257):
        while q*primes[i]<=8**n:
            q*=primes[i]
            i+=1
        L=prod(p**(n>>j) for j,p in enumerate(primes,1) if n>>j)
        u=q%L
        if 2*u>=L:
            u-=L
        b=F(u,q)
        assert 2*abs(u)<=L and (u-q)%L==0
        d=(-1)**(n-1)*n*(b-prev)
        D=lcm(D,d.denominator)
        assert q%D==0
        prev=b
    print("critical construction OK through 256, bits D,Q =",D.bit_length(),q.bit_length())

def powers(N,p,k):
    L=N**3
    m=val(N,p)
    assert L%(p-1)==0 and L%2==0
    M=p**(k+4*m-1)
    A=B=0
    for j in range(1,N+1):
        z=pow(j,L,M)
        A=(A+z)%M
        B=(B+z*z)%M
    assert val(B,p)==m-1
    t=p**(4*m-1)
    assert (A-B)%t==0
    return (A-B)//t*pow(L*B//t,-1,p**k)%p**k

def morita(N,p,k):
    # Compute log of product of units via a principal unit.
    m=val(N,p)
    h=2 if p==2 else p-1
    v=m-1+val(h,p)
    M=p**(k+v)
    a=1
    for j in range(1,N+1):
        if j%p:
            a=a*j%M
    x=pow(a,h,M)-1
    assert x%p==0
    # terms above 2*(k+v)+2 have i-v_p(i)>k+v
    b=sum(F((-1)**(i-1)*x**i,i) for i in range(1,2*(k+v)+3))
    return residue(-b/(h*(N-N//p)),p,k)

def check_bridge():
    for n in [4,5,6,7,8]:
        N=factorial(n)
        for p in [2,3,5,7]:
            if n<p:
                continue
            k=2*val(N,p)
            z=powers(N,p,k)
            assert z==morita(N,p,k)
            if p in (2,3) and k>=4:
                zz=powers(N*p,p,k)
                assert (z-zz)%p**(k-1)==0 and (z-zz)%p**k!=0
            if p==2:
                assert (z-3883981006)%(2**k)==2**(k-1)
            print("n,p,precision,residue",n,p,k,z)
    for N in [2,6,24]:
        L=N**3
        A=sum(F(N,1+j*N) for j in range(1,N+1))-sum(F(N,N+1)**k/k for k in range(1,N*N+1))
        S=sum(j**L for j in range(1,N+1))
        S2=sum(j**(2*L) for j in range(1,N+1))
        Z=(F(S,S2)-1)/L
        assert Z.denominator>=N**(L-1)
        Q=A+Z
        assert Q.denominator*A.denominator>=Z.denominator
        print("N, Q, denominator bits",N,float(Q),Q.denominator.bit_length())
if __name__=="__main__":
    test_simple()
    test_height()
    check_bridge()


