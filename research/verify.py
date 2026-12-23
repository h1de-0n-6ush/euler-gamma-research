from sympy import Matrix,symbols,eye
from pathlib import Path
import ast
n=symbols("n")
node=next(t for t in ast.walk(ast.parse(Path("scan.py").read_text())) if isinstance(t,ast.Assign) and getattr(t.targets[0],"id","")=="B")
B=Matrix(eval(compile(ast.Expression(node.value),"scan.py","eval")))
M=Matrix([[1,n**3,(n-1)*(3*n+3)*(n*n+n+1)],[2,1-3*n*n,-(n+1)*(8*n*n+n+5)],[1,3*n+2,6*n*(n+1)]])
assert (M.T*B-(n+1)**4*eye(3)).expand()==eye(3)*0
assert B.det().factor()==(n+1)**6
print("identities OK")
