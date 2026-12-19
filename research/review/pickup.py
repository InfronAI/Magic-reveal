"""Full native sequences for two *separate* camera shots; no alignment between separate events."""
from plates import *
assert abs(read('maker').fps-30)<.001
assert abs(read('studio').fps-24000/1001)<.001
def seq(tag,start,end,view):
 result=[]
 for fr in range(start,end+1):
  t=studio_pts[fr] if tag=='studio' else fr/30
  assert int(round(t*read(tag).fps))==fr
  im=crop_img(tag,t,(552,376),view)
  result.append([fr,timecode(t),encode(im,95)])
 return result
sets=[seq('maker',18770,18794,(507,236,211)),seq('studio',5074,5107,(488,230,236))]
q=out/'lipcompare.json';q.write_text(json.dumps(sets,separators=(',',':')))
p=out/'enhanced.json'
images=json.loads(p.read_text())
images['reachin']=encode(crop_img('maker',605.84,(490,294),(346,246,537)),95)
p.write_text(json.dumps(images,separators=(',',':')))
print('total',len(sets[0])+len(sets[1]),'bytes',q.stat().st_size)
for i,group in enumerate(sets):print(i,[(r[0],r[1]) for r in group[::3]])
