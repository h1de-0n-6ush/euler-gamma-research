"""Exact recurrence certificates for transfer40.md and minimal40.md."""
from sympy import *
m=Symbol('m')
for d in [11]:  # total-degree cutoff for the moment identities
 keys=[(a,b) for a in range(d+1) for b in range(a+1) if a+b<=d]
 keys.sort(key=lambda x:(sum(x),x[0]),reverse=True)
 def e(i,j):return eye(len(keys)).row(keys.index((max(i,j),min(i,j))))
 rows=[(2*m+i+1)*e(i,j)-(3*m+i+2)*e(i+1,j)-e(i+1,j+1)+e(i+2,j+1) for i in range(d-2) for j in range(d-2-i)]
 M=Matrix.vstack(*rows)


from sympy.polys.matrices import DomainMatrix
R,p=DomainMatrix.from_Matrix(M).rref()
R=R.to_Matrix()
def red(x):
 assert keys[-3:]==[(1,1),(1,0),(0,0)]
 assert all(x[k]==0 for k in range(len(keys)-3) if k not in p)
 assert all(k<len(keys)-3 for k in p)
 y=x[:, -3:]
 for i,k in enumerate(p):y-=x[k]*R[i,-3:]
 return y.applyfunc(factor)
T=Matrix.vstack(*[red(e(i+2,j+2)-e(i+3,j+2)-e(i+2,j+3)+e(i+3,j+3)) for i,j in [(0,0),(1,0),(1,1)]])
T=T[:,::-1]
assert factor(T.det())==4*(m+1)**5*(2*m+1)**2/(m+2)
W=(T.cofactor_matrix()/(m+1)**4).applyfunc(cancel)
assert all(cancel(v).is_polynomial(m) for v in list(T*(m+2)/(m+1))+list(W*(m+1)*(m+2)))
assert all(Poly(cancel(v*(m+1)*(m+2)),m,domain=ZZ).degree()<=4 for v in W)
print("transfer",T)
from check38 import shifted_rows
for n in range(2,9):
 assert T.subs(m,n)*Matrix(shifted_rows(n))==Matrix(shifted_rows(n+1))
def rec(T,i):
 l=[eye(3).row(i)]
 for j in range(3):l.append((l[-1].subs(m,m+1)*T).applyfunc(cancel))
 L=Matrix.vstack(*l)
 a=[(-1)**j*L.extract([i for i in range(4) if i!=j],range(3)).det(method="domain-ge") for j in range(4)]
 b=[cancel(i*prod(denom(cancel(t)) for t in a)) for i in a]
 g=gcd_list(b)
 P=[factor(x/g) for x in b]
 assert P[3]!=0 and all(cancel(t)==0 for t in Matrix([P])*L)
 print("P",P)
 return P

a,c=symbols("a c")
def edges(P,d):
 deg=[degree(t,m)+j*d for j,t in enumerate(P)]
 t=max(deg)
 f=h=0
 for j,x in enumerate(P):
  q=Poly(x,m)
  k=int(t-j*d)
  f+=q.nth(k)*c**j if k>=0 else 0
  h+=((q.nth(k-1) if k>=1 else 0)+(q.nth(k) if k>=0 else 0)*(a*j+d*j*(j-1)//2))*c**j
 return factor(f),factor(h)
for P,pairs in [(rec(T,0),[(0,Rational(16,729),-1),(3,27,None)]),
                (rec(W,2),[(2,729,0),(-1,Rational(16,27),None)])]:
 assert [degree(x,m) for x in P]==([10,10,7,4] if pairs[0][0]==0 else [8,9,10,8])
 for d,z,alpha in pairs:
  f,h=edges(P,d)
  y=factor(h.subs(c,z))
  print(d,f,y)
  assert f.subs(c,z)==0
  if alpha is None:assert y!=0 and not y.has(a)
  else:assert solve(y,a)==[alpha]
 def test(n,ratio,poly):
  return sum(P[j].subs(m,n)*prod(ratio.subs(m,n+i) for i in range(j))*poly.subs(m,n+j) for j in range(4))
 if pairs[0][0]==0:
  assert test(2,Rational(16,729)*(m+1)/(m+2),Integer(1))!=0
  print("obstruction",test(2,Rational(16,729)*(m+1)/(m+2),Integer(1)))
 else:
  ratio=729*(m+Rational(1,2))**4/((m+1)*(m+2))
  assert Matrix([[test(n,ratio,x) for x in [Integer(1),m]] for n in [2,3]]).det()!=0
  print("obstruction",Matrix([[test(n,ratio,x) for x in [Integer(1),m]] for n in [2,3]]).det())
print("symbolic checks passed")


# Reduced transition and single-lcm integral minors.
U40=Matrix([[m+2,-9*m*(m+1),m+2],[0,m+1,0],
            [0,3*(m+1)*(m+2),(m+1)*(m+2)]])
V40=(U40*W).applyfunc(cancel)
assert factor(U40.det()-(m+1)**2*(m+2)**2)==0
assert all(Poly(x,m,domain=ZZ).degree()<=2 for x in list(U40)+list(V40))
from math import factorial as fac, lcm as lc
from check39 import delta_interval, bracket
from fractions import Fraction as Rat
lo,hi=delta_interval()
prev=None
hits=newhits=0
P40=eye(3)
P40[0,2]=1
U1=U40*P40.inv()
V1=V40*P40.inv()
assert U1[0,2]==U1[1,0]==U1[1,2]==U1[2,0]==0
assert all(cancel(t/(m+1)).is_polynomial(m) for t in U1[:,1])
assert all(Poly(x,m,domain=ZZ).degree()<=2 for x in list(U1)+list(V1))
for n in range(3,31):
    L=lc(*range(1,2*n+1))
    v=Matrix(shifted_rows(n))
    M=v.cofactor_matrix()*L/fac(n)**4
    assert all(c.is_Integer for c in M)
    if prev is not None:
        assert L//old<=2*(2*n-1)
        assert U40.subs(m,n-1)*M==(L//old)*V40.subs(m,n-1)*prev
        assert U1.subs(m,n-1)*P40*M==(L//old)*V1.subs(m,n-1)*P40*prev
    old,prev=L,M
    def hit(matrix,power):
        ok=False
        for i,sign in [(2,-1),(1,1),(0,-1)]:
            r=sign*int(matrix[i,2])
            if not r:
                ok=True
                continue
            x,y=sorted((r*lo,r*hi))
            left,right=bracket(x,n**4)
            assert (left,right)==bracket(y,n**4)
            u,k=right.numerator,right.denominator
            assert 0<u-k*y<=u-k*x
            assert ((u-k*x)**power*n<=1)==((u-k*y)**power*n<=1)
            if (u-k*x)**power*n<=1:ok=True
        return ok
    hits+=hit(M,6)
    newhits+=hit(P40*M,4)
print('m=3..30, certified hits at K=m^4, original and changed basis:',hits,newhits)
