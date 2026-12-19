from bili import *
for t in sys.argv[1:]:
 try:
  r=s.get('https://b23.tv/'+t,allow_redirects=False,timeout=10)
  print(t,r.status_code,r.headers.get('location','').split('?')[0])
 except Exception as e:print(str(e))
