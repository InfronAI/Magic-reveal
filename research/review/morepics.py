from plates import *
files['lab']=next(Path('research/clips').glob('BV1e14*mp4'))
extra=json.loads((out/'pics.json').read_text())
for j,t in enumerate([95.67,103.63,110.57,80.15]):
 extra['lab'+str(j)]=encode(crop_img('lab',t,(560,327),None))
for j,t in enumerate([1.6,5.5,9.2]):
 extra['ball'+str(j)]=encode(crop_img('ball',t,(396,282),(432,245,681)))
for j,t in enumerate([200.2667,202.50,203.4,205.1,206+2/30,207.63,216.4]):
 xy=[(552,238,291),(522,355,348),(510,350,350),(549,238,341),(558,271,326),(555,266,379),(436,366,289)][j]
 extra['lead'+str(j)]=encode(crop_img('a',t,(429,440),xy),92)
for j,t in enumerate([131.86,137.05,141.4]):
 extra['exchange'+str(j)]=encode(crop_img('a',t,(448,284),(468,236,667)))
extra['wide']=encode(crop_img('a',205.1,(1130,637)),92)
extra['threenotes']=encode(crop_img('a',205.1,(1156,683),(526,247,599)),93)
(out/'new.json').write_text(json.dumps(extra))
print(len(extra),len((out/'new.json').read_bytes()))
