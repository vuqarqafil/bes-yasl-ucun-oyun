# cut.py YAZI.wav SEQ.txt İLK_NÖMRƏ [atılan seqmentlər,..]: valideyn yazısını siyahi.json-a görə kəsir
import sys,re,json,subprocess,numpy as np
f,t,n0=sys.argv[1],sys.argv[2],int(sys.argv[3]);skip=set(map(int,sys.argv[4].split(','))) if len(sys.argv)>4 else set()
J=json.load(open('/home/user/ravin-ferma/tools/siyahi.json'));J.update(json.load(open('/home/user/ravin-ferma/tools/siyahi2.json')));J.update(json.load(open('/home/user/ravin-ferma/tools/siyahi3.json')));R=44100
a=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-f','f32le','-ac','1','-ar',str(R),'-'],capture_output=True).stdout,np.float32)
n=n0
for l in open(t):
    m=re.match(r'(\d+) ([\d.]+)-([\d.]+) \S+ \S+ (.*)',l)
    if not m or int(m[1]) in skip:continue
    s,e=float(m[2]),float(m[3]);x=a[int((s-.07)*R):int((e+.12)*R)].copy()
    w=441;d=20*np.log10(np.sqrt((x[:len(x)//w*w].reshape(-1,w)**2).mean(1))+1e-7);q=d<d.max()-38;out=[];i=0;P=[]
    while i<len(d):
        j=i
        while j<len(d) and q[j]==q[i]:j+=1
        k=x[i*w:j*w]
        if q[i] and j-i>42 and i>0 and j<len(d):
            P.append((j-i)/100);h=21*w;g=np.linspace(1,0,441);k=np.concatenate([k[:h],k[-h:]])
        out.append(k);i=j
    y=np.concatenate(out);y[:600]*=np.linspace(0,1,600);y[-2500:]*=np.linspace(1,0,2500);k=J[str(n)][1]
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(R),'-ac','1','-i','-','-af','highpass=f=70,apad=pad_dur=0.12,loudnorm=I=-16:TP=-1.5','-ar',str(R),'-b:a','112k',f'par/out/{k}.mp3'],input=y.astype(np.float32).tobytes(),check=True)
    print(n,k,f'{e-s:.1f}->{len(y)/R:.1f}s',P,'|',J[str(n)][2],'|',m[4]);n+=1
print('növbəti:',n)
