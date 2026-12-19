from offset import *
from alignment import *
import sys
def getoffset(k):
 a=read('BV1ub');b=read(k)
 out=[]
 for i in (3,20,24,37,46,55,63,71,80,90,100,110,121,130,139,151,165,176,188,200,211,218):
  y=a[i*2000:(i+6)*2000];z=signal.correlate(b,y,mode='valid',method='fft');j=int(z.argmax());x=b[j:j+len(y)]
  co=float(np.corrcoef(y,x)[1,0]);sh=j/2000-i
  if co>.17:out.append([i,sh,co])
 print(k,np.round(out,3).T,flush=True)
 return np.array(out)
if __name__=='__main__':
 for k in sys.argv[1:]:getoffset(k)
