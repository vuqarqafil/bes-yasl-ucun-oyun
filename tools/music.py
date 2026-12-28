"""Orijinal musiqi və cizgi filmi səsləri: music.py OUT_DIR"""
import sys,subprocess,numpy as np
sr=44100;out=sys.argv[1];R=np.random.default_rng(4)
f=lambda n:440*2**((n-69)/12)
def env(n,a,d):t=np.arange(n)/sr;return np.minimum(t/a,1)*np.exp(-t/d)
def mar(n,v):L=int(sr*.9);t=np.arange(L)/sr;q=f(n);return v*env(L,.003,.22)*(np.sin(6.283*q*t)+.35*np.exp(-t/.05)*np.sin(6.283*q*3.93*t)+.12*np.exp(-t/.02)*np.sin(6.283*q*9.2*t))
def box(n,v,d=.9):L=int(sr*2.2);t=np.arange(L)/sr;q=f(n);return v*env(L,.002,d)*(np.sin(6.283*q*t)+.3*np.exp(-t/.25)*np.sin(6.283*q*2*t)+.22*np.exp(-t/.08)*np.sin(6.283*q*5.4*t))
def uke(n,v,L=.8):
    N=int(sr/f(n));b=R.uniform(-1,1,N);b=np.convolve(b,np.ones(4)/4,'same');L=int(sr*L);y=np.empty(L+N);y[:N]=b
    for i in range(N,L+N,N-1):
        m=min(N-1,L+N-i);y[i:i+m]=.497*(y[i-N:i-N+m]+y[i-N+1:i-N+1+m])
    e=np.minimum(1,(L-np.arange(L))/2000);return v*y[N:]*e
def bass(n,v,L=.42):L=int(sr*L);t=np.arange(L)/sr;return v*np.minimum(1,(L-np.arange(L))/3000)*env(L,.008,.35)*(np.sin(6.283*f(n)*t)+.3*np.sin(12.566*f(n)*t))
def shk(v,d=.035):L=int(sr*.12);x=R.normal(0,1,L);x=np.diff(x,prepend=0);return v*x*env(L,.008,d)
def kick(v):L=int(sr*.2);t=np.arange(L)/sr;return v*np.sin(6.283*(50*t+7*(1-np.exp(-t*30))))*np.exp(-t/.07)
def flute(n,v,d):L=int(sr*d);t=np.arange(L)/sr;q=f(n);vb=.006*np.sin(6.283*5*t)*np.minimum(1,t/.3);p=6.283*q*np.cumsum(1+vb)/sr;return v*np.minimum(1,t/.05)*np.minimum(1,(L-np.arange(L))/3500)*(np.sin(p)+.18*np.sin(2*p)+.06*np.sin(3*p)+.012*R.normal(0,1,L))
class Mix:
    def __init__(s,sec):s.n=int(sec*sr);s.b=np.zeros((s.n,2))
    def add(s,t,x,pan=0):
        i=(int(t*sr)+np.arange(len(x)))%s.n;np.add.at(s.b,(i,0),x*(1-max(0,pan)));np.add.at(s.b,(i,1),x*(1+min(0,pan)))
    def save(s,name):
        x=s.b.copy()
        for d,g in((.031,.18),(.047,.14),(.083,.1),(.131,.07)):x+=g*np.roll(s.b[:,::-1],int(d*sr),0)
        x=np.tanh(x/abs(x).max()*1.25)*.8;w(name,x,2,'ogg')
def w(name,x,ch=1,ext='mp3'):subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(sr),'-ac',str(ch),'-i','-',*(['-c:a','libvorbis','-q:a','5'] if ext=='ogg' else ['-b:a','96k']),f'{out}/{name}.{ext}'],input=x.astype(np.float32).tobytes(),check=True)
C={'C':[60,64,67],'F':[60,65,69],'G':[59,62,67],'Am':[60,64,69],'Dm':[62,65,69],'Em':[59,64,67]};Bs={'C':36,'F':41,'G':43,'Am':45,'Dm':38,'Em':40}
def song(name,bpm,parts,lead):
    b=60/bpm;bars=[x for p in parts for x in p];m=Mix(len(bars)*4*b)
    for i,(ch,mel) in enumerate(bars):
        T=i*4*b;sec=i//8
        for k,n in enumerate((Bs[ch],Bs[ch]+7,Bs[ch],Bs[ch]+7)):m.add(T+k*b,bass(n+(12 if n<40 else 0),.5 if k%2==0 else .33))
        for k in(.5,1.5,2,2.5,3.5) if i%2 else(.5,1.5,2.5,3,3.5):
            for j,n in enumerate(C[ch]):m.add(T+k*b+j*.012,uke(n+0,.17,.5),(-.35+.1*j))
        for k in range(8):m.add(T+k*b/2+(.03 if k%2 else 0),shk(.05 if k%2 else .03),.4)
        m.add(T,kick(.5));m.add(T+2*b,kick(.4))
        for t,n,d in mel:
            if lead[sec%len(lead)]=='m':m.add(T+t*b,mar(n,.5),.1)
            elif lead[sec%len(lead)]=='f':m.add(T+t*b,flute(n,.26,d*b*.95),.1);
            else:m.add(T+t*b,mar(n,.38),.1);m.add(T+t*b,box(n+12,.13),-.2)
    m.save(name)
