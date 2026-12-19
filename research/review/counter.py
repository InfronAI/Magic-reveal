"""Evidence plates for independent removal comparisons. Only source photos, no tracing."""
from plates import *
p=out/'enhanced.json'
images=json.loads(p.read_text())
for name,tag,t,xy,size in [
 ('upside','first',817.48,(402,213,459),(654,468)),
 ('neckup','a',204.70,(548,246,502),(654,468)),
 ('baseclose','a',205.1,(610,208,291),(610,428)),
 ('zip0','mask',10.32,(376,225,522),(522,374)),
 ('zip1','mask',14.35,(426,214,486),(522,374)),
 ('zip2','mask',19.79,(426,207,506),(522,374)),
]:
 images[name]=encode(crop_img(tag,t,size,xy),96)
images['fakebase']=encode(cv2.imread('research/sources/fig206.jpg'),99)
p.write_text(json.dumps(images,separators=(',',':')))
print(len(images))
