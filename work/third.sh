set -e
set -- parts:1,6 fill:2.2,4.7,7 prime:1.9,4.5,6,7.4 refilltwo:1.7,4.4 base:3.8 pockets:2.8,3.4,6.4 cover:1.9,3.4,5.2,7 test:1.7,3.35,4.4,5.55,6.79,7.31,8.04,11.8 takeoff:0.83,1.5,2.6,4,5.5,6.9
DRAFT=1 .venv/bin/python edit/render.py --sample "$@"
PYTHONPATH=edit:work .venv/bin/python - "$@" <<'PY'
import sys
from design import collage
ks=[]
for arg in sys.argv[1:]:
 k,_,t=arg.partition(':')
 ks+=([k] if not t else [k+'%.2f'%float(x) for x in t.split(',')])
collage(ks,'third',True,465,3,4)
PY
