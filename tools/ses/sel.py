# namizədləri nitq tanıma ilə qiymətləndirir: sel.py HİSSƏ/N -> score.<hissə>.json
import sys,re,difflib,glob,json,subprocess,os,numpy as np
sys.path.insert(0,'/home/user/ravin-ferma/tools');sys.dont_write_bytecode=True
from phrases import P
from faster_whisper import WhisperModel
i,n=map(int,sys.argv[1].split('/'));w=WhisperModel('/opt/tts/w',compute_type='int8',cpu_threads=2)
S=json.load(open('score.json')) if os.path.exists('score.json') else {}
def nm(s):
    s=re.sub(r"[^\w ]","",s.replace("İ","i").replace("I","ı").lower()).strip()
    for a,b in (("ravyn","ravin"),("raven","ravin"),("aferin","afərin"),("hayvan","heyvan")):s=s.replace(a,b)
    for k,v in enumerate("üç dörd beş altı yeddi səkkiz doqquz on".split(),3):s=re.sub(rf"\b{k}\b",v,s)
    return s
O={}
for f in sorted(f for f in glob.glob('cand/*.wav') if len(sys.argv)<3 or f.split('.')[-2] in sys.argv[2].split(','))[i::n]:
    k=f[5:-4]
    if k.rsplit('.',1)[0] not in P:continue
    if k in S or k.startswith('nums') or f.endswith('.t.wav'):continue
    a=np.frombuffer(subprocess.run(["ffmpeg","-loglevel","error","-i",f,"-f","f32le","-ar","16000","-ac","1","-"],capture_output=True).stdout,np.float32)
    t="".join(s.text for s in w.transcribe(a,language="az",beam_size=2,temperature=0,without_timestamps=True)[0]);p=P[k.rsplit('.',1)[0]]
    r=difflib.SequenceMatcher(None,nm(t),nm(p)).ratio();O[k]=[round(r,2),t.strip(),round(len(a)/16000/len(p),3)];json.dump(O,open(f'score.{i}.json','w'),ensure_ascii=False)
json.dump(O,open(f'score.{i}.json','w'),ensure_ascii=False)
