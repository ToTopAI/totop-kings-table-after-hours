"""Local narration scratch and pickup lines. Uses the E-drive ONNX runtime workspace."""
import os, sys
from pathlib import Path
import numpy as np, onnxruntime as ort, soundfile as sf
from kokoro_onnx import Kokoro
o=ort.SessionOptions();o.intra_op_num_threads=4;o.inter_op_num_threads=1
m=ort.InferenceSession('tools/voice/kokoro-v1.0.onnx',sess_options=o,providers=['CPUExecutionProvider'])
s=Kokoro.from_session(m,'tools/voice/voices-v1.0.bin')
def say(text,voice,rate=1.0):
 a,r=s.create(text,voice=voice,speed=rate,lang='en-us' if voice[0]=='a' else 'en-gb')
 return .8*a/max(abs(a)),r
def saveclip(phrase,path,v,rate=1.0):
 a,r=say(phrase,v,rate);sf.write(str(path),a,r,subtype='PCM_24')
 print(path,len(a)/r,phrase,flush=True)
if __name__=='__main__':
 if sys.argv[1]=='test':
  for voice in ['af_heart','bf_emma','am_michael','bf_isabella','bm_george','af_bella']:
   saveclip("Thirty percent of what? Here's how referrals work at King's Table.",'tests/'+voice+'.wav',voice)
 else:
  for i,phrase in enumerate([s for s in Path('src/lines.txt').read_text(encoding='utf8').splitlines() if s.strip()]):
   saveclip(phrase,'assets/voice/'+sys.argv[1]+'-'+str(i)+'.wav',sys.argv[1],float(sys.argv[2]))