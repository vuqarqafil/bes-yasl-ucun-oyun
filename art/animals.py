# heyvanlar (oyundakı ölçülərə uyğun)
from sdf import *
N=Noise(9);H=hexc;one=lambda p:np.ones_like(p)
def tone(a,b,f=9,k=.45):a=H(a);b=H(b);return lambda p:mixc(a*one(p),b,k+.9*N(p,f))
class C:
    def __init__(s,lo,hi,res,tri=4200,tex=512):s.G=[];s.b=[('body',None,(0,0,0),None)];s.d=dict(lo=lo,hi=hi,res=res,tri=tri,tex=tex);s.legs=[]
    def add(s,f,c,rel=None,tag=None):s.G.append((f,c,rel,tag) if tag else (f,c,rel));return s
    def spine(s,*seg):s.b[0]=('body',None,(0,0,0),list(seg));return s
    def bone(s,n,par,piv,*seg):s.b.append((n,par,piv,list(seg)));return s
    def eyes(s,x,y,z,r,ir=('#2a140b','#6b3a1c'),white=.12,lash=0,ry=1.18,rz=.82,lid='#2a1710',lids=1,hd=1,yaw=0):
        k=r;Ry=rot(0,yaw,0);
        def loc(p):q=np.concatenate([np.abs(p[...,:1]),p[...,1:]],-1)-A(x,y,z);return q@Ry
        ball=lambda p:ell((0,0,0),(k,k*ry,k*rz))(loc(p))
        def col(p):
            q=loc(p)/k;u=q[...,0]+.02;v=q[...,1]-.04;R=np.hypot(u,v/1.06);c=H('#ffffff')*one(p);a=1-white;c=mixc(c,H(ir[0]),ss(a+.02,a-.05,R));c=mixc(c,H(ir[1]),ss(a-.1,a-.17,R)*ss(.25,-.55,v));c=mixc(c,H('#0b0504'),ss(.54,.47,R));sx=q[...,0]*np.sign(p[...,0]);c=mixc(c,H('#ffffff'),ss(.32,.25,np.hypot(sx+.28,v-.36)));return mixc(c,H('#ffffff'),.8*ss(.16,.11,np.hypot(sx-.3,v+.36)))
        s.add(ball,col,None,'eye');s.sock=lambda f:sub(f,lambda p:ell((0,0,k*.78),(k*.98,k*ry*.97,k*.58))(loc(p)),k*.5)
        if lids:
            P=[(-.96,.84,.8),(-.45,1.2,.74),(.32,1.3,.52),(1.03,.95,0)];W=lambda sg:[A(sg,1,1)*(A(x,y,z)+Ry@(A(*q)*k)) for q in P];L=[chain([tuple(q) for q in W(sg)],[.035*k,.085*k,.12*k,.06*k]) for sg in(1,-1)]
            if lash:
                for sg in(1,-1):
                    for i in range(3):a=A(.6+.2*i,1.18-.16*i,.4-.2*i);e=A(1.0+.32*i,1.75-.28*i,.62-.25*i);L.append(cone(tuple(A(sg,1,1)*(A(x,y,z)+Ry@(a*k))),tuple(A(sg,1,1)*(A(x,y,z)+Ry@(e*k))),.13*k,.04*k))
            s.add(smin(.1*k,*L),lid,None,'eye')
        s.bone('eyes',hd,(0,y,z));s.b[-1]=('eyes',hd,(0,y,z),'eye');return s
    def done(s):s.d.update(g=s.G,bones=s.b);return s.d
def smile(y,c,w,zm,t=.01):return lambda p:np.maximum(np.maximum(np.abs(p[...,1]-(y+c*p[...,0]**2))-t,np.abs(p[...,0])-w),zm-p[...,2])
def fur(c1,c2,f=5,belly=None,by=None,bw=.15,st=(1,3,1)):
    b=tone(c1,c2,f)
    def g(p):
        c=b(p)
        if belly is not None:c=mixc(c,H(belly),ss(by+bw,by-bw,p[...,1]))
        return c*(1+.07*N(p*A(*st),22))[...,None]
    return g
frel=lambda a=.0035,f=24,st=(1,2.6,1):(lambda p:a*N(p*A(*st),f))
def legs4(c,x,zf,zb,hy,rt,rb,foot=0):
    f=lambda z,k:mir(chain([(x,hy,z),(x*1.04,hy*.52,z+.03*k),(x*1.03,max(foot,rb),z)],[rt,(rt+rb)/2*.92,rb],.06))
    for z,k in((zf,1),(zb,-1)):
        for sg in(-1,1):c.bone(f'leg{len(c.legs)}',None,(sg*x,hy,z),((sg*x*1.02,hy*.62,z),(sg*x*1.03,.05,z),rb*1.1));c.legs.append(1)
    return f(zf,1),f(zb,-1)
def hoof(c,x,zs,r,col=('#4a3a34','#8a7364')):c.add(smin(.01,*[mir(inter(cone((x*1.03,.15,z),(x*1.03,.0,z+.02),r*1.02,r*1.25),lambda p:np.abs(p[...,1]-.065)-.065,.02)) for z in zs]),tone(*col,12))
def cow(calf=0):
    c=C((-.75,-.02,-1.25),(.75,2.34,1.52),.0125,5200);c.spine(((0,1.1,-.6),(0,1.12,.45),.42)).bone('head',0,(0,1.45,.68),((0,1.55,.88),(0,1.72,1.15),.28))
    lf,lb=legs4(c,.275,.47,-.62,.85,.2,.105);w1,b1,b2=('#fff8ee','#4a2c20','#7a4a34') if not calf else ('#fff3e2','#b86a34','#dc9458')
    body=smin(.18,ell((0,1.06,-.1),(.5,.48,.72)),ell((0,1.12,.42),(.4,.42,.38)),ell((0,1.1,-.6),(.42,.42,.35)));nk=cone((0,1.25,.55),(0,1.62,.85),.3,.25);sk=smin(.12,ell((0,1.74,.95),(.3,.3,.3)),ell((0,1.86,.85),(.25,.21,.23)))
    f=smin(.1,body,lf,lb,nk,sk);f=smin(.05,f,mir(sub(ell((.42,1.83,.83),(.19,.09,.05),rot(0,-.2,.12)),ell((.44,1.835,.88),(.14,.055,.035),rot(0,-.2,.12)),.02)));c.eyes(.17,1.8,1.145,.088,lash=1);f=c.sock(f)
    def coat(p):
        n=N.fbm(p*A(1,1,.9)+A(.35,.2,.15),2.1,2)+.12*N(p,9);s=ss(.02,.06,n)*(p[...,1]>.42);s=np.maximum(s,ss(.0,.03,.27-np.hypot((p[...,0]-.2)/1.,(p[...,1]-1.84)/1.25))*(p[...,2]>.75)*(p[...,0]>.055));s=s*(1-ss(.1,.05,np.abs(p[...,0]))*(p[...,2]>.95));q=mixc(H(w1)*one(p),mixc(H(b1)*one(p),H(b2),.45+.45*N.fbm(p,5,2)),s);e=(np.abs(p[...,0])>.3)*(p[...,1]>1.7)*(p[...,2]>.85)*(p[...,2]<.93);q=mixc(q,H('#f3a7a0'),.7*e);q=mixc(q,H('#e9cdb8'),.35*ss(.9,.5,p[...,1])*(1-s));return q*(1+.05*N(p*A(1,3,1),24))[...,None]
    c.add(f,coat,frel(.003));sm=smile(1.485,3.,.17,1.25,.011);mz=smin(.1,ell((0,1.58,1.2),(.255,.19,.2)),ell((0,1.52,1.24),(.22,.13,.16)));mz=sub(sub(mz,mir(ell((.105,1.65,1.375),(.036,.05,.05),rot(0,0,-.4))),.03),sm,.02)
    c.add(mz,lambda p:mixc(mixc(H('#f7b3aa')*one(p),H('#ffd0c4'),ss(1.5,1.72,p[...,1])),H('#8e4a48'),.85*np.maximum(ss(.022,.008,np.abs(sm(p))),np.exp(-(((np.abs(p[...,0])-.105)/.035)**2+((p[...,1]-1.65)/.045)**2)*1.2)*(p[...,2]>1.3))))
    if not calf:c.add(mir(chain([(.15,1.98,.83),(.245,2.1,.83),(.27,2.24,.86)],[.065,.05,.016],.04)),lambda p:mixc(H('#e8d3a2')*one(p),H('#7a5a3a'),ss(2.12,2.25,p[...,1])))
    c.add(smin(.03,*[chain([(x*.5,2.0,.86),(x,2.02,1.02),(x*1.35+.01,1.93-.02*(i%2),1.16)],[.075,.06,.012]) for i,x in enumerate((-.12,-.06,0,.06,.12))]),b2);hoof(c,.275,(.47,-.62),.105)
    if not calf:c.add(smin(.04,ell((0,.66,-.42),(.21,.15,.2)),*[cone((x,.6,z),(x,.49,z),.036,.026) for x in(-.09,.09) for z in(-.5,-.33)]),'#f9b9b4')
    c.bone('tail',0,(0,1.4,-.9),((0,1.25,-1.03),(.05,.6,-1.07),.05));c.add(chain([(0,1.38,-.9),(.03,1.2,-1.04),(.05,.85,-1.07)],[.055,.036,.03]),w1);c.add(smin(.05,ell((.05,.7,-1.07),(.075,.14,.075)),cone((.05,.66,-1.07),(.06,.5,-1.06),.055,.008)),tone(b1,b2,10))
    c.add(tor((0,1.42,.72),.3,.035,rot(.72,0,0),(1,1.6,1)),tone('#c8202c' if not calf else '#2f7fe0','#f04a48' if not calf else '#62a8f4',16));bell=smin(.02,inter(cone((0,1.23,.98),(0,1.06,1.03),.07,.11),lambda p:np.abs(p[...,1]-1.13)-.09,.02),tor((0,1.045,1.03),.105,.018));c.add(bell,tone('#d9971c','#ffdf6e',8));return c.done()
