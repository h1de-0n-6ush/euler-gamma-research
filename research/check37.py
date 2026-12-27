"""Exact finite regression for Round 37. No target digits."""
from math import comb, factorial as fac, gcd, lcm
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Enable assertions")
H,T,L=[F(0)],[0],[1]
for k in range(1,202):
    H.append(H[-1]+F(1,k))
    T.append(T[-1]+(-1)**(k-1)*fac(k-1))
    L.append(lcm(L[-1],k))

def row(n):
    w=[fac(n+k)*comb(n,k)**2 for k in range(n+1)]
    return (sum(t*(H[n+k]+2*H[n-k]-2*H[k]) for k,t in enumerate(w)),
            sum(w),sum(t*T[n-k] for k,t in enumerate(w)))

Y=[]
for n in range(97):
    p,q,s=row(n)
    u,v,w=row(n+1)
    D,P,S=p*v-u*q,p*w-u*s,q*w-v*s
    weights=[fac(k)*comb(n,k)**2 for k in range(n+1)]
    B=sum(weights)
    R=sum(t*(2*H[n-k]-H[k]) for k,t in enumerate(weights))
    U=sum(t*T[n-k] for k,t in enumerate(weights))
    C=L[n]*(D*U-B*P+R*S)
    K=C/fac(n)**3
    y=D/fac(n)**2
    assert K.denominator==y.denominator==1
    factor=(n+1)*L[n]//L[n+1]
    assert K%factor==0
    if n>=1:
        val=(int(K)&-int(K)).bit_length()-1
        expected=0 if n==1 or n%2==0 else 3 if n==3 else ((n+1)&-(n+1)).bit_length()-int(n&(n+1)==0)
        assert val==expected,(n,val,expected)
    Y.append(C/(L[n]*D))
    assert Y[-1].denominator==abs(y)//gcd(int(y),int(K)*fac(n)//L[n])

def op(i):
    return Y[i+2]-2*(i+2)*Y[i+1]+(i+1)**2*Y[i]

for i in range(1,len(Y)-3):
    t=i*(i+3)*op(i+1)-(i+1)*(i+2)*op(i)
    assert t>0,(i,t)
    assert lcm(*(a.denominator for a in Y[i:i+4]))%t.denominator==0

def moment(i,j):
    a,b,c=1,0,0
    z=[1]
    for k in range(max(i,j)):
        z.append((k+1)*z[-1]+1)
    if i!=j:
        return 0,F(fac(j)-fac(i),i-j),F(z[i]-z[j],i-j)
    for k in range(i):
        a,b,c=(k+1)*a,(k+1)*b-fac(k),(k+1)*c+z[k]
    return a,b,c

for n,h in [(1,1),(3,2),(7,3),(64,1)]:
    a=b=c=0
    for i in range(n+1):
        for j in range(n+1):
            for k in range(2*h+1):
                t=(-1)**(i+j+k)*comb(n,i)*comb(n,j)*comb(2*h,k)
                x,y,z=moment(n+2*h+i+k,n+4*h+j-k)
                a+=t*x
                b+=t*y
                c+=t*z
    assert (-1)**h*a>0 and b.denominator==c.denominator==1
assert moment(0,2)[1]==F(-1,2)
print("PASS: K,Y 0..96, TY 1..93, shifted kernels and moment checks")
