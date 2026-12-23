"""Replay certificates with coefficients in multiquadratic orders."""
import search10 as s
from search10 import arb,ctx,fmpz_mat,isqrt,sys,time,json,csv,ROOT,gso_floor,points

def task(q,rad,bits,T=None):
    ctx.prec=bits+200
    pts=points('farey',q)
    roots=[arb(t).sqrt() for t in rad]
    values=[arb(1)]+[(arb(a)/d).digamma() for a,d in pts]
    floors=[]
    for root in roots:
        for y in values:
            z=(1<<bits)*root*y
            t=z.floor().unique_fmpz()
            if t is None or not(z>=t and z<t+1):
                raise ArithmeticError
            floors.append(t)
    d=len(floors)
    M=fmpz_mat([[int(i==j) for j in range(d)]+[floors[i]] for i in range(d)])
    if T is None:
        R,T=M.lll(transform=True)
        if R!=T*M:
            raise ArithmeticError
    else:
        T=fmpz_mat(T)
        R=T*M
    if abs(T.det())!=1:
        raise ArithmeticError
    b=len(values)
    start=next(i for i in range(d) if any(sum(T[i,t*b+j] for j in range(1,b)) for t in range(len(rad))))
    lower=min(gso_floor(R)[start:])
    bound=isqrt(max(0,(lower-1)//(d+d**2)))
    return dict(q=q,rad=rad,bits=bits,d=d,prefix=start,lower=lower,bound=bound),T

if __name__=='__main__':
    path=ROOT/'alg10.jsonl'
    if 'generate' in sys.argv:
        with path.open('w') as out:
            for q,rad,bits in [(10,[1,2],2600),(10,[1,3],2600),(10,[1,5],2600),(8,[1,2,3,6],3696),(12,[1,2],4200),(10,[1,2,3,6],5376)]:
                t=time.time()
                rec,T=task(q,rad,bits)
                print(q,rad,rec['bound'],round(time.time()-t,1),flush=True)
                out.write(json.dumps([rec,[[int(v) for v in row] for row in T.tolist()]],separators=(',',':'))+'\n')
                out.flush()
    records=[]
    for line in path.read_text().splitlines():
        old,T=json.loads(line)
        r,_=task(old['q'],old['rad'],old['bits'],T)
        if r!=old:
            raise ArithmeticError
        records.append(r)
    with (ROOT/'alg10.csv').open('w',newline='') as f:
        out=csv.DictWriter(f,fieldnames=list(records[0]))
        out.writeheader()
        out.writerows(records)
    print('algebraic replay OK',len(records))
