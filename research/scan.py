from decimal import Decimal as D,getcontext
from math import gcd,log10,factorial
import csv
def gamma(x):
    h=a=b=D(0)
    t=D(1)
    for k in range(1,6*x):
        b+=t
        a+=t*h
        t=t*x*x/(k*k)
        h+=D(1)/k
    return a/b-D(x).ln()
def run(N,prec,path):
    getcontext().prec=prec
    G=gamma(prec)
    p,q=[1,1,0],[1,1,1]
    with open(path,'w',newline='') as f:
        out=csv.writer(f)
        out.writerow('depth column log10_gcd height accuracy margin log10_minor_gcd'.split())
        for n in range(N):
            B=[[6*n*n+13*n+10,-8*n-5,3],[3*n**3+3*n*n-3*n-6,-3*n*n+3*n+3,n-2],[n**4-2*n**3-6*n*n-3*n+3,6*n*n+2*n-1,1-2*n]]
            p,q=([sum(a*b for a,b in zip(row,c)) for c in zip(*B)] for row in (p,q))
            m=n+1
            if m==2: assert (p[0],q[0])==(115,198)
            w=[p[i]*q[i-2]-p[i-2]*q[i] for i in range(3)]
            d=gcd(*w)
            assert d==factorial(m)**2, m
            for j,(a,b) in enumerate(zip(p,q)):
                g=gcd(a,b)
                H=log10(abs(b)//g)
                E=float(-abs(D(a)/b-G).log10())
                out.writerow([m,j]+[round(z,7) for z in (log10(g),H,E,E-H,log10(d))])
            if m in (1,2,3,4,5,10,100,500,1000): print(m,round(H,3),round(E,3),round(log10(d),3),d if m<=5 else '')
if __name__=='__main__': run(1000,310,'scan.csv')

