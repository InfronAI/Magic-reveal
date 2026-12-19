import requests,concurrent.futures,pathlib
h={'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36','Referer':'https://www.bilibili.com/','Accept':'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8','Sec-Fetch-Dest':'document','Sec-Fetch-Mode':'navigate'}
def get(item):
 n,url=item
 try:
  r=requests.get(url,headers=h,timeout=25)
  print(n,r.status_code,len(r.content),r.text[:250],flush=True)
  pathlib.Path('work/'+n).write_bytes(r.content)
 except Exception as e: print(str(e))
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(4) as p:list(p.map(get,[('bv.html','https://www.bilibili.com/video/BV18pW968ED5/'),('bv.json','https://api.bilibili.com/x/web-interface/view?bvid=BV18pW968ED5'),('bvm.html','https://m.bilibili.com/video/BV18pW968ED5')]))
