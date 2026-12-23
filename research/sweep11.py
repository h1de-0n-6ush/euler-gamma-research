from table11 import table
from flint import arb,ctx
from collections import Counter
ctx.prec=2048
logs=[arb(0)]+[arb(j).log() for j in range(1,513)]
euler=arb.const_euler()
errors=[]
unresolved=[]
for n in range(1,512):
    D,t=table(n)
    A=sum(a for q,j,a in t)
    if A>=0:
        unresolved.append((n,'denominator'))
        continue
    err=sum(a*(logs[q]/2-logs[j]) for q,j,a in t)/A-euler
    if not abs(err)>0:
        unresolved.append((n,'zero'))
        continue
    sign=[-1,1,1,1,1,1,1,-1,-1,-1,-1,-1][n%12]
    if not sign*err>0:
        errors.append(n)
print("unresolved",unresolved)
print("sign exceptions",errors)
print("checked n=1..511")
