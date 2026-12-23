from verify import M,n,Matrix
from sympy import symbols,eye,expand
z=symbols("z")
# Euler derivative on the three jet coordinates
A=Matrix([[0,0,n**3-z],[1,0,-3*n**2-2*z],[0,1,3*n-z]])
def step(v):
    return (z*v.diff(z)+A*v).expand()
v=z*Matrix([1,2,1])
assert Matrix.hstack(v,step(v),step(step(v))).subs(z,1).expand()==M.expand()
def D(h):
    return expand(z*(h.diff(z)-h))
h=z**0
V=Matrix([[1,-1,0]])
for m in range(31):
    assert Matrix([[h,D(h),D(D(h))]]).subs(z,1)==V
    V=V*M.subs(n,m)
    h=expand(z*(D(D(h))+2*D(h)+h))
print('Jet identity and 31 initial vectors OK')
