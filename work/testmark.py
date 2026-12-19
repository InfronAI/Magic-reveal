from media import *
s=begin(1280,718)
for t in (60.333,44.33,56.8,128.23,169.95,204.66,218.12):
 shot(t);live_marks(t);save(s,'work/check/mark%d.jpg'%int(t))
