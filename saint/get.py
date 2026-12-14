import requests,concurrent.futures as cf,hashlib,re
from pathlib import Path
src='https://sourceforge.net/projects/saint-apms/files/'
s=requests.get(src,timeout=20).text
Path('sf.html').write_text(s,encoding='utf8')
names=['SAINTexpress_v3.6_Win64_binaries.zip','SAINTexpress-manual.docx','SAINTexpress_v3.6.3__2018-03-09.tar.gz']
def get(n):
 for url in ['https://downloads.sourceforge.net/project/saint-apms/'+n,src+n+'/download','https://master.dl.sourceforge.net/project/saint-apms/'+n+'?viasf=1']:
  try:
   r=requests.get(url,timeout=15)
   print(n,r.status_code,len(r.content),r.content[:8],flush=True)
   if r.content[:2] in (b'PK',b'\x1f\x8b'):
    h=hashlib.sha1(r.content).hexdigest()
    print(n,h,h in s,flush=True)
    Path(n).write_bytes(r.content)
    break
  except Exception as e: print(str(e)[:150])
with cf.ThreadPoolExecutor(4) as pool:list(pool.map(get,names))
