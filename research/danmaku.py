from bili import *
import xml.etree.ElementTree as ET,zlib
for bv in sys.argv[1:]:
 d=view(bv) if not (BASE/('info_'+bv+'.json')).exists() else json.loads((BASE/('info_'+bv+'.json')).read_text())
 if not d:continue
 op=Path('research/notes')/('dm_'+bv+'.txt')
 if op.exists():continue
 try:
  cid=d['pages'][0]['cid']
  r=s.get('https://comment.bilibili.com/'+str(cid)+'.xml',timeout=14)
  r.raise_for_status();a=r.content
  if not a.startswith(b'<'):
   try:a=zlib.decompress(a,-15)
   except:pass
  root=ET.fromstring(a);txt=sorted((float(c.attrib['p'].split(',')[0]),str(c.text or '')) for c in root.findall('d'))
  print(bv,len(txt),flush=True)
  if txt:op.write_text('\n'.join(f'{t:.2f} '+line for t,line in txt))
 except Exception as e:print(bv,str(e)[:100],flush=True)
 time.sleep(2.8)