def sheep():
    c=C((-.66,-.02,-.98),(.66,1.98,1.2),.0105,3600);c.spine(((0,1,-.4),(0,1,.3),.4)).bone('head',0,(0,1.2,.6),((0,1.35,.8),(0,1.25,1.05),.2));lf,lb=legs4(c,.25,.34,-.36,.68,.11,.075);sk=smin(.08,ell((0,1.36,.84),(.23,.27,.24)),ell((0,1.24,1.0),(.17,.15,.17)));sk=smin(.04,sk,mir(ell((.31,1.38,.72),(.17,.075,.06),rot(0,.2,-.3))));sm=smile(1.185,3.2,.1,1.05,.007);sk=sub(sk,sm,.015);c.eyes(.115,1.42,1.01,.072,white=.1);sk=c.sock(sk)
    c.add(smin(.05,lf,lb,cone((0,1.05,.4),(0,1.3,.72),.2,.18),sk),lambda p:mixc(tone('#4a3f46','#6d5f68',8)(p),H('#f29aa2'),np.maximum(.75*np.exp(-((p[...,0]/.05)**2+((p[...,1]-1.27)/.035)**2))*(p[...,2]>1.1),.55*np.exp(-(((np.abs(p[...,0])-.17)/.05)**2+((p[...,1]-1.27)/.04)**2))*(p[...,2]>.8))))
    c.add(smin(.06,*[ell((np.sin(i*2.4)*.16*(i>0),1.62-.03*(i%2),.74+np.cos(i*2.4)*.12*(i>0)),(.13,.11,.13)) for i in range(8)]),tone('#efe6da','#ffffff',7),lambda p:.02*np.sin(p[...,0]*32)*np.sin(p[...,1]*32)*np.sin(p[...,2]*32));hoof(c,.25,(.34,-.36),.075,('#2d2529','#51464c'));return c.done()
def wool():
    W=[ell((0,1.02,-.03),(.5,.45,.62))]
    for i in range(46):y=1-2*(i+.5)/46;t=i*2.4;q=np.sqrt(1-y*y);W.append(ell((np.cos(t)*q*.47,1.02+y*.42,-.03+np.sin(t)*q*.6),(.15,.14,.15)))
    W.append(ell((0,1.08,-.72),(.12,.11,.12)));return dict(g=[(smin(.045,*W),lambda p:mixc(H('#e6d9c8')*one(p),H('#ffffff'),ss(.55,1.2,p[...,1])+.4*N(p,8)),lambda p:.014*np.sin(p[...,0]*38+N(p,5)*5)*np.sin(p[...,1]*38)*np.sin(p[...,2]*38+N(p,6)*4))],lo=(-.72,.42,-.94),hi=(.72,1.68,.8),res=.011,bones=None,pivot=(0,0,0),tri=3000,tex=512)
