import sys
sys.path.insert(0,'edit')
from sheet import sheet
from media import *
import numpy as np
d=Path('work/tra');d.mkdir(exist_ok=True)
ts=[128.3,128.8,129.1,129.35,129.75,130.2,130.5,130.85,131.13,131.4,131.75,132,132.25,132.5,133,133.5,134,134.4,134.8,135.2,135.45,135.8,136.15,136.5,136.8,137.1,137.4,137.7,138,138.35,138.6,139,139.6,139.95,140.4,140.65,141.1,141.4,141.8,142.2,142.5,142.84,143.2,143.65,144.]
fs=[]
for t in ts:
 s=begin(400,300);im=at(t);image(im,0,0,400,300,(570,200,800,600))
 for j in range(300,685,50):
  line(j-285,0,j-285,300,alpha('9AFEAD',.25),1)
  ct(j-285,12,str(j),15,GOLD,600,NUM)
 for j in range(150,400,50):
  line(0,j-100,400,j-100,alpha(AQUA,.33),1)
  text(4,j-100,str(j),14,GOLD,600,ff=NUM)
 p=d/(str(t)+'.jpg');save(s,p);fs.append(p)
sheet(fs,'cal',None,290,5,5)
