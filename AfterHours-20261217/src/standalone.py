"""Native player edition for The Last Turn. The package is relocatable and contains the Windows release runtime."""
from pathlib import Path
import zipfile,sys,os,shutil,subprocess as sp,hashlib,json
import stage as legacy
from slate import ROOT
base=ROOT/'play'
out=base/'win64'
bin=out/'bin'
final=base/'export'/'19-The-Last-Turn-Player-Win64.zip'
flags=sp.CREATE_NO_WINDOW
def rundir(cmd,log):
 r=sp.run(list(map(str,cmd)),check=False,cwd=out,creationflags=flags,capture_output=True,timeout=180)
 if log.is_file():print(log.read_text(encoding='utf-8')[-581:])
 if r.returncode:
  raise ValueError((r.returncode,(r.stdout+r.stderr)[-600:]))
def game():
 bin.mkdir(parents=True,exist_ok=True)
 (out/'runtime').mkdir(parents=True,exist_ok=True)
 src=base/'source'
 paths=[p.relative_to(src).as_posix() for p in legacy.contents() if src in p.parents]
 locator=ROOT/'edit'/'player-contents.json'
 locator.write_text(json.dumps(paths,indent=2))
 for f in ['project.godot','walk.tscn','walk.gd','film/indirect.ktl','models/lane.ktm','sound/rose.wav','sound/screening.wav','cinema.gd','arrival.gd','film/after-dark.png']:assert f in paths,f
 log=ROOT/'logs'/'mk-player.log'
 editor=base/'engine'/'Godot_v4.7.1-stable_win64.exe'
 cmd=[editor,'--headless','--path',src,'--audio-driver','Dummy','--log-file',log,'--script',ROOT/'src'/'compile_pack.gd','--',locator,bin/'TheLastTurn.pck']
 rundir(cmd,log)
 shutil.copy2(ROOT/'tools'/'player'/'windows_release_x86_64.exe',bin/'TheLastTurn.exe')
 log=ROOT/'logs'/'release-player.log'
 rundir([bin/'TheLastTurn.exe','--headless','--disable-render-loop','--audio-driver','Dummy','--fixed-fps','60','--quit-after','3060','--log-file',log,'--','verify'],log)
 text=log.read_text(encoding='utf8')
 assert 'ERROR' not in text.upper() and 'REACHED TABLE. DOOR OPEN 1.0' in text.upper(),text[-433:]
 from cinemacheck import measure
 measure(bin/'TheLastTurn.exe')
 craft()
def craft():
 launcher=(base/'Play.cmd').read_text()
 start=launcher.index('set "SCENE=')
 end=launcher.index('set "WORK=')
 launcher=launcher[:start]+'set "SCENE=%ROOT%bin"\nset "GODOT=%ROOT%bin\\TheLastTurn.exe"\n'+launcher[end:]
 launcher=launcher.replace('project.godot','TheLastTurn.pck').replace('--path "%SCENE%"','').replace('Extract the entire The Last Turn folder','Extract the entire The Last Turn folder')
 (out/'Play.cmd').write_text(launcher,encoding='ascii')
 shutil.copy2(base/'Lite.cmd',out/'Lite.cmd')
 shutil.copy2(base/'Cinema.cmd',out/'Cinema.cmd')
 readme=(base/'README.md').read_text(encoding='utf8')
 readme=readme.replace('原生工程入口为 ' + chr(96)+'source/project.godot'+chr(96)+'。','解压后请通过启动脚本运行，以便将运行数据保存在同盘。此包使用发行版运行时。')
 readme=readme.replace('这是含有源码和编辑器的版本。另有只含运行时和游戏包的 Windows 轻装版。','')
 (out/'README.md').write_text(readme,encoding='utf8')
 shutil.copytree(base/'credits',out/'credits',dirs_exist_ok=True)
 test='The Last Turn'
 check={}
 tmp=final.with_suffix('.tmp')
 with zipfile.ZipFile(tmp,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=4) as z:
  for p in sorted(out.rglob('*')):
   if p.is_file() and p.relative_to(out).parts[0]!='runtime':
    name=p.relative_to(out).as_posix()
    if name not in ['Play.cmd','Lite.cmd','Cinema.cmd','README.md','bin/TheLastTurn.exe','bin/TheLastTurn.pck'] and not name.startswith('credits/'):raise ValueError(name)
    with p.open('rb')as f:check[name]=hashlib.file_digest(f,'sha256').hexdigest()
    z.write(p,test+'/'+name)
  z.writestr(test+'/manifest.json',json.dumps(check,indent=2))
 with zipfile.ZipFile(tmp)as z:
  assert z.testzip() is None
  z.extractall(base/'export'/'release-test')
 dest=base/'export'/'release-test'/test
 for n,s in check.items():
  with (dest/n).open('rb')as f:assert hashlib.file_digest(f,'sha256').hexdigest()==s
 rv=sp.run(['cmd.exe','/d','/c','Play.cmd','check'],cwd=dest,creationflags=flags,timeout=110,capture_output=True)
 assert rv.returncode==0,(rv.stdout+rv.stderr)[-456:]
 verify=(dest/'runtime'/'walktest.log').read_text(encoding='utf8')
 assert 'ERROR' not in verify.upper() and 'REACHED TABLE. DOOR OPEN 1.0' in verify.upper()
 cv=sp.run(['cmd.exe','/d','/c','Play.cmd','cinecheck'],cwd=dest,creationflags=flags,timeout=110,capture_output=True)
 assert cv.returncode==0,(cv.stdout+cv.stderr)[-436:]
 cinema=(dest/'runtime'/'cinemacheck.log').read_text(encoding='utf8')
 assert 'ERROR' not in cinema.upper() and 'NATIVE THEATRE FINISHED 2940 poses, door 1.0 cards 14' in cinema
 tmp.replace(final)
 with final.open('rb')as f:sha=hashlib.file_digest(f,'sha256').hexdigest()
 (ROOT/'proof/19-Native-Windows.json').write_text(json.dumps(dict(files=check,sha256=sha,size=final.stat().st_size,walktest=verify,cinematest=cinema),indent=2),encoding='utf8')
 print('STAGED and walked',len(check),'files',final.stat().st_size,final)
if __name__=='__main__':game()