def equine(kind='horse'):
    D=dict(horse=dict(s=1,a='#b5662f',b='#dc9150',m=('#3a2116','#6b3f28'),mz='#e8b98c',ear=1,leg=1.0,h=1.45),donkey=dict(s=.86,a='#85828f',b='#b4b1bd',m=('#3f3c46','#625e6b'),mz='#efece8',ear=2,leg=.92,h=1.45))[kind]
    c=C((-.62,-.02,-1.42),(.62,3.0,1.85),.0135,5600);L=D['leg'];Y=1.45;c.spine(((0,Y,-.55),(0,Y,.5),.42)).bone('head',0,(0,2.2,1.02),((0,2.42,1.16),(0,2.15,1.5),.22));lf,lb=legs4(c,.27,.6,-.62,1.12,.2,.088)
    b=smin(.2,ell((0,Y,0),(.46,.45,.74)),ell((0,Y+.03,.5),(.38,.44,.38)),ell((0,Y+.06,-.58),(.42,.43,.38)),chain([(0,1.62,.55),(0,2.02,.9),(0,2.36,1.12)],[.34,.23,.2],.08));hd=smin(.12,ell((0,2.42,1.18),(.215,.235,.24)),ell((0,2.24,1.45),(.16,.165,.23),rot(.35,0,0)),ell((0,2.14,1.6),(.155,.14,.13)));eh=.22 if D['ear']==1 else .36
    er=mir(sub(ell((.13+.03*D['ear'],2.62+eh*.62,1.08),(.065*D['ear']**.4,eh*.72,.05),rot(0,0,-.16*D['ear'])),ell((.135+.03*D['ear'],2.63+eh*.62,1.12),(.038*D['ear']**.4,eh*.55,.03),rot(0,0,-.16*D['ear'])),.015));sm=smile(2.06,2.6,.12,1.6,.008);hd=sub(hd,sm,.018);hd=sub(hd,mir(ell((.07,2.2,1.735),(.026,.036,.03),rot(0,0,-.4))),.02);f=smin(.08,b,lf,lb,hd);f=smin(.03,f,er);c.eyes(.165,2.45,1.325,.083,lash=kind=='horse',white=.1,yaw=.45);f=c.sock(f)
    def coat(p):
        q=tone(D['a'],D['b'],3)(p);q=mixc(q,H(D['b']),.4*ss(1.2,1.0,p[...,1])*0);z=p[...,2];y=p[...,1]
        q=mixc(q,H(D['mz']),ss(1.42,1.56,z-.25*(y-2.2)));
        if kind=='horse':q=mixc(q,H('#fff6ea'),ss(.055,.035,np.abs(p[...,0])+.02*N(p,9))*(z>1.2)*(y>2.18));q=mixc(q,H('#fff6ea'),ss(.42,.38,y+.02*N(p,8)))
        else:q=mixc(q,H('#e9e6ee'),ss(1.25,1.05,y)*(np.abs(p[...,0])<.3));q=mixc(q,H('#4a4751'),.7*ss(.45,.4,y))
        q=mixc(q,H('#f0a9a0'),.7*(p[...,1]>2.62)*(z>1.1)*(np.abs(p[...,0])>.08));q=mixc(q,H('#7a4a3a'),.8*np.maximum(ss(.016,.004,np.abs(sm(p)))*(z>1.55),np.exp(-(((np.abs(p[...,0])-.07)/.026)**2+((y-2.2)/.034)**2)*1.2)*(z>1.68)));return q*(1+.06*N(p*A(1,3,1),22))[...,None]
    c.add(f,coat,frel(.003));mt=D['m'];M=[]
    for i in range(12):t=i/11;y=2.62-t*.98;z=1.02-t*.5;sd=(1 if i%2 else .4);M.append(chain([(0,y+.03,z-.03),(.1*sd,y-.02,z-.12),(.2*sd,y-.2,z-.1),(.23*sd,y-.36,z-.04)],[.075,.075,.05,.012]))
    for i,x in enumerate((-.07,0,.07)):M.append(chain([(x*.4,2.68,1.08),(x,2.67,1.26),(x*1.5+.02,2.5,1.38)],[.07,.055,.012]))
    c.add(smin(.035,*M),tone(*mt,10),lambda p:.008*np.sin(p[...,0]*55+p[...,1]*20));c.bone('tail',0,(0,1.75,-.92),((0,1.6,-1.1),(0,.75,-1.2),.1));tl=[chain([(0,1.76,-.92),(.03*(i-2),1.72,-1.1),(.055*(i-2),1.2,-1.24+.03*(i%2)),(.045*(i-2),.72-.05*(i%2),-1.16)],[.06,.085,.075,.012]) for i in range(5)];c.add(smin(.04,*tl),tone(*mt,10),lambda p:.009*np.sin(p[...,0]*70))
    hoof(c,.27,(.6,-.62),.088,('#2f241f','#5c4a40'))
    sd=off(smin(.2,ell((0,Y,0),(.46,.45,.74)),ell((0,Y+.03,.5),(.38,.44,.38)),ell((0,Y+.06,-.58),(.42,.43,.38))),.022);bl=('#2456b8','#3f7fe4') if kind=='horse' else ('#c8492e','#ea7a4c');c.add(inter(sd,lambda p:np.maximum(np.abs(p[...,2]+.03)-.38,1.42-p[...,1]),.02),lambda p:mixc(tone(*bl,8)(p),H('#ffcf4a'),np.maximum(ss(.03,.022,np.abs(np.abs(p[...,2]+.03)-.335)),ss(.03,.022,np.abs(p[...,1]-1.465)))))
    if kind=='horse':
        st=smin(.07,inter(off(sd,.035),lambda p:np.maximum(np.abs(p[...,2]+.03)-.26,1.62-p[...,1]),.03),ell((0,2.0,-.29),(.23,.1,.07)),ell((0,2.02,.2),(.1,.1,.06)));c.add(st,tone('#7a4424','#a8673a',9));c.add(smin(.02,tor((0,2.27,1.4),.19,.018,rot(-.95,0,0),(1,1,1.0)),tor((0,2.42,1.16),.243,.018,rot(.2,0,0))),'#5a2f1a')
    return c.done()
def goat():
    c=C((-.62,-.02,-1.0),(.62,2.3,1.35),.0115,4400);c.spine(((0,1.02,-.4),(0,1.04,.3),.34)).bone('head',0,(0,1.35,.62),((0,1.55,.78),(0,1.4,1.05),.2));lf,lb=legs4(c,.21,.38,-.42,.78,.13,.066);b=smin(.15,ell((0,1.02,-.02),(.36,.35,.56)),ell((0,1.06,.32),(.29,.33,.28)),cone((0,1.15,.42),(0,1.5,.72),.23,.17));hd=smin(.1,ell((0,1.58,.82),(.21,.22,.23)),ell((0,1.44,1.03),(.145,.135,.19),rot(.25,0,0)));sm=smile(1.36,3,.11,1.08,.007);hd=sub(hd,sm,.016);f=smin(.07,b,lf,lb,hd);f=smin(.03,f,mir(ell((.3,1.58,.72),(.18,.07,.05),rot(0,.25,-.42))));c.eyes(.135,1.63,.965,.073,ir=('#5a3a0c','#d9a02a'),white=.14,yaw=.2);f=c.sock(f)
    def coat(p):n=N.fbm(p+A(.7,.1,.4),2.2,2);s=np.maximum(ss(.05,.1,n)*(p[...,1]>.6)*(p[...,2]<.55),ss(.05,.09,np.abs(p[...,0])-.01)*(p[...,2]>.7)*(p[...,1]>1.5));q=mixc(tone('#efe4d3','#fffaf0',6)(p),tone('#8f6440','#ba8a5c',9)(p),s);q=mixc(q,H('#e8a094'),.8*np.exp(-((p[...,0]/.05)**2+((p[...,1]-1.49)/.03)**2))*(p[...,2]>1.15));return mixc(q,H('#7a4a3a'),.8*ss(.014,.003,np.abs(sm(p)))*(p[...,2]>1.05))*(1+.08*N(p*A(1,3,1),20))[...,None]
    c.add(f,coat,frel(.006,18));c.add(mir(chain([(.085,1.76,.74),(.13,1.98,.66),(.17,2.12,.5),(.19,2.14,.36)],[.055,.05,.036,.014],.03)),tone('#8a7660','#c4b092',12),lambda p:.006*np.sin(p[...,1]*60+p[...,2]*60));c.add(smin(.03,*[cone((x,1.32,1.04),(x*1.4,1.1-.03*(i%2),1.02),.05,.008) for i,x in enumerate((-.04,0,.04))]),'#fffaf0');hoof(c,.21,(.38,-.42),.066);c.bone('tail',0,(0,1.22,-.58),((0,1.3,-.66),(0,1.4,-.74),.05));c.add(smin(.04,cone((0,1.22,-.56),(0,1.38,-.7),.075,.05),cone((0,1.36,-.69),(0,1.46,-.72),.05,.01)),'#fffaf0');return c.done()