A1=[('C',[(0,72,1),(1,76,.5),(1.5,79,1),(2.5,76,.5),(3,74,1)]),('F',[(0,72,.5),(.5,74,.5),(1,77,1),(2,76,.5),(2.5,72,1.5)]),('G',[(0,71,1),(1,74,.5),(1.5,79,1),(2.5,77,.5),(3,74,1)]),('C',[(0,76,1.5),(1.5,74,.5),(2,72,2)]),
 ('Am',[(0,76,.5),(.5,76,.5),(1,81,1),(2,79,.5),(2.5,76,1.5)]),('F',[(0,77,.5),(.5,77,.5),(1,81,1),(2,79,.5),(2.5,77,1.5)]),('G',[(0,79,.5),(.5,77,.5),(1,76,.5),(1.5,74,.5),(2,71,1),(3,74,1)]),('C',[(0,72,1),(1,76,1),(2,72,2)])]
B1=[('F',[(0,69,1),(1,72,1),(2,77,2)]),('C',[(0,76,1),(1,72,1),(2,67,2)]),('G',[(0,71,.5),(.5,72,.5),(1,74,1),(2,79,2)]),('Am',[(0,76,1.5),(1.5,74,.5),(2,72,2)]),('F',[(0,69,1),(1,72,1),(2,77,1),(3,81,1)]),('C',[(0,79,1.5),(1.5,76,.5),(2,72,2)]),('Dm',[(0,74,.5),(.5,77,.5),(1,81,1),(2,79,.5),(2.5,77,1.5)]),('G',[(0,79,1),(1,74,1),(2,71,1),(3,74,1)])]
song('m_day',112,[A1,B1,A1,B1],['m','f','b','f'])
song('m_drive',138,[B1,A1],['m','b'])
b=60/84;m=Mix(16*3*b);L=[('C',[76,79,84]),('Am',[76,81,79]),('F',[72,77,81]),('G',[79,74,71]),('C',[72,76,79]),('F',[81,77,72]),('G',[74,79,77]),('C',[76,72,None])]*2
for i,(ch,mel) in enumerate(L):
    T=i*3*b;m.add(T,box(Bs[ch]+12,.35,1.4))
    for k in(1,2):
        for n in C[ch][:2+i%2]:m.add(T+k*b,box(n,.13,.8),-.3)
    for k,n in enumerate(mel):
        if n:m.add(T+k*b,box(n,.36,1.1),.15)
    m.add(T,np.concatenate([flute(C[ch][0]-12,.07,3*b)]),.2)
m.save('m_night')
# heyvan səsləri
from numpy.fft import rfft,irfft,rfftfreq
def form(x,F):X=rfft(x);q=rfftfreq(len(x),1/sr);H=sum(g/(1+((q-c)/bw)**2) for c,bw,g in F);return irfft(X*H,len(x))
def saw(fr):p=np.cumsum(fr)/sr;return 2*(p%1)-1
nz=lambda x:x/abs(x).max()*.8
q=[]
for k in range(3):
    n=int(sr*.17);t=np.arange(n)/sr;fr=300-420*t+R.normal(0,1);q+= [form(saw(np.full(n,fr) if np.isscalar(fr) else fr)+.15*R.normal(0,1,n),[(1150,170,1),(2400,300,.7),(600,120,.35)])*np.sin(np.pi*np.minimum(1,t/.17))**.5,np.zeros(int(sr*.08))]
w('a_duck',nz(np.concatenate(q)))
n=int(sr*1.35);t=np.arange(n)/sr;fr=(820-330*t/1.35+130*np.sin(np.pi*np.minimum(1,t/.35)))*(1+.09*np.sin(6.283*11*t)*np.minimum(1,t/.25));w('a_horse',nz(form(saw(fr)+.12*R.normal(0,1,n),[(1000,220,1),(1900,300,.8),(3100,500,.4)])*np.minimum(1,t/.04)*np.exp(-t/.9)*(1+.45*np.sin(6.283*11*t+1))*np.minimum(1,(1.35-t)/.15)))
q=[]
for k in range(2):n=int(sr*.11);t=np.arange(n)/sr;q+=[np.sin(6.283*np.cumsum(1250+650*np.sin(np.pi*t/.11))/sr)*np.sin(np.pi*t/.11),np.zeros(int(sr*.07))]
w('a_rabbit',nz(np.concatenate(q))*.6)
# mühərrik döngüsü (tam dövrlər — fasiləsiz)
n=sr;t=np.arange(n)/sr;x=sum(np.sin(6.283*28*h*t+h)/h**.8*(1+.5*np.sin(6.283*14*t+h)) for h in range(1,14));w('l_engine',np.tanh(nz(x)*1.6)*.7,1,'ogg')
