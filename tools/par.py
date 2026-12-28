import sys,numpy as np,subprocess
from faster_whisper import WhisperModel
f=sys.argv[1];a=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-f','f32le','-ar','44100','-ac','1','-'],capture_output=True).stdout,np.float32)
w=441;e=np.sqrt((a[:len(a)//w*w].reshape(-1,w)**2).mean(1));db=20*np.log10(e+1e-7)
nf=np.percentile(db,10);sp=np.percentile(db,95);print('uzunluq',round(len(a)/44100,1),'pik',round(float(abs(a).max()),3),'kəsilən',int((abs(a)>.99).sum()),'küy dB',round(nf,1),'nitq dB',round(sp,1),'SNR',round(sp-nf,1))
on=db>max(nf+10,sp-32);S=[];gap=int(sys.argv[2]) if len(sys.argv)>2 else 45
i=0
while i<len(on):
    if on[i]:
        j=i;l=i
        while j<len(on) and j-l<gap:
            if on[j]:l=j
            j+=1
        if l-i>=8:S.append((i,l+1))
        i=j
    else:i+=1
m=WhisperModel('/opt/tts/w',compute_type='int8',cpu_threads=4)
for k,(s,t) in enumerate(S,1):
    x=a[max(0,s-15)*w:(t+20)*w];y=np.interp(np.arange(0,len(x),44100/16000),np.arange(len(x)),x).astype(np.float32)
    print(k,f'{s/100:.2f}-{t/100:.2f}',f'{(t-s)/100:.2f}s',round(float(db[s:t].max()),1),"".join(q.text for q in m.transcribe(y,language='az',beam_size=2,temperature=0,without_timestamps=True)[0]).strip())
