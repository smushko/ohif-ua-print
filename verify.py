"""Check the patch against an untouched OHIF source tree without modifying it."""
from pathlib import Path
import subprocess
import sys

patch = Path(__file__).resolve().with_name('ohif-ua.patch')
if len(sys.argv) != 2:
    sys.exit('Usage: python3 verify.py /path/to/clean/Viewers')

def git(*args):
    return subprocess.check_output(['git','--no-optional-locks','-C',sys.argv[1],*args],text=True).strip()

head = git('rev-parse','HEAD')
if not head.startswith('634c22b') or git('rev-parse','v3.12.10^{commit}') != head:
    sys.exit('Expected OHIF v3.12.10 at 634c22b')
if git('status','--porcelain'):
    sys.exit('Use a clean checkout')
git('apply','--check',str(patch))
print('Patch applies to',head)
