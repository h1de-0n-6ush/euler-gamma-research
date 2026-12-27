"""Replay finite tests in a temporary copy. No network or platform keys needed."""
import argparse
from pathlib import Path
import os
import shutil
import subprocess
import sys
import tempfile
import time

GROUPS = {
    'early': 'verify run_checks check05 check06 test07 verify08 verify09 extra09',
    'tables': 'global10 small10 search10 algebraic10 floors10 kummer10',
    'bounds': 'table11 check11 sweep11 farey11',
    'connection': 'connection19 global19 blind19',
    'lifting': 'lift21 lift22 check23 check24 check25 check26 check27 check28 check29 check30 check31 check32 check33 check34 check35',
    'bridges': 'cm20 mahler20 bridge20',
    'irregular': 'tensor18 gevrey18',
    'confluent': 'confluent17 sondow17',
    'barriers': 'binet16 kernel16',
    'grid': 'grid15 dict15',
    'rigidity': 'minimal14 layers14 kernel14 integer14',
    'jets': 'local13 joint13 raw13 dyadic13 det13',
    'signed': 'correct12 translate12 support12 farey12 independent12 fixed12',
}
if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('groups', nargs='*', help=' '.join(GROUPS))
    args = parser.parse_args()
    if not __debug__ or os.getenv('PYTHONOPTIMIZE'):
        raise RuntimeError('Enable assertions before replaying checks')
    with tempfile.TemporaryDirectory() as folder:
        dest = Path(folder)/'research'
        shutil.copytree(Path(__file__).resolve().parent/'research', dest)
        for group in args.groups or GROUPS:
            for name in GROUPS[group].split():
                start = time.monotonic()
                result = subprocess.run([sys.executable, '-X', 'utf8', name+'.py'],
                                        cwd=dest, stdout=subprocess.PIPE,
                                        stderr=subprocess.STDOUT)
                if result.returncode:
                    print(result.stdout.decode('utf-8', errors='replace')[-2000:])
                    result.check_returncode()
                if group in {'lifting','jets','rigidity','grid','barriers','confluent','irregular','connection','bridges'} or name in {'correct12','support12','translate12','farey12','fixed12'}:
                    saved = (dest/(name+'.txt')).read_text(encoding='utf-8').splitlines()
                    if result.stdout.decode('utf-8').splitlines() != saved:
                        raise RuntimeError('Reproduction mismatch for '+name)
                print(f'PASS {name} {time.monotonic()-start:.1f}s', flush=True)
