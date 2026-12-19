"""Bundle only the two audience files. Assert that the checked MP4 and offline notebook are the distributed bytes."""
import json,hashlib,shutil,zipfile,os,tempfile
from pathlib import Path
repo=Path('research/review')
media=Path('deliverables/魔瓶追查')
nxt=repo/'check7'
names=['魔瓶追查.mp4','查证手记.html']
print('reading browser and decoder reports',flush=True)
web=json.loads((repo/'qa-page.json').read_text())
mov=json.loads((repo/'verification.json').read_text())
idx=json.loads((repo/'index.json').read_text())
assert not web['failures'] and len(web['voices'])==13 and len(web['jumps'])==mov['chapters']==20
assert len(web['views'])==12 and len(web['pours'])==11 and sum(x['count'] for x in web['lipframes'])==59
assert int(mov['video']['nb_frames'])==idx['total']==23376 and mov['audio_full']['largest_offset_in_segment_samples']==0
assert mov['audio_full']['minimum_correlation']>.95
def calc(f):
 h=hashlib.sha256()
 with f.open('rb') as src:
  for b in iter(lambda:src.read(2097152),b''):h.update(b)
 return h.hexdigest()
def install():
 manifest={}
 for name in names:
  source=nxt/name;dest=media/name
  tmp=dest.with_suffix('.preview')
  shutil.copy2(source,tmp)
  hk=calc(source);assert hk==calc(tmp)
  tmp.replace(dest)
  manifest[name]=dict(sha256=hk,bytes=dest.stat().st_size)
 pack=media.parent/'魔瓶追查-视频与手记.zip'
 tmp=pack.with_suffix('.zb')
 with zipfile.ZipFile(tmp,'w') as zf:
  for nm in names:
   zf.write(media/nm,arcname='魔瓶追查/'+nm,compress_type=zipfile.ZIP_STORED if nm.endswith('mp4') else zipfile.ZIP_DEFLATED)
 with zipfile.ZipFile(tmp) as zf:
  assert not zf.testzip() and zf.namelist()==['魔瓶追查/'+nm for nm in names]
  for nm in names:
   with zf.open('魔瓶追查/'+nm,'r') as fd:
    h=hashlib.sha256()
    for data in iter(lambda:fd.read(1048576),b''):h.update(data)
    assert h.hexdigest()==manifest[nm]['sha256']
 tmp.replace(pack)
 manifest[pack.name]=dict(sha256=calc(pack),bytes=pack.stat().st_size)
 (repo/'delivery.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
 print(manifest,flush=True)
 readme=Path('README.md');old=readme.read_text();mark='---\n\n# 旧版存档 · 魔壶拆解'
 assert mark in old
 readme.write_text((repo/'readme-header.md').read_text().strip()+'\n\n'+old[old.index(mark):])
if __name__=='__main__':install()
