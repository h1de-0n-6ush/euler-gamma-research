"""Exact spot checks for both parities of the second divided differences."""
from newton07 import table,Q,val
from itertools import combinations
from collections import Counter
from math import exp,sqrt,sin
import csv
rows=list(table(1027))
for e in (0,1):
    f=[V/(8*P) for _,D,P,V,R in rows[e::2]]
    size=0
    for i,j,k in combinations(list(range(24))+[32,64,128,256,512],3):
        dd=((f[k]-f[j])/(k-j)-(f[j]-f[i])/(j-i))/(k-i)
        assert val(dd)==0
        size+=1
    print('parity',e,'unit divided differences',size)
for y in (16,32,64,128,256,512):
    print('block',y,'max repeat',max(Counter(x[-1] for x in rows[y:2*y+1]).values()))
with open('real07.csv') as f:
    a=list(csv.DictReader(f))
for row in a[-6:]:
    n=int(row['N'])
    residual=float(row['R_minus_gamma'])+exp(0.25)/sqrt(2*n)*sin(sqrt(2*n))
    print('N',n,'scaled residual',round(residual*n,5))
