"""Generate or replay rigorous bounded-relation certificates. Requires python-flint 0.9.0."""
from pathlib import Path
from math import gcd,isqrt
import sys,json,time,csv
sys.path.insert(0,str(Path(__file__).resolve().parent/".deps10"))
from flint import arb,ctx,fmpz_mat,fmpz
ROOT=Path(__file__).resolve().parent

def points(mode,q):
    if mode=='grid':
        return [(a,q) for a in range(1,q+1)]
    if mode=='farey':
        return [(a,d) for d in range(1,q+1) for a in range(1,d+1) if gcd(a,d)==1]
    if mode=='primitive':
        return [(a,q) for a in range(1,q+1) if gcd(a,q)==1]
    raise ValueError(mode)

def matrix(mode,q,bits):
    pts=points(mode,q)
    ctx.prec=bits+160
    values=[arb(1)]+[(arb(a)/d).digamma() for a,d in pts]
    N=1<<bits
    integers=[]
    for z in values:
        t=(N*z).floor().unique_fmpz()
        if t is None or not (N*z>=t and N*z<t+1):
            raise ValueError((mode,q,bits,z))
        integers.append(t)
    d=len(values)
    return fmpz_mat([[int(i==j) for j in range(d)]+[integers[i]] for i in range(d)])

def gso_floor(R):
    """Fraction-free symmetric elimination. Returns floor squared lengths."""
    H=(R*R.transpose()).tolist()
    d=len(H)
    prev=fmpz(1)
    norms=[]
    for i in range(d):
        det=H[i][i]
        if det<=0:
            raise ArithmeticError
        norms.append(int(det//prev))
        for j in range(i+1,d):
            for k in range(j,d):
                H[j][k]=(H[j][k]*det-H[i][j]*H[i][k])//prev
        prev=det
    return norms

def certify(mode,q,bits,T=None):
    M=matrix(mode,q,bits)
    if T is None:
        R,T=M.lll(transform=True,delta=0.99)
        if R!=T*M:
            raise ArithmeticError
    else:
        T=fmpz_mat(T)
        R=T*M
    if abs(T.det())!=1:
        raise ArithmeticError
    d=M.nrows()
    start=next(i for i in range(d) if sum(T[i,j] for j in range(1,d)))
    norms=gso_floor(R)
    lower=min(norms[start:])
    # If height H=max absolute coeff, lattice norm^2 <= (d+(d-1)^2)*H^2
    bound=isqrt(max(0,(lower-1)//(d+(d-1)**2)))
    return dict(mode=mode,q=q,bits=bits,d=d,prefix=start,lower=lower,bound=bound),T

def generate(tag,tasks):
    with (ROOT/(tag+'.jsonl')).open('w') as f:
        for mode,q,bits in tasks:
            start=time.time()
            rec,T=certify(mode,q,bits)
            print(mode,q,bits,rec["prefix"],rec["bound"],round(time.time()-start,2),flush=True)
            f.write(json.dumps([rec,[[int(v) for v in row] for row in T.tolist()]],separators=(',',':'))+'\n')
            f.flush()

def replay(tag):
    records=[]
    for line in (ROOT/(tag+'.jsonl')).read_text().splitlines():
        old,T=json.loads(line)
        new,_=certify(old['mode'],old['q'],old['bits'],T)
        if old!=new:
            raise ArithmeticError(old)
        records.append(new)
    with (ROOT/(tag+'.csv')).open('w',newline='') as f:
        out=csv.DictWriter(f,fieldnames=list(records[0]))
        out.writeheader()
        out.writerows(records)
    print(tag,len(records),min(r['bound'] for r in records))

if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='pilot':
        generate('pilot10',[('grid',24,1024),('grid',37,1280),('farey',10,1024),('farey',14,1600)])
    elif len(sys.argv)>1 and sys.argv[1]=='generate':
        generate('grid10',[('grid',q,max(448,50*(q+1))) for q in range(1,51)])
        generate('mixed10',[('farey',q,b) for q,b in [(8,1408),(10,1792),(12,2560),(14,3328),(16,4352),(18,5376)]])
    else:
        for tag in ['grid10','mixed10']:
            replay(tag)

