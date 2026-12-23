from verify09 import B,F,comb,md,v,log_unit

def weights(d):
    return [(-1)**(i-1)*comb(d,i) for i in range(1,d+1)]

def log2(x,h):
    t=(x*x-1)%2**(h+1)
    return md(sum(F((-1)**(i-1)*t**i,2*i) for i in range(1,2*h+4)),2,h)

def reference(p,h):
    # Morita logarithmic derivative via integrating at p-1 unit classes
    t=0
    for a in range(1,p):
        t+=log2(a,h) if p==2 else log_unit(a,p,h)
        t+=sum((-1)**(i-1)*F(p,a)**i*B(i)/i for i in range(1,2*h+5))
    return md(-F(t)/(p-1),p,h)

def blocks(N,p,b):
    m=v(N,p)
    h=3*m*b
    k=N**3
    s=0
    for j,w in enumerate(weights(b),1):
        l=j*k
        for i,u in enumerate(weights(6*b),1):
            X=i*N
            M=p**(h+v(l,p)+v(X,p)-1)
            a=sum(pow(t,l,M) for t in range(1,X+1))%M
            c=sum(pow(t,2*l,M) for t in range(1,X+1))%M
            assert v(c,p)==v(X,p)-1
            s+=w*u*md(F(a-c,l*c),p,h)
    s%=p**h
    assert s==reference(p,h)
    print("extrapolation N p b digits result",N,p,b,h,s)

def check_translation():
    for h in range(1,8):
        x=3**h
        u=F(sum(j*j for j in range(4,4+x) if j%3),x)
        assert u==F(17,3)+2*x+F(2,9)*x*x
        print("translation",h,u)
if __name__=="__main__":
    check_translation()
    for N,p in [(4,2),(18,3),(50,5),(294,7)]:
        for b in (1,2,3):
            blocks(N,p,b)

