"""Run from an extracted research bundle with Python and SymPy."""
from pathlib import Path
import subprocess
import sys
if not __debug__:
    raise RuntimeError("Assertions must be enabled")
for name in ('check_jet','smith_check','period_test','aptekarev_check','aptekarev_roots','cmf_gap_check','projection_test'):
    print(name,flush=True)
    subprocess.run([sys.executable,'-E',name+'.py'],cwd=Path(__file__).resolve().parent,check=True)
print('All checks passed')
