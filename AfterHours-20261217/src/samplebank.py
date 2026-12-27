"""Source of the individual orchestral notes for the original cues. VSCO 2 CE, CC0 1.0."""
import json,hashlib,subprocess,re,urllib.parse,concurrent.futures
from pathlib import Path
base=Path(__file__).resolve().parent.parent/'assets/orchestra'
index=json.loads((base/'index.json').read_bytes())
library={
 'vn':['Strings/Violin Section/susVib','v2',56,83],
 'va':['Strings/Viola Section/susvib','v1',48,69],
 'vc':['Strings/Cello Section/susvib','v3',36,59],
 'vcSp':['Strings/Cello Section/spic','v2',36,62],
 'vcP':['Strings/Cello Section/pizzT','v2',36,62],
 'vnP':['Strings/Violin Section/Pizz','v2',56,81],
 'vnT':['Strings/Violin Section/Trem','v1',56,81],
 'cb':['Strings/Solo Contrabass/SusNV','v3',28,43],
 'hp':['Strings/Harp','mf',43,101],
 'hn':['Brass/F Horn/sus','v2',43,64],
 'cl':['Woodwinds/Clarinet/susLong','v2',50,77],
 'fl':['Woodwinds/Flute/expvib','v1',60,86],
 'gl':['Percussion/Glock','medium',60,112],
}
perc={
 'bd':'BDrumNewhit_v4_rr1_Sum','cym':'susCymb1-hit_mp_rr1','ride':'susCymb1-hitstick_mp_rr2',
 'roll':'susCymb1-cresc-Short_v1','bow':'susCymb1-bow-1','tym':'Timpani/Timpani2_Hit_v3_rr1_Sum','troll':'Timpani/Rolls/Timpani3_Roll_v3_rr1_Sum'}
def choose():
 pick={}
 for e in index['tree']:
  path=e['path'];stem=Path(path).stem;d=path.rpartition('/')[0]
  if path in ('LICENSE','README.md'):pick[path]=e
  if not path.endswith('.wav'):continue
  for ins,name in perc.items():
   if path=='Percussion/'+name+'.wav':pick[ins+'.wav']=e
  for ins,(directory,vel,mn,mx) in library.items():
   if d!=directory or vel not in stem.split('_') or 'rr2' in stem.lower() or stem.endswith('_2'):continue
   m=re.search(r'_([A-G])(#?)(\d)(?:_|$)',stem)
   if not m:continue
   note=(int(m[3])+2)*12+[0,2,4,5,7,9,11]['CDEFGAB'.index(m[1])]+int(bool(m[2]))
   if mn<=note<=mx:pick[ins+'-'+str(note)+'.wav']=e
 return pick
def download(item):
 n,e=item
 local=base/n
 def match():
  if not local.exists() or e['size']!=local.stat().st_size:return False
  data=local.read_bytes()
  return hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==e['sha']
 if not match():
  url='https://raw.githubusercontent.com/sgossner/VSCO-2-CE/'+index['sha']+'/'+urllib.parse.quote(e['path'])
  for trial in range(2):
   res=subprocess.run(['curl.exe','-fLsS','--retry','2','--connect-timeout','10','--max-time','55','-o',str(local),url],capture_output=True)
   if match():break
   url=url.replace(index['sha'],'master')
  if not match():
   print('FAILED',n,res.stderr[:96],flush=True);return False
  print(n,flush=True)
 return True
if __name__=='__main__':
 pick=choose()
 (base/'chosen.json').write_text(json.dumps(pick,indent=2),encoding='utf8')
 print(len(pick),'sources',round(sum(e['size'] for e in pick.values())/1024**2),'MiB')
 with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
  ok=list(pool.map(download,pick.items()))
 print(sum(ok),'files verified',len(ok)-sum(ok),'failed')
