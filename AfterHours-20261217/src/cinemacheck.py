"""Match the real-time projection to the complete offline camera, sample for sample."""
from slate import ROOT
from pathlib import Path
from hashlib import sha256
import numpy as np, soundfile as sf, os, sys, subprocess as sp, json, tempfile
D=ROOT/'play'
OUT=ROOT/'proof'
def jsonload(f):return json.loads(f.read_bytes())
def measure(exe=None):
 assert Path(os.environ['TEMP']).drive.upper()=='E:'
 tag='release' if exe else 'source'
 log=ROOT/'logs'/('cinema-'+tag+'.log')
 capture=OUT/('theatre-'+tag+'-motion.json')
 args=[exe] if exe else [D/'engine/Godot_v4.7.1-stable_win64.exe','--path',D/'source']
 args+=['--headless','--disable-render-loop','--audio-driver','Dummy','--fixed-fps','60','--quit-after','2980','--log-file',log,'--','cinemacheck','lens=.83','logposes='+capture.as_posix()]
 r=sp.run(args,creationflags=sp.CREATE_NO_WINDOW,timeout=110,capture_output=True)
 txt=log.read_text(encoding='utf8')
 print(txt[-684:])
 assert r.returncode==0 and 'ERROR' not in txt.upper() and 'NATIVE THEATRE FINISHED 2940 poses, door 1.0 cards 14'in txt
 pose=np.array(jsonload(capture))
 original=np.vstack([jsonload(D/'capture'/q/'fmotion.json')for q in ('carmine','carmine-album')])
 assert pose.shape==original.shape==(2940,9)
 sig=np.max(np.abs(original-pose),axis=0)
 print(tag,'maximum deviations',sig)
 assert np.max(sig)<2.e-5
 audio,rate=sf.read(D/'source/sound/screening.wav',dtype='float32')
 ref,ref_rate=sf.read(ROOT/'edit/audio/walk-carmine-suite-master.wav',dtype='float32')
 assert ref.shape==audio.shape==(49*48000,2) and rate==ref_rate==48000
 diff=float(10*np.log10(np.mean((ref-audio)**2)))
 assert diff<-94
 result=dict(samples=len(pose),max_camera_error=sig.tolist(),pcm_error_dbfs=diff,sampleRate=48000,replay='ok',keys='cinemacheck',camera='carmine',cards=14)
 (OUT/('19-Theatre-'+tag+'.json')).write_text(json.dumps(result,indent=1),encoding='utf8')
 print('Camera and sound matched at all frames',diff,flush=True)
if __name__=='__main__':measure((D/'win64/bin/TheLastTurn.exe')if '--release'in sys.argv else None)