from math import gcd,factorial,lcm
def B(n):
    return [[6*n*n+13*n+10,-8*n-5,3],[3*n**3+3*n*n-3*n-6,-3*n*n+3*n+3,n-2],[n**4-2*n**3-6*n*n-3*n+3,6*n*n+2*n-1,1-2*n]]
def rows(N):
    p,q=[1,1,0],[1,1,1]
    for n in range(N+1):
        yield n,p,q
        p,q=([sum(a*b for a,b in zip(row,c)) for c in zip(*B(n))] for row in (p,q))
if __name__=='__main__':
    d=1
    for n,p,q in rows(26):
        if n: d=lcm(d,n)
        f=factorial(n)
        s=gcd(*p,*q)
        print(n,f//s,d, [a//f for a in q] if n<7 else '',[a//s for a in p] if n<7 else '', [gcd(a,b)//s for a,b in zip(p,q)])
