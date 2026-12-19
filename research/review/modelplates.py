"""Attach absolute-frame photographs of the documented air-vent demonstration."""
from plates import *
p=out/'enhanced.json'
images=json.loads(p.read_text())
assert abs(read('lab').fps-30)<0.001
for prefix, fr in [('lab', [2870,3109,3317]), ('fit', [601,1311,1455,2256,2388,2671])]:
 for i,f in enumerate(fr):
  v=raw('lab', f/30)
  assert v.shape[:2]==(480,852)
  images[prefix+str(i)]=encode(v,96)
  print(prefix,i, f, timecode(f/30))
p.write_text(json.dumps(images,separators=(',',':')))
