import json,sys
from vx import *
sys.path.insert(0,'/home/user/ravin-ferma/tools');sys.dont_write_bytecode=True
from phrases import P
m=load();sr=m.tts_model.sample_rate
a0,a1=map(int,sys.argv[1:3])
for s in range(a0,a1):
    for k in json.load(open('weak.json')):
        f=f'cand/{k}.{s}.wav'
        if os.path.exists(f):continue
        torch.manual_seed(s);a=m.generate(text='(cheerful, warm, clear)'+P[k],reference_wav_path='try/d1.wav',cfg_value=2.0+.4*(s%2),inference_timesteps=10,normalize=False,max_len=140);sf.write(f+'.t.wav',a,sr);os.rename(f+'.t.wav',f);print(k,s,flush=True)
print('DONE4',flush=True)