def camel():
    c=C((-.72,-.02,-1.45),(.72,3.36,2.15),.0155,5600);Y=1.75;c.spine(((0,Y,-.6),(0,Y,.55),.45)).bone('head',0,(0,2.65,1.4),((0,2.9,1.52),(0,2.75,1.88),.22));lf,lb=legs4(c,.3,.62,-.62,1.4,.2,.095);b=smin(.2,ell((0,Y,0),(.5,.48,.88)),ell((0,2.2,.4),(.3,.36,.33)),ell((0,2.2,-.42),(.3,.36,.33)),chain([(0,1.75,.8),(0,1.85,1.15),(0,2.35,1.35),(0,2.8,1.45)],[.33,.24,.2,.17],.1));hd=smin(.1,ell((0,2.93,1.55),(.21,.215,.23)),ell((0,2.8,1.83),(.17,.145,.22),rot(.12,0,0)));sm=smile(2.72,2.4,.13,1.85,.008);hd=sub(hd,sm,.018);hd=sub(hd,mir(ell((.06,2.85,2.035),(.02,.03,.03),rot(0,0,.6))),.02);f=smin(.08,b,lf,lb,hd);f=smin(.03,f,mir(ell((.235,3.08,1.42),(.09,.1,.045),rot(0,.3,-.5))));c.eyes(.155,2.98,1.7,.08,lash=1,white=.1,yaw=.4);f=c.sock(f)
    c.add(f,lambda p:mixc(fur('#c58d4a','#ecbf7e',3,'#f3d3a0',1.35,.2)(p),H('#8a5a34'),.8*ss(.014,.003,np.abs(sm(p)))*(p[...,2]>1.8)),frel(.005,16));wl=tone('#8f5c2c','#b98246',9);c.add(smin(.05,*[ell((np.sin(i*2.4)*.1,3.13+.02*(i%2),1.5+np.cos(i*2.4)*.09),(.09,.07,.09)) for i in range(7)]),wl,lambda p:.01*N(p,18));c.add(smin(.05,ell((0,2.52,.4),(.17,.1,.18)),ell((0,2.52,-.42),(.17,.1,.18))),wl,lambda p:.012*N(p,16))
    sd=off(smin(.2,ell((0,Y,0),(.5,.48,.88)),ell((0,2.2,.4),(.3,.36,.33)),ell((0,2.2,-.42),(.3,.36,.33))),.025);c.add(inter(sd,lambda p:np.maximum(np.abs(p[...,2])-.3,1.62-p[...,1]),.02),lambda p:mixc(mixc(tone('#b81f2c','#e0474a',8)(p),H('#ffcf4a'),np.maximum(ss(.03,.022,np.abs(np.abs(p[...,2])-.25)),ss(.03,.022,np.abs(p[...,1]-1.68)))),H('#2f8a8a'),ss(.05,.035,np.abs(np.abs(p[...,2])-.0)+.6*np.abs((p[...,1]*4)%1-.5)*.25)*.0+0));hoof(c,.3,(.62,-.62),.1,('#7a4f28','#a87a45'));c.bone('tail',0,(0,1.95,-.95),((0,1.75,-1.1),(0,1.2,-1.14),.05));c.add(chain([(0,1.96,-.9),(0,1.75,-1.1),(0,1.4,-1.14)],[.055,.04,.034]),'#c58d4a');c.add(smin(.04,ell((0,1.26,-1.14),(.075,.15,.075))),wl);return c.done()
def buffalo():
    c=C((-1.12,-.02,-1.3),(1.12,2.4,1.72),.0145,5400);c.spine(((0,1.2,-.6),(0,1.3,.5),.5)).bone('head',0,(0,1.45,.92),((0,1.62,1.15),(0,1.4,1.4),.26));lf,lb=legs4(c,.35,.6,-.62,.85,.24,.13);b=smin(.22,ell((0,1.18,-.12),(.62,.55,.86)),ell((0,1.42,.42),(.52,.5,.45)));hd=smin(.14,ell((0,1.62,1.1),(.34,.33,.31)),ell((0,1.4,1.33),(.27,.2,.22)));sm=smile(1.31,2.6,.17,1.38,.011);hd=sub(hd,sm,.02);hd=sub(hd,mir(ell((.11,1.46,1.535),(.04,.045,.04),rot(0,0,-.4))),.03);f=smin(.1,b,lf,lb,hd,cone((0,1.45,.6),(0,1.6,1.),.36,.3));f=smin(.04,f,mir(ell((.47,1.6,.98),(.2,.085,.055),rot(0,.2,-.25))));c.eyes(.19,1.7,1.31,.088,white=.13,yaw=.2);f=c.sock(f)
    c.add(f,lambda p:mixc(mixc(fur('#4a424e','#6e6573',3)(p),H('#a3979f'),.8*ss(1.36,1.46,p[...,2]-.3*(p[...,1]-1.4))),H('#33292f'),.85*np.maximum(ss(.016,.004,np.abs(sm(p)))*(p[...,2]>1.3),np.exp(-(((np.abs(p[...,0])-.11)/.04)**2+((p[...,1]-1.46)/.04)**2)*1.2)*(p[...,2]>1.46))),frel(.006,16));c.add(mir(chain([(.2,1.9,1.0),(.55,1.92,.94),(.86,2.05,.9),(.95,2.26,.92),(.84,2.32,.96)],[.13,.115,.085,.05,.016],.05)),lambda p:mixc(tone('#cdbfa6','#f1e6d0',10)(p),H('#6a5a4a'),ss(.8,1.0,np.abs(p[...,0]))),lambda p:.007*np.sin(np.abs(p[...,0])*50));c.add(smin(.05,*[chain([(x*.5,1.92,1.),(x,1.95,1.18),(x*1.3,1.82,1.36)],[.1,.075,.015]) for x in(-.14,-.05,.05,.14)]),tone('#2e272f','#4e4450',9),lambda p:.01*N(p,18));hoof(c,.35,(.6,-.62),.13,('#221d24','#453c48'));c.bone('tail',0,(0,1.5,-.92),((0,1.3,-1.08),(0,.7,-1.12),.05));c.add(chain([(0,1.52,-.88),(0,1.3,-1.08),(0,.9,-1.12)],[.06,.045,.036]),'#5a5160');c.add(ell((0,.75,-1.12),(.085,.17,.085)),'#2e272f');return c.done()
def paw(c,x,zs,r,col):c.add(smin(.01,*[mir(sub(ell((x*1.03,r*.72,z+r*.45),(r*1.15,r*.78,r*1.5)),lambda p,z=z:np.maximum(np.minimum(np.abs(np.abs(p[...,0])-x*1.03-r*.36),np.abs(np.abs(p[...,0])-x*1.03+r*.36))-r*.05,(z+r*1.3)-p[...,2]),r*.12)) for z in zs]),col)
def dog():
    c=C((-.62,-.02,-.98),(.62,1.92,1.22),.0102,4600);c.spine(((0,.8,-.3),(0,.84,.25),.27)).bone('head',0,(0,1.08,.42),((0,1.32,.6),(0,1.22,.85),.26));lf,lb=legs4(c,.185,.33,-.36,.6,.13,.08);b=smin(.13,ell((0,.78,-.04),(.3,.29,.46)),ell((0,.84,.25),(.27,.31,.25)),cone((0,.95,.32),(0,1.2,.5),.2,.2));hd=smin(.1,ell((0,1.34,.58),(.33,.31,.3)),ell((0,1.2,.84),(.18,.14,.17)));mo=inter(ell((0,1.12,.88),(.12,.1,.14)),lambda p:p[...,1]-(1.125+1.6*p[...,0]**2),.01);hd=sub(hd,mo,.015);f=smin(.07,b,lf,lb,hd);c.eyes(.145,1.41,.81,.085,ir=('#3a1c0c','#8a4b1e'),white=.13,yaw=.15);f=c.sock(f)
    def coat(p):
        y=p[...,1];z=p[...,2];q=tone('#cf8438','#efb268',4)(p);w=np.maximum(ss(.12,.04,np.abs(p[...,0])+.05*N(p,7))*(z>.5)*(y>1.2),ss(.0,.05,z-.68-.35*np.maximum(y-1.25,0)*3)*(y<1.36));w=np.maximum(w,ss(.0,.06,.2-np.hypot(p[...,0],(y-.76)*.8)+.04*N(p,7))*(z>.25));w=np.maximum(w,ss(.24,.19,y));return mixc(q,H('#fff8ec'),w)*(1+.07*N(p*A(1,3,1),20))[...,None]
    c.add(f,coat,frel(.005,18));c.add(inter(ell((0,1.12,.84),(.12,.1,.14)),lambda p:p[...,1]-1.14),'#7a2a2c');c.add(chain([(0,1.09,.87),(0,1.05,.99),(0,.97,1.03)],[.06,.055,.045],.02),'#ff7f8d');c.add(ell((0,1.275,1.0),(.066,.05,.045)),lambda p:mixc(H('#2a1d20')*one(p),H('#8a7a80'),.7*np.exp(-(((p[...,0]+.02)/.02)**2+((p[...,1]-1.3)/.012)**2))));c.add(mir(chain([(.25,1.56,.55),(.39,1.5,.55),(.44,1.3,.6),(.42,1.14,.65)],[.07,.095,.11,.075],.04)),tone('#8a4e22','#b06c34',7),frel(.005,18));paw(c,.185,(.33,-.36),.085,'#fff8ec');c.add(tor((0,1.02,.4),.215,.034,rot(.75,0,0),(1,1.4,1)),tone('#1f5fc0','#4a94f0',10));c.add(ell((0,.86,.63),(.055,.06,.025)),'#ffcf3a');c.bone('tail',0,(0,.95,-.46),((0,1.1,-.6),(0,1.4,-.68),.07));c.add(chain([(0,.92,-.42),(0,1.08,-.62),(0,1.3,-.72),(0,1.46,-.66)],[.075,.078,.07,.02],.04),lambda p:mixc(tone('#cf8438','#efb268',4)(p),H('#fff8ec'),ss(1.32,1.38,p[...,1])));return c.done()
