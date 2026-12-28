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
 else:
  ratio=729*(m+Rational(1,2))**4/((m+1)*(m+2))
  assert Matrix([[test(n,ratio,x) for x in [Integer(1),m]] for n in [2,3]]).det()!=0
print("symbolic checks passed")
