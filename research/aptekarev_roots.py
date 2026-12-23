from aptekarev_check import *
from sympy import primerange
from itertools import combinations
def test_forced():
    # Search full residue blocks for hits to the normalized q alone.
    # This tests the determinant mechanism, a weaker condition than a missing denominator prime.
    _,_,A,_,_=values(200)
    count=0
    for p in primerange(19,200):
        roots=[i for i in range(p) if A[i]%p==0]
        for i,j,k in combinations(roots,3):
            if (16*i+17)%p==0:continue
            L=list(matrows(p+i,k-i))
            assert det(L[j-i],L[k-i])%p==0
            count+=1
    print('nonvacuous determinant tests from q roots',count)
    assert count>0
if __name__=='__main__':test_forced()