def feline(k='cat'):
    fx=k=='fox';c=C((-.58,-.02,-1.02 if fx else -.8),(.58,1.86,1.08),.0098,4600);Y=.7;c.spine(((0,Y,-.28),(0,Y+.02,.22),.22)).bone('head',0,(0,.98,.38),((0,1.18,.5),(0,1.12,.74),.24));lf,lb=legs4(c,.16,.3,-.33,.54,.105,.062);b=smin(.12,ell((0,Y,-.04),(.25,.25,.42)),ell((0,Y+.05,.22),(.23,.26,.22)),cone((0,.85,.3),(0,1.08,.44),.17,.17));hd=smin(.08,ell((0,1.2,.5),(.32,.27,.27)),mir(ell((.17,1.13,.55),(.15,.13,.16))),ell((0,1.1,.74),(.1,.085,.14 if fx else .06)),ell((0,1.09,.86),(.06,.055,.08)) if fx else ell((0,1.1,.75),(.11,.08,.06)));ea=mir(sub(cone((.19,1.36,.46),(.27,1.66 if fx else 1.6,.44),.13,.025),cone((.195,1.38,.55),(.265,1.6 if fx else 1.55,.5),.085,.012),.02));sm=smile(1.045,-3.0 if 0 else 3.4,.09,.66,.007);hd=sub(hd,sm,.014);f=smin(.06,b,lf,lb,hd);f=smin(.03,f,ea);c.eyes(.142,1.25,.715 if not fx else .7,.08,ir=('#1c4a2a','#62c46a') if not fx else ('#4a240c','#c9862a'),white=.1,yaw=.22);f=c.sock(f)
    def cc(p):
        y=p[...,1];z=p[...,2];x=np.abs(p[...,0])
        if fx:q=tone('#dd5f1c','#f98f42',4)(p);w=np.maximum(ss(.0,.05,z-.62+.9*(y-1.16)*(y<1.4)-.12*(x<.05))*(y<1.2),ss(0,.06,.17-np.hypot(x,(y-.76)*.7)+.03*N(p,7))*(z>.2));w=np.maximum(w,ss(.02,.06,x-.13)*ss(1.16,1.1,y)*(z>.45)*(y>.95));q=mixc(q,H('#fffaf0'),w);q=mixc(q,H('#3a231e'),ss(.36,.28,y));q=mixc(q,H('#3a231e'),ss(1.52,1.56,y));return mixc(q,H('#ffd9c4'),.8*(y>1.38)*(z>.47)*(y<1.55)*(x>.14))*(1+.07*N(p*A(1,3,1),20))[...,None]
        q=tone('#7f8ca4','#aab6ca',4)(p);s=ss(.35,.65,np.sin(z*26+x*6+2*N(p,4)))*(y>.55)*(z<.25);s=np.maximum(s,ss(.3,.6,np.cos(p[...,0]*52))*(y>1.36)*(z>.35)*(x<.16));s=np.maximum(s,ss(.4,.7,np.sin(y*60))*(x>.24)*(z>.4)*(y>1.02)*(y<1.26));q=mixc(q,H('#56627c'),.75*s);w=np.maximum(ss(.0,.04,.12-np.hypot(x,(y-1.09)*1.1))*(z>.6),ss(0,.06,.16-np.hypot(x,(y-.74)*.7)+.03*N(p,7))*(z>.2));w=np.maximum(w,ss(.17,.13,y));q=mixc(q,H('#fffdf8'),w);return mixc(q,H('#ffb9c4'),.85*(y>1.37)*(z>.48)*(y<1.55)*(x>.14))*(1+.06*N(p*A(1,3,1),20))[...,None]
    c.add(f,cc,frel(.004,20));c.add(ell((0,1.135,.935),(.042,.034,.03)) if fx else ell((0,1.15,.8),(.036,.025,.02)),'#2a1c1a' if fx else '#ff8fa3')
    if not fx:c.add(smin(.001,*[cone((s*.1,1.1+.015*q,.79),(s*.36,1.1+.075*q,.76),.0075,.003) for s in(1,-1) for q in(-1,0,1)]),'#ffffff');c.add(tor((0,.95,.36),.185,.026,rot(.7,0,0),(1,1.4,1)),'#ff5d8a');c.add(ell((0,.83,.54),(.045,.045,.03)),'#ffcf3a')
    paw(c,.16,(.3,-.33),.066,'#fffdf8' if not fx else '#33201b');c.bone('tail',0,(0,.8,-.4),((0,.95,-.58),(0,1.3,-.7),.09))
    if fx:c.add(chain([(0,.78,-.4),(0,.84,-.6),(0,1.0,-.76),(0,1.24,-.82)],[.06,.13,.155,.03],.06),lambda p:mixc(tone('#dd5f1c','#f98f42',4)(p),H('#fffaf0'),ss(1.06,1.12,p[...,1]+.03*N(p,8))),frel(.01,12))
    else:c.add(chain([(0,.8,-.38),(0,.92,-.56),(0,1.18,-.62),(0,1.42,-.56),(0,1.5,-.44)],[.058,.055,.052,.05,.03],.03),lambda p:mixc(tone('#7f8ca4','#aab6ca',4)(p),H('#56627c'),.8*ss(.2,.5,np.sin(p[...,1]*34))),frel(.004,20))
    return c.done()
def bear():
    c=C((-.8,-.02,-1.12),(.8,2.52,1.5),.0142,5000);c.spine(((0,1.05,-.4),(0,1.15,.35),.5)).bone('head',0,(0,1.5,.6),((0,1.78,.78),(0,1.68,1.1),.36));lf,lb=legs4(c,.33,.42,-.46,.78,.24,.165);b=smin(.2,ell((0,1.05,-.1),(.6,.58,.75)),ell((0,1.22,.35),(.5,.5,.42)));hd=smin(.12,ell((0,1.8,.78),(.45,.42,.4)),ell((0,1.65,1.12),(.21,.17,.19)));sm=smile(1.57,2.6,.13,1.15,.01);hd=sub(hd,sm,.02);f=smin(.1,b,lf,lb,hd,cone((0,1.3,.4),(0,1.65,.7),.4,.36));f=smin(.05,f,mir(sub(ell((.34,2.17,.72),(.155,.155,.09)),ell((.345,2.17,.8),(.1,.1,.06)),.03)));c.eyes(.185,1.87,1.1,.088,white=.1,yaw=.12);f=c.sock(f)
    def coat(p):y=p[...,1];z=p[...,2];q=tone('#7a4a28','#a56d40',3)(p);q=mixc(q,H('#e0bb8e'),np.maximum(ss(0,.05,.23-np.hypot(p[...,0]*.9,(y-1.62)*1.15))*(z>1.),ss(0,.09,.36-np.hypot(p[...,0],(y-1.05)*.75)+.05*N(p,6))*(z>.4)*(y<1.45)));q=mixc(q,H('#e8b48c'),.85*(z>.74)*(y>2.06)*(np.hypot(np.abs(p[...,0])-.345,y-2.17)<.105));q=mixc(q,H('#ea8a6c'),.45*np.exp(-(((np.abs(p[...,0])-.31)/.08)**2+((y-1.66)/.06)**2))*(z>.8));return mixc(q,H('#4a2a1a'),.85*ss(.016,.004,np.abs(sm(p)))*(z>1.1))*(1+.09*N(p*A(1,3,1),16))[...,None]
    c.add(f,coat,frel(.012,12));c.add(ell((0,1.74,1.3),(.085,.058,.05)),lambda p:mixc(H('#2a1a16')*one(p),H('#8a7a78'),.6*np.exp(-(((p[...,0]+.02)/.03)**2+((p[...,1]-1.765)/.014)**2))));paw(c,.33,(.42,-.46),.165,tone('#6a3f22','#8f5c36',7));c.bone('tail',0,(0,1.2,-.82),((0,1.2,-.88),(0,1.2,-.92),.1));c.add(ell((0,1.22,-.86),(.13,.13,.12)),tone('#7a4a28','#a56d40',5),frel(.012,12));return c.done()
