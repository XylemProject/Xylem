import sys

from . import run_all

r = run_all()
sys.exit(0 if all(not v["mismatch"] for v in r.values()) else 1)
