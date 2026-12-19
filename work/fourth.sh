set -e
set -- takeoff:2.75,3.4,4.3,5.1,5.82,6.6,7.1,7.64 verify:1.9,4 fix:1,3.42,4.75,5.6,7.1 plus:2.55,5.92 outro:2.5,4.51,8.5 refill:1.65
DRAFT=1 .venv/bin/python edit/render.py --sample "$@"
PYTHONPATH=edit:work .venv/bin/python - "$@" <<'PY'
import sys
from design import collage
ks=[]
for arg in sys.argv[1:]:
 k,_,t=arg.partition(':')
 ks+=([k] if not t else [k+'%.2f'%float(x) for x in t.split(',')])
collage(ks,'fourth',True,465,3,4)
PY
