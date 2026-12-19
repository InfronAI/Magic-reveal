from essay import *
import sys
if __name__=='__main__':
 for arg in sys.argv[1:]:
  k,_,q=arg.partition('@')
  if k.startswith('all'):
   li=list(sc.timeline)[1:]
   if k=='all1':li=li[:li.index('antique')]
   if k=='all2':li=li[li.index('antique'):]
  else:li=[k]
  for code in li:
   z=sc.timeline[code];ratio=float(q) if q else .61
   f=round(z.start+ratio*(z.end-z.start-1))
   print(code,f,flush=True)
   preview(lambda:essay(f),code+q,928)

