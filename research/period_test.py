"""Compare exact minimum periods with predictions, by prefix function."""
from smith_check import Mstep
from sympy import factorint
from math import lcm
def predicted(m):
    def local(p,k):
        if p==2 and k==1:return 1
        if p==3:return 3**max(1,k-1)
        return p**k
    return lcm(*(local(int(p),int(k)) for p,k in factorint(m).items()))
def observed(m):
    v=[1,-1,0]
    seq=[]
    for n in range(2*m):
        v=[x%m for x in v]
        seq.append(v)
        v=Mstep(v,n)
    assert seq[:m]==seq[m:]
    pref=[0]*len(seq)
    for j in range(1,len(seq)):
        k=pref[j-1]
        while k and seq[j]!=seq[k]:k=pref[k-1]
        pref[j]=k+(seq[j]==seq[k])
    return len(seq)-pref[-1]
if __name__=='__main__':
    for m in list(range(1,501))+[729,2187,6561,19683,59049]:
        assert predicted(m)==observed(m),m
    print('Minimal periods verified through 500 and powers of 3 through 59049')