def rabbit():
    c=C((-.5,-.02,-.72),(.5,1.86,.72),.0095,4200);c.spine(((0,.45,-.15),(0,.5,.12),.24)).bone('head',0,(0,.72,.14),((0,.95,.2),(0,.92,.4),.24));f1=mir(chain([(.15,.32,.2),(.16,.1,.25)],[.085,.062]));f2=mir(smin(.05,ell((.21,.26,-.14),(.13,.2,.22)),ell((.23,.07,.0),(.085,.07,.2))));
    for sg in(-1,1):c.bone(f'leg{len(c.legs)}',None,(sg*.15,.3,.2),((sg*.16,.18,.23),(sg*.16,.05,.26),.07));c.legs.append(1)
    for sg in(-1,1):c.bone(f'leg{len(c.legs)}',None,(sg*.22,.28,-.14),((sg*.23,.14,-.06),(sg*.23,.06,.08),.1));c.legs.append(1)
    b=smin(.1,ell((0,.45,-.1),(.31,.33,.36)),ell((0,.52,.1),(.24,.27,.22)));hd=smin(.07,ell((0,.96,.2),(.29,.27,.26)),mir(ell((.12,.88,.32),(.13,.11,.12))),ell((0,.85,.36),(.1,.07,.08)));er=mir(sub(chain([(.13,1.18,.14),(.18,1.42,.1),(.21,1.68,.1)],[.07,.095,.04],.04),chain([(.135,1.24,.24),(.183,1.42,.2),(.21,1.6,.17)],[.035,.065,.02],.03),.02));f=smin(.05,b,f1,f2,hd);f=smin(.03,f,er);c.eyes(.135,1.01,.375,.082,ir=('#3a1c30','#a0527a'),white=.08,yaw=.2);f=c.sock(f)
    c.add(f,lambda p:mixc(mixc(fur('#b9aebf','#ddd4e2',5)(p),H('#ffffff'),np.maximum(np.maximum(ss(0,.05,.16-np.hypot(p[...,0],(p[...,1]-.88)))*(p[...,2]>.3),ss(0,.08,.2-np.hypot(p[...,0],(p[...,1]-.45)*.8)+.03*N(p,7))*(p[...,2]>.08)),ss(.15,.1,p[...,1]))),H('#ffb0c2'),np.maximum(.85*(p[...,1]>1.22)*(p[...,2]>.13)*(np.abs(p[...,0])>.09),.5*np.exp(-(((np.abs(p[...,0])-.2)/.05)**2+((p[...,1]-.88)/.04)**2))*(p[...,2]>.25))),frel(.006,18));c.add(ell((0,.945,.46),(.036,.026,.02)),'#ff7f96');c.add(box((0,.8,.415),(.036,.04,.015),.01),'#ffffff');c.add(smin(.001,*[cone((s*.1,.9+.012*q,.43),(s*.34,.9+.065*q,.4),.0065,.003) for s in(1,-1) for q in(-1,0,1)]),'#ffffff');c.bone('tail',0,(0,.45,-.44),((0,.45,-.48),(0,.45,-.52),.1));c.add(ell((0,.46,-.48),(.13,.13,.12)),'#ffffff',lambda p:.02*N(p,14));return c.done()
