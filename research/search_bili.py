from bili import *
for q in sys.argv[1:]:
 if not q.strip():continue
 try:
  q,p=(q.split(':')+[1])[:2]
  d=search(q,p)
 except Exception as e:print(q,e,flush=True)
 time.sleep(3.5)
