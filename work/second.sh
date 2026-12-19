set -e
set -- pinch:1,4 change:0.1,1.4,3.5 refill:1,3.25,5 prompt:0.7,5 pearlgate:1,4.8 pearldrop:1.7,2.5,3.12,4.24,5.4 height:0.7,2.5,5.4 bench:2,4.9 bench2:0.3,4.4 dose:0.73,2,3.3,5.9
DRAFT=1 .venv/bin/python edit/render.py --sample "$@"
PYTHONPATH=edit:work .venv/bin/python - "$@" <<'PY'
import sys
from design import collage
ks=[]
for arg in sys.argv[1:]:
 k,_,t=arg.partition(':')
 ks+=([k] if not t else [k+'%.2f'%float(x) for x in t.split(',')])
collage(ks,'second',True,465,3,4)
PY
