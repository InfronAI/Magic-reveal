set -e
set -- hook:1,3 clean:2.2,4 look:2.6,5.6 streams:0.5,3.8,6.5 five hyp sacks tips:0.6,5.7 inlet return:1,5 choose:1.75,5 pearltime:3.8 pearlwhere neck:1,3.7 separate:1.4,3.9,5.5 inspect:1.5,5 sleeve:1.4,5.7 dry:0.6 scale limit rim:3.8
DRAFT=1 .venv/bin/python edit/render.py --sample "$@"
PYTHONPATH=edit:work .venv/bin/python - "$@" <<'PY'
import sys
from design import collage
ks=[]
for arg in sys.argv[1:]:
 k,_,t=arg.partition(':')
 ks+=([k] if not t else [k+'%.2f'%float(x) for x in t.split(',')])
collage(ks,'first',True,465,3,4)
PY
