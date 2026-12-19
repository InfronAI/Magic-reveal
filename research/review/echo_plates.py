"""Additional nearby frames of the strip while still wrapped, plus a control from the start of the mango pour."""
from plates import *
from hands import flat
p=out/'enhanced.json'
images=json.loads(p.read_text())
images['gripm']=encode(flat(13,dims=(654,289),box=(-.023,-.41,1.045)),96)
for i,(f,xy) in enumerate([(6028,(474,318,213)),(6063,(472,336,213)),(6182,(492,245,213))]):
 sec=f/30
 t=studio_time(sec)
 prefix='edge'+str(f)
 images[prefix]=encode(crop_img('studio',t,(512,684),xy,2.05),97)
 print(prefix, timecode(sec),timecode(t),xy)
p.write_text(json.dumps(images,separators=(',',':')))

