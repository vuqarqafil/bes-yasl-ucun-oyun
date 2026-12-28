import json,subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor
S=json.load(open('score3.json'));b={}
for k,v in S.items():
    n=k.rsplit('.',1)[0]
    if n not in b or v[0]>b[n][0]:b[n]=[v[0],k]
A='/home/user/ravin-ferma/game/www/audio/'
def go(x):
    n,(r,k)=x
    a=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f'cand/{k}.wav','-f','f32le','-ar','44100','-ac','1','-'],capture_output=True).stdout,np.float32)
    e=np.where(abs(a)>abs(a).max()*.02)[0];y=a[max(0,e[0]-2600):e[-1]+6000]
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar','44100','-ac','1','-i','-','-af','afade=t=in:d=0.02,apad=pad_dur=0.12,loudnorm=I=-16:TP=-1.5','-ar','44100','-b:a','112k',A+n+'.mp3'],input=y.tobytes(),check=True)
    p=[]
    for i in range(0,len(y)-2400,2400):
        z=y[i:i+2400:3]
        if z.std()>.03:
            q=np.correlate(z,z,'full')[799:];m=36+q[36:200].argmax()
            if q[m]>.55*q[0]:p.append(14700/m)
    return n,round(float(np.median(p))) if p else 0,round(len(y)/44100,1)
with ThreadPoolExecutor(2) as x:R=list(x.map(go,b.items()))
print(sorted(R,key=lambda r:r[1])[:8],sorted(R,key=lambda r:-r[1])[:8],'median',np.median([r[1] for r in R]))