def fowl(k):
    P=dict(chicken=dict(w='#f3ead8',w2='#ffffff',bk='#f29a1f',lg='#f2a22a',n=0,s=1,comb=1,wt=1),rooster=dict(w='#b8431c',w2='#ee8a34',bk='#f2b030',lg='#f2b030',n=.1,s=1.08,comb=1.6,wt=1.4,tail=1,dark='#5a2414'),duck=dict(w='#eaf0f4',w2='#ffffff',bk='#ff9322',lg='#ff8a1e',n=.06,s=1,flat=1,water=1),chick=dict(w='#ffc928',w2='#ffe873',bk='#ff9322',lg='#ff9a2e',n=-.12,s=1,baby=1),goose=dict(w='#e6ebef',w2='#ffffff',bk='#ff8a1e',lg='#ff8a1e',n=.48,s=1.1,flat=1),turkey=dict(w='#5a3322',w2='#8f5a3a',bk='#ffc04a',lg='#e58a45',n=.16,s=1.2,fan=('#7a4a2e','#c98548','#f6e6c8'),hc=('#7fb0d8','#b4d6ee'),wt=2),peacock=dict(w='#1546b0',w2='#3f8df0',bk='#d8d2c0',lg='#8a8272',n=.4,s=1.05,fan=('#1f8f5a','#4ad089','#2a62d8'),big=1,crest=1))[k]
    n=P['n'];big=P.get('big');fw=1.55 if big else .95 if P.get('fan') else .5;c=C((-fw,-.02,-.98 if P.get('tail') else -.8),(fw,(2.45 if big else 1.62 if P.get('fan') else 1.55+max(n,0)),.72),.0105 if not big else .013,4600 if P.get('fan') else 3400);hy=1.03+n;hz=.24
    c.spine(((0,.62,-.2),(0,.66,.15),.3)).bone('head',0,(0,.92+n*.8,.2),((0,hy,hz),(0,hy,hz+.15),.18));b=smin(.13,ell((0,.62,-.04),(.32,.3,.4)),ell((0,.7,.14),(.26,.28,.24)),chain([(0,.75,.14),(0,.9+n*.5,.22),(0,hy-.06,hz-.02)],[.24,.15 if n>.05 else .2,.14],.08))
    if not P.get('tail') and not P.get('fan'):b=smin(.1,b,chain([(0,.7,-.3),(0,.86,-.5)],[.18,.05]))
    hd=ell((0,hy,hz),(.205,.2,.2)) if not P.get('baby') else ell((0,hy,hz-.04),(.27,.25,.25));f=smin(.06,b,hd);er=.062 if not P.get('baby') else .075;c.eyes(.105 if not P.get('baby') else .13,hy+.045,hz+.125,er,white=.1,yaw=.45,lids=1,ir=('#1c1410','#5a3a1c'));f=c.sock(f);dk=P.get('dark');hc=P.get('hc')
    def cc(p):
        q=mixc(H(P['w'])*one(p),H(P['w2']),ss(.35,.95,p[...,1])*.8+.5*N(p,6));fe=ss(-.2,.7,np.sin(p[...,1]*30+3*np.abs(np.sin(p[...,0]*16+p[...,2]*16))));q=q*(1-.09*fe*(p[...,1]<.95))[...,None]
        if dk:q=mixc(q,H(dk),ss(.72,.5,p[...,1])*.9);q=mixc(q,H('#ffb53a'),ss(.8,.98,p[...,1])*.7)
        if hc:q=mixc(q,tone(*hc,9)(p),ss(.92+n*.6,1.0+n*.6,p[...,1]))
        return mixc(q,H('#ff9d8a'),.5*np.exp(-(((np.abs(p[...,0])-.15)/.035)**2+((p[...,1]-hy+.055)/.03)**2))*(p[...,2]>hz)) if k in('chicken','duck','chick','goose') else q
    c.add(f,cc,lambda p:.005*np.sin(p[...,1]*30+3*np.abs(np.sin(p[...,0]*16+p[...,2]*16)))*(p[...,1]<.95));Z=hz+.16 if not P.get('baby') else hz+.17
    if P.get('flat'):c.add(smin(.02,ell((0,hy-.035,Z+.09),(.095,.035,.13)),ell((0,hy-.0,Z+.02),(.075,.05,.07)),ell((0,hy-.07,Z+.06),(.07,.025,.1))),tone(P['bk'],'#ffc05a',9))
    else:c.add(smin(.012,cone((0,hy-.01,Z),(0,hy-.035,Z+.14),.06,.012),cone((0,hy-.045,Z),(0,hy-.06,Z+.09),.04,.01)),tone(P['bk'],'#ffd36a',9))
    if P.get('comb'):q=P['comb'];c.add(smin(.03,*[ell((0,hy+.19+.035*q*(1-abs(i-1.2)*.45),hz+.09-i*.085),(.03,.065*q**.7,.055)) for i in range(4)]),tone('#d01f2c','#f5505a',12))
    if P.get('wt'):q=P['wt'];c.add(mir(ell((.032,hy-.13-.02*q,Z+.01),(.032,.05*q**.6,.03))),tone('#d01f2c','#f5505a',12))
    if P.get('crest'):c.add(smin(.004,*[cone((0,hy+.17,hz-.03),(i*.07,hy+.42-.015*i*i,hz-.05),.012,.008) for i in range(-2,3)]),'#1546b0');c.add(smin(.001,*[ell((i*.073,hy+.44-.015*i*i,hz-.05),(.032,.04,.025)) for i in range(-2,3)]),'#4ad089')
    for sg in(-1,1):c.bone(f'leg{len(c.legs)}',None,(sg*.13,.36,0),((sg*.13,.22,0),(sg*.13,.03,.05),.05));c.legs.append(1)
    lg=mir(smin(.02,cone((.13,.4,0),(.13,.06,0),.034,.026),*[cone((.13,.045,0),(.13+dx,.028,dz),.028,.02) for dx,dz in((0,.17),(.085,.13),(-.085,.13),(0,-.09))]));
    if P.get('flat'):lg=smin(.02,lg,mir(lambda p:np.maximum(np.abs(p[...,1]-.028)-.014,np.maximum(np.abs(p[...,2]-.06)-.1,np.abs(p[...,0]-.13)-(.02+.5*np.maximum(p[...,2],0)))*.8)))
    c.add(lg,tone(P['lg'],'#ffc45a',10));c.add(mir(ell((.14,.4,-.01),(.095,.1,.12))),lambda p:cc(p))
    wx=.3;
    for sg in(-1,1):c.bone('wing0' if sg<0 else 'wing1',0,(sg*wx,.78,.05),((sg*(wx+.03),.66,-.05),(sg*(wx+.03),.6,-.22),.1))
    wg=mir(smin(.03,ell((wx,.68,-.04),(.075,.17,.25),rot(.25,0,.12)),*[cone((wx+.02,.66-.05*i,-.12),(wx+.01,.6-.055*i,-.36+.04*i),.055,.03) for i in range(3)]));wc=(P['w'],P['w2'])
    if k=='rooster':wc=('#7a2c14','#c2561f')
    if k=='peacock':wc=('#8a6a3a','#d9b878')
    c.add(wg,lambda p:tone(*wc,8)(p)*(1-.13*ss(0,.8,np.sin(p[...,1]*46-p[...,2]*20)))[...,None],lambda p:.006*np.sin(p[...,1]*46-p[...,2]*20))
    if P.get('tail'):
        for i,(cl,c2) in enumerate((('#17505a','#2f8f98'),('#1f7a6a','#46c0a4'),('#1f3550','#3f6a94'),('#d9862a','#ffc05a'),('#17505a','#2f8f98'))):x=(i-2)*.075;r=.52+.05*(i%2);c.add(chain([(x*.4,.74,-.3),(x,1.0+.04*i%3*.03,-.5),(x*1.5,1.18+.05*(2-abs(i-2)),-.7),(x*1.9,1.02+.06*(2-abs(i-2)),-.9),(x*2.1,.78+.05*(2-abs(i-2)),-.95)],[.07,.07,.062,.05,.012],.05),tone(cl,c2,9))
        c.bone('tail',0,(0,.74,-.34),((0,1.0,-.55),(0,1.1,-.8),.2))
    if P.get('fan'):
        F=P['fan'];M=13 if big else 11;LL=1.5 if big else .72;c.bone('tail',0,(0,.68,-.36),((0,1.0,-.5),(0,1.5,-.55),.5))
        def fan(p):
            x=p[...,0];y=p[...,1]-.66;a=np.arctan2(x,y);r=np.hypot(x,y);w=2.7/M;i=np.clip(np.round(a/w),-(M//2),M//2);q=a-i*w;ed=LL*(1-.02*np.abs(i))-1.6*(q*r)**2/LL**.5*(2.2 if big else 3);z=p[...,2]+.42+.10*r*r+.012*np.cos(q/w*6.28);return np.maximum(np.maximum(np.abs(z)-.022,r-ed),np.abs(a)-1.42)*.6
        def fcol(p):
            x=p[...,0];y=p[...,1]-.66;a=np.arctan2(x,y);r=np.hypot(x,y);w=2.7/M;i=np.clip(np.round(a/w),-(M//2),M//2);q=(a-i*w)*r;q0=mixc(H(F[0])*one(p),H(F[1]),.5+.5*np.sin(r*50+np.abs(q)*30));q0=q0*(1-.3*ss(.4,.5,np.abs((a-i*w)/w)))[...,None]
            if big:
                e=np.hypot(q/.8,r-LL*.83);q0=mixc(q0,H('#e8b83a'),ss(.15,.135,e));q0=mixc(q0,H('#2fb5a0'),ss(.115,.1,e));q0=mixc(q0,H('#1a3fc0'),ss(.075,.06,e));e=np.hypot(q/.8,r-LL*.5);q0=mixc(q0,H('#e8b83a'),ss(.075,.065,e));return mixc(q0,H('#1a3fc0'),ss(.045,.035,e))
            q0=mixc(q0,H('#3a2016'),ss(.035,.025,np.abs(r-LL*.78)));return mixc(q0,H(F[2]),ss(LL*.84,LL*.87,r))
        c.add(fan,fcol)
    d=c.done();d['scale']=P['s'];return d
def hedgehog():
    c=C((-.52,-.02,-.62),(.52,1.02,.74),.0085,5200);c.spine(((0,.42,-.2),(0,.42,.1),.3)).bone('head',0,(0,.42,.24),((0,.42,.36),(0,.36,.55),.16));lg=[]
    for z in(.17,-.17):
        for sg in(-1,1):c.bone(f'leg{len(c.legs)}',None,(sg*.16,.18,z),((sg*.16,.1,z),(sg*.16,.03,z+.03),.06));c.legs.append(1)
        lg.append(mir(smin(.03,cone((.16,.2,z),(.16,.06,z),.07,.06),ell((.16,.045,z+.05),(.065,.045,.09)))))
    f=smin(.06,ell((0,.36,.02),(.33,.25,.38)),ell((0,.44,.3),(.24,.22,.2)),cone((0,.4,.4),(0,.36,.62),.13,.045),*lg);f=smin(.03,f,mir(ell((.17,.62,.26),(.065,.07,.035))));sm=smile(.32,3,.07,.44,.006);f=sub(f,sm,.012);c.eyes(.105,.49,.445,.05,white=.06,yaw=.35);f=c.sock(f)
    c.add(f,lambda p:mixc(fur('#e0b083','#f7d6b0',6)(p),H('#f0887a'),.5*np.exp(-(((np.abs(p[...,0])-.14)/.04)**2+((p[...,1]-.4)/.03)**2))*(p[...,2]>.35)));c.add(ell((0,.385,.665),(.042,.038,.036)),'#2a1c1a');S=[ell((0,.5,-.08),(.38,.36,.42))]
    for i in range(150):
        y=1-1.5*(i+.5)/150;t=i*2.4;q=np.sqrt(max(0,1-y*y));d=A(np.cos(t)*q,y,np.sin(t)*q)
        if d[2]>.62 and y<.55:continue
        o=A(0,.5,-.08)+d*A(.36,.34,.4);S.append(cone(tuple(o),tuple(o+(d+A(0,.18,-.32))*.13),.042,.006))
    c.add(inter(smin(.012,*S),lambda p:np.minimum(p[...,2]-.36+.8*np.maximum(.62-p[...,1],0),.0)*0+(p[...,2]-.40+.55*np.maximum(.66-p[...,1],0)),.03),lambda p:mixc(H('#5a3d2a')*one(p),H('#c9a27a'),ss(.0,.13,ell((0,.5,-.08),(.38,.36,.42))(p))));return c.done()
def squirrel():
    c=C((-.45,-.02,-.72),(.45,1.32,.56),.0085,4200);c.spine(((0,.4,-.05),(0,.5,.02),.2)).bone('head',0,(0,.7,.08),((0,.9,.12),(0,.86,.3),.2))
    for z in(.15,-.12):
        for sg in(-1,1):c.bone(f'leg{len(c.legs)}',None,(sg*.13,.28,z),((sg*.14,.15,z),(sg*.14,.04,z+.05),.07));c.legs.append(1)
    f=smin(.07,ell((0,.45,.0),(.23,.29,.22)),mir(smin(.04,ell((.15,.22,-.08),(.11,.15,.15)),ell((.15,.05,.02),(.065,.045,.14)))),mir(chain([(.13,.32,.14),(.14,.05,.18)],[.06,.042])),ell((0,.92,.12),(.235,.215,.21)),mir(ell((.1,.85,.2),(.1,.085,.09))),ell((0,.84,.29),(.07,.05,.05)));f=smin(.02,f,mir(cone((.14,1.08,.09),(.2,1.27,.07),.065,.012)));c.eyes(.115,.95,.265,.066,white=.07,yaw=.3);f=c.sock(f)
    c.add(f,lambda p:mixc(fur('#c4581e','#e88a48',6)(p),H('#fff4e2'),np.maximum(ss(0,.05,.1-np.hypot(p[...,0]*.8,p[...,1]-.83))*(p[...,2]>.2),ss(0,.07,.17-np.hypot(p[...,0],(p[...,1]-.45)*.75)+.02*N(p,8))*(p[...,2]>.1))),frel(.005,20));c.add(ell((0,.875,.335),(.026,.02,.016)),'#2a1c1a');c.bone('tail',0,(0,.3,-.2),((0,.6,-.4),(0,1.0,-.4),.17));c.add(chain([(0,.26,-.18),(0,.42,-.38),(0,.74,-.44),(0,1.0,-.38),(0,1.1,-.22)],[.08,.16,.19,.17,.07],.08),lambda p:mixc(tone('#d06a28','#f3a662',6)(p),H('#ffd2a0'),.6*ss(.1,.0,np.abs(p[...,0]))),frel(.014,13));return c.done()
def turtle():
    c=C((-.62,-.02,-.75),(.62,.98,.98),.0092,4200);c.spine(((0,.35,-.25),(0,.35,.15),.4)).bone('head',0,(0,.36,.48),((0,.45,.62),(0,.55,.78),.16));L=[]
    for z in(.28,-.3):
        for sg in(-1,1):c.bone(f'leg{len(c.legs)}',None,(sg*.33,.2,z),((sg*.36,.1,z),(sg*.38,.04,z),.1));c.legs.append(1)
        L.append(mir(chain([(.3,.24,z),(.4,.08,z*1.12)],[.12,.1])))
    f=smin(.06,ell((0,.24,-.03),(.4,.16,.5)),*L,chain([(0,.28,.4),(0,.42,.62),(0,.56,.7)],[.13,.12,.14]),ell((0,.6,.72),(.19,.18,.18)),cone((0,.22,-.5),(0,.2,-.68),.06,.012));sm=smile(.54,3,.1,.8,.007);f=sub(f,sm,.014);c.eyes(.1,.66,.84,.058,white=.12,yaw=.3,ir=('#24140b','#6b4a1c'));f=c.sock(f);c.add(f,lambda p:mixc(tone('#63b04e','#a4dd82',7)(p),H('#e8dfa0'),ss(.2,.13,p[...,1])*(np.abs(p[...,2])<.55)*(np.abs(p[...,0])<.28)))
    dm=inter(ell((0,.27,-.05),(.52,.47,.6)),half((0,-1,0),-.24),.03);Q=[(0,0)]+[(np.sin(i*1.047)*.6,np.cos(i*1.047)*.62) for i in range(6)]
    def cell(p):x=p[...,0]/.52;z=(p[...,2]+.05)/.6;D=np.sort(np.stack([np.hypot(x-a,z-b) for a,b in Q],-1),-1);return D[...,1]-D[...,0],D[...,0]
    def sc(p):e,d=cell(p);q=mixc(H('#3f7a34')*one(p),H('#7fc055'),ss(.45,.0,d)+.4*N(p,8));q=mixc(q,H('#2c5426'),ss(.075,.03,e)*(p[...,1]>.32));return mixc(q,H('#d8b45a'),ss(.31,.29,p[...,1]))
    c.add(dm,sc,lambda p:.018*ss(.08,.02,cell(p)[0]));return c.done()
def frog():
    c=C((-.52,-.02,-.45),(.52,.92,.55),.0082,3400);c.spine(((0,.28,-.1),(0,.3,.08),.24)).bone('head',0,(0,.38,.08),((0,.52,.16),(0,.5,.3),.2));L=[]
    for z,x in((.2,.2),(-.12,.3)):
        for sg in(-1,1):c.bone(f'leg{len(c.legs)}',None,(sg*x,.2,z),((sg*(x+.02),.1,z),(sg*(x+.02),.03,z+.06),.08));c.legs.append(1)
    L=[mir(chain([(.18,.26,.14),(.22,.05,.22)],[.065,.045])),mir(smin(.04,ell((.29,.17,-.1),(.12,.14,.2)),ell((.33,.04,.06),(.08,.035,.15)))),*[mir(cone((.22,.03,.22),(.22+dx,.022,.33),.026,.024)) for dx in(-.06,0,.06)]]
    f=smin(.06,ell((0,.29,-.04),(.27,.25,.29)),ell((0,.5,.13),(.29,.2,.23)),mir(ell((.15,.67,.13),(.12,.12,.11))),*L);sm=smile(.44,.9,.21,.18,.008);f=sub(f,sm,.014);c.eyes(.155,.7,.185,.088,white=.1,ry=1.05,yaw=.15,lids=0,ir=('#1a1408','#c9a02a'));f=c.sock(f);c.add(f,lambda p:mixc(mixc(tone('#46a838','#82dc5c',7)(p),H('#eef8b8'),ss(0,.07,.2-np.hypot(p[...,0],(p[...,1]-.3)*.8))*(p[...,2]>.05)),H('#2f8a2a'),.8*ss(.14,.2,N.fbm(p,6,2))*(p[...,2]<.05)*(p[...,1]>.25)));return c.done()
ALL=dict(cow=cow,calf=lambda:cow(1),sheep=sheep,wool=wool,horse=equine,donkey=lambda:equine('donkey'),goat=goat,camel=camel,buffalo=buffalo,dog=dog,cat=feline,fox=lambda:feline('fox'),bear=bear,rabbit=rabbit,hedgehog=hedgehog,squirrel=squirrel,turtle=turtle,frog=frog,**{k:(lambda k=k:fowl(k)) for k in('chicken','rooster','duck','chick','goose','turkey','peacock')})
