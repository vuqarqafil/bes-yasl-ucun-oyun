# insanlar: başlar, bədənlər, papaqlar (hamısı Ravinin ölçüsündə)
from sdf import *
N=Noise(3);H=hexc;HP=(0,1.3,0);EP=(0,1.65,.33)
one=lambda p:np.ones_like(p)
def tone(a,b,f=9,k=.45):a=H(a);b=H(b);return lambda p:mixc(a*one(p),b,k+.9*N(p,f))
def head(skin='#f7c199',iris=('#8a4b1e','#c98436','#3a1e0e'),hair=('#5a3218','#a5652f'),style='boy',brow='#4a2a16',lash=0,stache=0,beard=0,ew=1.,cheek=.62,ear=1):
    G=[]
    hd=smin(.12,ell((0,1.66,0),(.445,.43,.42)),mir(ell((.2,1.5,.17),(.21,.19,.21))),ell((0,1.36,.12),(.2,.13,.19)));hd=smin(.035,hd,ell((0,1.555,.435),(.062,.055,.06)),mir(ell((.032,1.545,.42),(.04,.035,.04))))
    if ear:hd=smin(.04,hd,mir(sub(ell((.455,1.6,-.01),(.075,.125,.1),rot(0,.35,0)),ell((.505,1.605,.035),(.04,.08,.055),rot(0,.35,0)),.03)))
    hd=sub(hd,mir(ell((.165,1.65,.435),(.115,.135,.055))),.05);mouth=inter(ell((0,1.455,.4),(.15,.088,.2)),lambda p:p[...,1]-(1.448+1.5*p[...,0]**2),.02);hd=sub(hd,mouth,.022);hd=smin(.05,hd,cone((0,1.12,-.01),(0,1.36,0),.115,.12))
    def sk(p):
        c=H(skin)*one(p);x=np.abs(p[...,0]);c=mixc(c,H('#f08a72'),cheek*np.exp(-(((x-.27)/.095)**2+((p[...,1]-1.5)/.07)**2)));c=mixc(c,H('#ec9a7c'),.55*np.exp(-((p[...,0]/.07)**2+((p[...,1]-1.55)/.05)**2))*(p[...,2]>.38));c=mixc(c,H('#ea9477'),.5*ss(.44,.5,x)*(p[...,1]>1.4));c=mixc(c,H('#d98a68'),.35*np.exp(-(((x-.165)/.14)**2+((p[...,1]-1.655)/.15)**2))*(p[...,2]>.2));mm=np.exp(-(np.abs(mouth(p))/.0075)**2)*(p[...,2]>.3);c=mixc(c,H('#c9584f' if lash else '#c25f50'),(.95 if lash else .7)*mm)
        if beard:c=mixc(c,H(hair[0]),.25*ss(1.5,1.4,p[...,1])*(p[...,1]>1.27))
        return c*(1+.03*N(p,30))[...,None]
    G.append((hd,sk));G.append((inter(ell((0,1.45,.27),(.15,.12,.14)),lambda p:p[...,1]-(1.452+1.5*p[...,0]**2)),'#7a1f22'));G.append((inter(off(ell((0,1.45,.27),(.15,.12,.14)),.007),lambda p:np.abs(p[...,1]-1.427-1.5*p[...,0]**2)-.016,.008),'#fffaf0'));G.append((ell((0,1.388,.33),(.075,.03,.075)),'#ee7d80'))
    def eyec(p):
        x=np.abs(p[...,0])-.158;y=p[...,1]-1.645;r=np.hypot(x/.93,y);c=H('#fdfdfb')*one(p);c=mixc(c,H('#b9c4d6'),.6*ss(.05,.13,y));c=mixc(c,H(iris[2]),ss(.078,.072,r));c=mixc(c,mixc(H(iris[0])*one(c),H(iris[1]),ss(.01,-.06,y)),ss(.066,.06,r));c=mixc(c,H('#120806'),ss(.04,.035,r));sx=p[...,0]-np.sign(p[...,0])*.158;c=mixc(c,H('#ffffff'),ss(.026,.021,np.hypot(sx+.026,y-.036)));return mixc(c,H('#ffffff'),.8*ss(.013,.009,np.hypot(sx-.028,y+.032)))
    G.append((mir(ell((.165,1.65,.335),(.1,.125,.085))),eyec,None,'eye'));k=1.5 if lash else 1
    lid=lambda s:chain([(s*.075,1.728,.432),(s*.11,1.768,.436),(s*.165,1.785,.43),(s*.228,1.765,.4),(s*(.275+.02*lash),1.715+.02*lash,.358)],[.003*k,.007*k,.011*k,.012*k,.006*k]);L=[lid(1),lid(-1)]
    if lash:L+=[cone((s*(.235+.02*i),1.765-.02*i,.395-.018*i),(s*(.275+.03*i),1.805-.025*i,.4-.02*i),.011,.003) for s in(1,-1) for i in(0,1,2)]
    G.append((smin(.01,*L),'#3a2014',None,'eye'));bt=.55 if lash else 1.45 if stache else 1
    G.append((smin(.01,*[chain([(s*.095,1.905,.41),(s*.175,1.912,.394),(s*.255,1.868,.35)],[.012*bt,.017*bt,.008*bt]) for s in(1,-1)]),brow))
    rg=np.random.default_rng(5);tf=[]
    cap=inter(ell((0,1.72,-.045),(.475,.44,.455)),lambda p:np.maximum(p[...,2]-.24,-(p[...,1]-1.5)-.12*(p[...,2]<-.1)),.05);tf.append(cap)
    if style in('boy','spiky','man'):
        for i in range(13):
            t=(i-6)/6;x=t*.4;z=.41-abs(t)**2.2*.26;L0=(.13 if style!='man' else .07)+.05*rg.random()-(.02 if abs(t)<.5 else -.06);sw=.05*(1 if i%3 else -1)*(1 if style=='boy' else -1);tf.append(chain([(x*.92,1.96,z-.06),(x+sw*.3,1.955-L0*.5,z+.035),(x+sw,1.955-L0,z+.02)],[.07,.052,.008]))
        for s in(-1,1):
            for i in range(6):z=.2-i*.1;tf.append(chain([(s*.42,1.85,z),(s*.475,1.72,z),(s*(.475+.01*(i%2)),1.55-.05*(i%2)-.012*i,z+.03)],[.075,.06,.01]))
        for i in range(11):a=np.pi+(i-5)*.27;tf.append(chain([(np.sin(a)*.42,1.75,np.cos(a)*.42-.03),(np.sin(a)*.47,1.52,np.cos(a)*.46-.03),(np.sin(a)*.45+.02,1.34+.05*(i%2),np.cos(a)*.44-.03)],[.09,.07,.01]))
        for i in range(22 if style=='spiky' else 12):a=i*2.4;r=.33*np.sqrt((i+.5)/22);u=.16 if style=='spiky' else .05;tf.append(chain([(np.sin(a)*r,2.03-r*.4,np.cos(a)*r-.05),(np.sin(a)*(r+.09),2.1-r*.35+u*.6,np.cos(a)*(r+.09)-.03),(np.sin(a)*(r+.17),2.08-r*.4+u,np.cos(a)*(r+.17)-.02)],[.12,.07,.01]))
    else:
        for i in range(9):t=(i-4)/4;tf.append(chain([(.12,2.1,.12),(t*.3+.05,2.0,.36-abs(t)*.1),(t*.43,1.86-abs(t)*.05,.38-abs(t)*.17),(t*.47,1.72-abs(t)*.12,.33-abs(t)*.2)],[.05,.075,.055,.012]))
        for i in range(10):a=i*.628;tf.append(chain([(0,2.12,-.06),(np.sin(a)*.3,2.06,np.cos(a)*.3-.08),(np.sin(a)*.45,1.85,np.cos(a)*.42-.07)],[.07,.09,.07]))
        if style=='long':
            for i in range(17):
                a=np.pi+(i-8)*.24;w=.03*(1 if i%2 else -1);tf.append(chain([(np.sin(a)*.45,1.8,np.cos(a)*.42-.04),(np.sin(a)*.51+w,1.5,np.cos(a)*.49-.04),(np.sin(a)*.5-w,1.2,np.cos(a)*.5-.02),(np.sin(a)*.43+w,.98+.03*(i%3),np.cos(a)*.46)],[.09,.095,.08,.015]))
        if style=='pig':
            for i in range(11):a=np.pi+(i-5)*.28;tf.append(chain([(np.sin(a)*.44,1.75,np.cos(a)*.42-.04),(np.sin(a)*.47,1.5,np.cos(a)*.46-.03),(np.sin(a)*.42,1.36,np.cos(a)*.42-.03)],[.09,.07,.03]))
            for s in(-1,1):tf.append(chain([(s*.42,1.82,-.12),(s*.62,1.84,-.12),(s*.74,1.62,-.08),(s*.7,1.36,-.04),(s*.76,1.24,.0)],[.05,.085,.115,.085,.012],.05))
        if style=='bun':
            for i in range(11):a=np.pi+(i-5)*.28;tf.append(chain([(np.sin(a)*.45,1.75,np.cos(a)*.43-.04),(np.sin(a)*.45,1.5,np.cos(a)*.45-.03),(np.sin(a)*.3,1.42,np.cos(a)*.42-.03)],[.09,.07,.05]))
            tf.append(ell((0,2.2,-.16),(.2,.17,.19)))
    hr=smin(.03,*tf);G.append((hr,lambda p:mixc(H(hair[0])*one(p),H(hair[1]),.35+.9*N(np.stack([np.arctan2(p[...,0],p[...,2])*3.2,p[...,1]*.35,p[...,1]*0],-1),9)),lambda p:.0065*np.sin(np.arctan2(p[...,0],p[...,2]+.03)*58+4*N(p,5))))
    if stache:G.append((smin(.03,*[chain([(s*.01,1.505,.45),(s*.09,1.5,.44),(s*.17,1.485,.4),(s*.215,1.52,.36)],[.03,.036,.028,.006]) for s in(1,-1)]),tone(hair[0],hair[1],14)))
    if beard:G.append((inter(off(smin(.1,ell((0,1.38,.1),(.26,.16,.24)),mir(ell((.27,1.5,.08),(.17,.17,.2)))),.02),lambda p:np.maximum(p[...,1]-(1.33+1.9*np.abs(p[...,0])**1.4),-p[...,2]-.05),.03),tone(hair[0],hair[1],14),lambda p:.007*np.sin(p[...,0]*70+3*N(p,6))))
    if style=='pig':G.append((mir(smin(.015,ell((.52,1.9,-.08),(.075,.055,.035),rot(0,0,.7)),ell((.52,1.78,-.08),(.075,.055,.035),rot(0,0,-.7)),ell((.5,1.84,-.07),(.035,.035,.035)))),'#ff5d8a'))
    if style in('long','bun'):G.append((mir(ell((.475,1.47,.02),(.024,.03,.024))),'#ffcf4a'))
    return dict(g=G,lo=(-.92,.92,-.8),hi=(.92,2.42,.62),res=.0085,bones=[('head',None,HP,None),('eyes',0,EP,'eye')],tri=5200,tex=512)
def tee(p):return np.abs(p[...,0])
def body(kind='farm',c=None,skin='#f7c199'):
    c=c or {};G=[];sh=c.get('shirt','#d8332f');sh2=c.get('shirt2','#8f1a22');pn=c.get('pants','#2f5fae');pn2=c.get('pants2','#6d9ade');bc=c.get('boot',('#7a4320','#a9662f'));dress=kind in('dress',)
    sk=lambda p:H(skin)*(1+.03*N(p,30))[...,None];tor0=smin(.1,cone((0,.8,0),(0,1.1,-.01),.265,.19),ell((0,.74,.05),(.27,.2,.24)));thick={'astro':.05,'fire':.025,'cook':.015,'doc':.015}.get(kind,0);tor0=off(tor0,thick)
    longs=kind in('santa','cook','doc','fire','hero','king','astro') or c.get('long');neck=cone((0,1.08,-.01),(0,1.3,0),.115,.115);G.append((neck,sk))
    up=chain([(.17,1.12,0),(.31,1.03,.0),(.405,.9,.02)],[.1,.115,.12 if not longs else .1],.05);fore=chain([(.4,.92,.02),(.47,.75,.05),(.505,.62,.09)],[.076,.07,.054])
    def hand(cc,u):
        cc=A(*cc);u=A(*u);side=A(0,0,1);f=[ell(tuple(cc),(.055,.078,.066))]
        for i in range(4):b=cc+side*(-.045+.03*i)+u*.045;t=b+u*(.088-.014*abs(i-1.4))+A(-.012,0,.004*i);f.append(cone(tuple(b),tuple(t),.021,.0185))
        b=cc+side*.045;f.append(cone(tuple(b),tuple(b+side*.045+u*.045+A(-.02,0,0)),.024,.02));return smin(.018,*f)
    hnd=hand((.515,.575,.1),(.08,-1,.12));arm=smin(.05,fore,hnd)
    if longs:
        slv=smin(.06,up,off(fore,.018+thick*.6));slv=inter(slv,lambda p:.63-p[...,1],.012);glove={'astro':'#dfe6ee','hero':'#2a5fd6','fire':'#5a4632'}.get(kind)
        G.append((mir(off(hnd,.012) if glove else hnd),glove or sk));
    else:G.append((mir(arm),sk));slv=up
    top=smin(.06,tor0,mir(slv))
    if kind in('farm','boy','man'):top=smin(.02,top,tor((0,1.19,-.005),.125,.032,rot(.12,0,0)),mir(box((.075,1.2,.115),(.075,.02,.05),.015,rot(.5,.5,-.35))))
    g_=lambda v,f:ss(.15,.5,np.sin(v*f))
    def plaid(p):
        u=p[...,0]+.4*(np.abs(p[...,0])>.3)*p[...,1];q=H(sh)*one(p);q=mixc(q,H(sh2),.6*g_(u,42));q=mixc(q,H(sh2),.6*g_(p[...,1],42));return mixc(q,H('#ffe9d0'),.75*np.maximum(ss(.93,.98,np.sin(u*42+1.9)),ss(.93,.98,np.sin(p[...,1]*42+1.9))))
    stripe=lambda p:mixc(H(sh)*one(p),H(sh2),ss(-.1,.1,np.sin(p[...,1]*48+.5*np.abs(p[...,0]))))
    fold=lambda p:.012*N(p*A(1,1.7,1),9)
    if kind=='farm':G.append((top,plaid,fold));G.append((mir(smin(.01,tor((.415,.89,.02),.105,.03,rot(0,0,.6)))),plaid))
    elif kind=='boy':G.append((top,stripe,fold));G.append((mir(tor((.415,.89,.02),.108,.018,rot(0,0,.6))),sh2))
    elif kind=='man':
        G.append((top,tone(sh,sh2,6),fold));G.append((inter(off(tor0,.026),lambda p:np.maximum(.045+.16*np.maximum(p[...,1]-.95,0)-np.abs(p[...,0])*(p[...,2]>0)-9*(p[...,2]<=0),np.maximum(p[...,1]-1.13,.72-p[...,1])),.02),tone('#6b4a2e','#96703f',9)));G.append((smin(.01,*[ell((0,y,.262-.03*i),(.018,.018,.012)) for i,y in enumerate((.86,.95,1.04))]),'#fff3da'))
    elif kind=='dress':
        def nc(p):q=H(sh)*one(p);dd=np.hypot((p[...,0]*7+.5*np.floor(p[...,1]*9))%1-.5,(p[...,1]*9)%1-.5);q=mixc(q,H(c.get('dot','#ffffff')),.9*ss(.2,.15,dd)*(p[...,1]<1.02));return mixc(q,H(sh2),.5*ss(.5,.33,p[...,1])*0)
        def skirt(p):
            r=np.hypot(p[...,0],p[...,2]);a=np.arctan2(p[...,0],p[...,2]);y=p[...,1];R=.235+.55*np.maximum(.95-y,0)**1.05+.022*np.sin(a*9)*ss(.9,.4,y);return np.maximum(np.maximum(r-R,.36-y),y-.97)*.72
        G.append((smin(.05,top,skirt),nc,fold));G.append((tor((0,.93,.0),.245,.03,None,(1,1.2,.92)),sh2));G.append((lambda p:np.maximum(np.abs(p[...,1]-.375)-.02,np.abs(np.hypot(p[...,0],p[...,2])-(.235+.55*(.575)**1.05+.022*np.sin(np.arctan2(p[...,0],p[...,2])*9)))-.022)*.7,sh2));G.append((mir(tor((.41,.89,.02),.108,.026,rot(0,0,.6))),sh2));G.append((mir(ell((.07,1.17,.13),(.075,.05,.04),rot(0,.3,-.35))),'#ffffff'))
        if c.get('apron'):G.append((inter(off(smin(.05,tor0,skirt),.02),lambda p:np.maximum(np.maximum(np.abs(p[...,0])-(.1+.22*np.maximum(1.0-p[...,1],0)),np.maximum(p[...,1]-1.05,.43-p[...,1])),-p[...,2]),.02),lambda p:mixc(H('#fffaf0')*one(p),H('#ffb3c9'),.8*(np.abs(p[...,1]-.5)<.018))))
    elif kind=='foot':
        G.append((top,lambda p:mixc(H('#2486e0')*one(p),H('#ffffff'),(ss(.03,.022,np.abs(np.abs(p[...,0])-.13)))*(np.abs(p[...,0])<.3)),fold));G.append((tor((0,1.18,-.005),.128,.022,rot(.12,0,0)),'#ffffff'));G.append((mir(tor((.415,.89,.02),.106,.02,rot(0,0,.6))),'#ffffff'));zz=.255
        G.append((smin(.004,box((-.045,.98,.225),(.012,.055,.02),.006,rot(-.12,0,0)),tor((.035,.98,.225),.036,.0125,rot(1.45,0,0),(1,1,1.5))),'#ffffff'))
    elif kind=='cook':
        G.append((smin(.04,top,lambda p:np.maximum(np.maximum(np.hypot(p[...,0],p[...,2])-(.27+.12*np.maximum(.85-p[...,1],0)),.5-p[...,1]),p[...,1]-.9)*.9),tone('#eef1f5','#ffffff',7),fold));G.append((mir(smin(.004,*[ell((.075,y,z),(.02,.02,.016)) for y,z in((1.0,.232),(.88,.285),(.76,.318),(.64,.335))])),'#30343c'));G.append((smin(.02,tor((0,1.17,0),.135,.045,rot(.2,0,0)),ell((.03,1.08,.2),(.05,.09,.03),rot(-.2,0,.3)),ell((-.04,1.09,.2),(.045,.08,.03),rot(-.2,0,-.4))),tone('#d92c30','#f25a4f',12)));
    elif kind=='doc':
        G.append((off(tor0,-.02),'#7cc4f2'));G.append((sub(smin(.05,top,lambda p:np.maximum(np.maximum(np.hypot(p[...,0],p[...,2])-(.275+.16*np.maximum(.9-p[...,1],0)),.36-p[...,1]),p[...,1]-.9)*.9),lambda p:np.maximum(np.abs(p[...,0])-(.012+.35*np.maximum(p[...,1]-.98,0)),-p[...,2]),.02),tone('#eef2f7','#ffffff',7),fold));G.append((smin(.012,chain([(-.1,1.2,.08),(-.11,1.05,.23),(-.05,.95,.27)],[.013]*3),chain([(.1,1.2,.08),(.11,1.05,.23),(-.05,.95,.27)],[.013]*3)),'#3a4664'));G.append((ell((-.05,.91,.28),(.035,.035,.016)),'#cfd8e4'));G.append((box((.15,1.0,.235),(.05,.045,.02),.01,rot(-.1,.4,0)),lambda p:mixc(H('#ffffff')*one(p),H('#e5343d'),np.maximum((np.abs(p[...,0]-.15)<.01)*(np.abs(p[...,1]-1.0)<.03),(np.abs(p[...,1]-1.0)<.01)*(np.abs(p[...,0]-.15)<.03))*1.)))
    elif kind=='santa':
        ct=smin(.05,top,lambda p:np.maximum(np.maximum(np.hypot(p[...,0],p[...,2])-(.285+.16*np.maximum(.9-p[...,1],0)),.36-p[...,1]),p[...,1]-.9)*.9);G.append((ct,tone('#c8202a','#ea4a46',7),fold));G.append((tor((0,.4,0),.36,.05),tone('#eef1f5','#ffffff',12)));G.append((tor((0,1.16,-.005),.15,.05,rot(.12,0,0)),tone('#eef1f5','#ffffff',12)));G.append((inter(off(ct,.014),lambda p:np.abs(p[...,1]-.78)-.035,.008),'#23262e'));G.append((box((0,.78,.325),(.055,.05,.02),.012),'#ffcf4a'));G.append((inter(off(ct,.02),lambda p:np.maximum(np.abs(p[...,0])-.035,-p[...,2]),.01),tone('#eef1f5','#ffffff',12)))
    elif kind=='fire':
        def fc(p):q=mixc(H('#22305c')*one(p),H('#35498a'),.4+.8*N(p,8));y=p[...,1];b=np.maximum(ss(.032,.026,np.abs(y-.98)),ss(.032,.026,np.abs(y-.8)))*(np.abs(p[...,0])<.34);b=np.maximum(b,ss(.032,.026,np.abs(np.abs(p[...,0])+.3*(y-.8)-.43))*(np.abs(p[...,0])>.36));q=mixc(q,H('#ffd84a'),b);return mixc(q,H('#e8edf2'),b*(np.abs(np.where(np.abs(p[...,0])>.36,0,np.minimum(np.abs(y-.98),np.abs(y-.8))))<.009))
        G.append((smin(.04,top,lambda p:np.maximum(np.maximum(np.hypot(p[...,0],p[...,2])-.315,.6-p[...,1]),p[...,1]-.9)*.9),fc,fold));G.append((tor((0,1.18,0),.14,.045,rot(.12,0,0)),'#1a2546'));G.append((smin(.005,*[box((0,y,.3-.045*i),(.035,.018,.015),.008) for i,y in enumerate((.74,.89,1.05))]),'#cfd8e4'))
    elif kind=='hero':
        def st(p):x=p[...,0];y=p[...,1]-1.02;a=np.arctan2(x,y);r=np.hypot(x,y);k=2*np.pi/5;a=np.abs((a+k/2)%k-k/2);return r-(.135+(.055-.135)*a/(np.pi/5))
        G.append((top,lambda p:mixc(tone('#d8242e','#f0484a',7)(p),H('#ffd23f'),ss(.004,-.004,st(p))*(p[...,2]>.05)),fold));G.append((tor((0,.8,.01),.275,.034,None,(1,1.2,.95)),'#ffcf3a'));G.append((ell((0,.8,.285),(.05,.04,.02)),'#ffe58a'))
        def cape(p):y=p[...,1];w=.2+.24*np.maximum(1.2-y,0);z=-.17-.3*np.maximum(1.18-y,0)**1.1-.03*np.sin(p[...,0]*22)*ss(1.1,.6,y);return np.maximum(np.maximum(np.abs(p[...,2]-z)-.018,np.abs(p[...,0])-w),np.maximum(y-1.2,.38-y))*.75
        G.append((smin(.03,cape,tor((0,1.18,-.01),.15,.032,rot(.2,0,0))),tone('#2350c4','#3f78ee',6)))
    elif kind=='king':
        G.append((smin(.05,top,lambda p:np.maximum(np.maximum(np.hypot(p[...,0],p[...,2])-(.27+.3*np.maximum(.85-p[...,1],0)),.5-p[...,1]),p[...,1]-.9)*.85),lambda p:mixc(tone('#6a3fc8','#8f63ea',7)(p),H('#ffcf4a'),np.maximum(ss(.03,.022,np.abs(p[...,0]))*(p[...,2]>0)*(np.abs(p[...,0])<.3),ss(.028,.02,np.abs(p[...,1]-.525))*(np.abs(p[...,0])<.42))),fold));G.append((tor((0,.82,.01),.285,.032,None,(1,1.2,.95)),'#ffcf4a'));G.append((mir(tor((.5,.64,.085),.07,.03,rot(0,0,.2))),'#ffffff'))
        def cape(p):y=p[...,1];w=.24+.3*np.maximum(1.2-y,0);z=-.18-.34*np.maximum(1.18-y,0)**1.1-.03*np.sin(p[...,0]*20)*ss(1.1,.6,y);return np.maximum(np.maximum(np.abs(p[...,2]-z)-.022,np.abs(p[...,0])-w),np.maximum(y-1.2,.32-y))*.7
        G.append((cape,lambda p:mixc(tone('#c21f33','#e84452',6)(p),H('#fff8ee'),ss(.4,.385,p[...,1]))));G.append((tor((0,1.17,-.01),.165,.07,rot(.2,0,0)),lambda p:mixc(H('#fffaf0')*one(p),H('#2a2224'),ss(.55,.62,N(p,14)*1.6)),lambda p:.008*N(p,24)))
    elif kind=='astro':
        G.append((top,lambda p:mixc(tone('#e4eaf2','#ffffff',6)(p),H('#ff8f2e'),ss(.024,.018,np.abs(np.abs(p[...,0])*.75-(p[...,1]-.8)*-.45-.3))*(np.abs(p[...,0])>.36)),lambda p:.016*N(p*A(1,1.8,1),8)));G.append((tor((0,1.19,0),.2,.05,rot(.05,0,0)),'#c3cedb'));G.append((box((0,.99,.27),(.14,.1,.05),.03,rot(-.08,0,0)),'#dfe6ee'));G.append((smin(.003,ell((-.07,1.03,.325),(.022,.022,.012)),ell((0,1.03,.325),(.022,.022,.012))),'#f0392f'));G.append((ell((.07,1.03,.325),(.022,.022,.012)),'#4cd964'));G.append((box((0,.96,.32),(.09,.022,.012),.008),'#3f8fd6'));G.append((box((0,.98,-.33),(.2,.27,.11),.05),tone('#cfd8e4','#eef3f8',6)));G.append((tor((0,.78,.01),.32,.035,None,(1,1.2,.95)),'#ff8f2e'))
    # ayaqlar
    boots=mir(smin(.05,cone((.158,.2,0),(.16,.1,.0),.108,.105),ell((.165,.075,.085),(.115,.085,.165))));boots=inter(boots,half((0,-1,0),-.035),.01);sole=mir(inter(smin(.05,ell((.165,.05,.08),(.127,.09,.178)),cone((.16,.05,0),(.16,.06,-.02),.112,.112)),lambda p:np.abs(p[...,1]-.025)-.025,.008))
    if kind=='dress' or kind=='foot' or c.get('shorts'):
        legs=mir(chain([(.13,.62,0),(.15,.38,.0),(.158,.2,.0)],[.13,.092,.08],.03));sock={'foot':'#2486e0'}.get(kind,'#ffffff');G.append((legs,lambda p:mixc(sk(p),H(sock),ss(.32,.31,p[...,1]))));G.append((mir(tor((.153,.32,0),.083,.018)),sock if kind!='foot' else '#ffffff'))
        if kind!='dress':sr=smin(.07,ell((0,.68,.02),(.275,.17,.24)),mir(cone((.135,.6,0),(.155,.43,0),.15,.155)));G.append((inter(sr,lambda p:.44-p[...,1],.015),tone(*((('#e8edf3','#ffffff')) if kind=='foot' else (pn,pn2)),8),fold))
    else:
        w={'astro':.03,'fire':.015}.get(kind,0);pel=off(smin(.09,ell((0,.66,.02),(.285,.2,.255)),mir(cone((.13,.58,.0),(.155,.24,.005),.152,.128))),w)
        if kind=='farm':
            bib=inter(off(tor0,.03),lambda p:np.maximum(np.maximum(np.abs(p[...,0])-.165,p[...,1]-1.075),-p[...,2]),.02);wst=inter(off(tor0,.022),half((0,1,0),.83),.02);st1=lambda s:inter(off(smin(.1,tor0,cone((0,1.1,0),(0,1.16,0),.2,.17)),.034),lambda p:np.maximum(np.abs((p[...,0]*s-.135)-.04*np.sign(p[...,2])*(p[...,1]-1.05))-.036,1.03-p[...,1]),.01);den=smin(.012,smin(.03,pel,wst),bib,st1(1),st1(-1));den=smin(.006,den,inter(off(tor0,.045),lambda p:np.maximum(np.maximum(np.abs(p[...,0])-.095,np.abs(p[...,1]-.925)-.07),-p[...,2]),.015))
            def denim(p):
                q=mixc(H(pn)*one(p),H(pn2),.38+.14*np.sin((p[...,0]+p[...,1])*210)+.55*N.fbm(p,7,3));x=np.abs(p[...,0]);f=p[...,2]>0;s=np.zeros(p.shape[:-1]);dash=np.sin(p[...,1]*150+p[...,0]*150)>-.2;y=p[...,1]
                for m in((np.abs(x-.148)<.005)*(y>.84)*(y<1.07),(np.abs(y-1.057)<.005)*(x<.15),(np.abs(x-.083)<.0045)*(y>.86)*(y<.99),(np.abs(y-.978)<.0045)*(x<.088),(np.abs(y-.868)<.0045)*(x<.088)):s=np.maximum(s,m*f)
                return mixc(q,H('#ffcf6b'),.9*s*dash)
            G.append((den,denim,lambda p:.013*N(p*A(.7,1.6,.7),8)*ss(.85,.5,p[...,1])));G.append((mir(tor((.155,.235,.005),.125,.028)),lambda p:mixc(H(pn2)*one(p),H('#ffffff'),.35+.15*np.sin((p[...,0]+p[...,1])*200))));G.append((mir(ell((.13,1.04,.238),(.03,.03,.014))),'#f6b92e'))
        else:
            pc={'cook':('#4a5468','#66718a'),'doc':('#3a7fc4','#62a4e4'),'fire':('#22305c','#35498a'),'hero':('#2350c4','#3f78ee'),'king':('#efe6d2','#fffaf0'),'astro':('#e4eaf2','#ffffff')}.get(kind,(pn,pn2));base=tone(*pc,8)
            G.append((pel,(lambda p:mixc(base(p),H('#ffd84a'),ss(.03,.022,np.abs(p[...,1]-.33)))) if kind=='fire' else (lambda p:mixc(base(p),H('#ff8f2e'),ss(.022,.016,np.abs(p[...,1]-.42)))) if kind=='astro' else base,lambda p:.013*N(p*A(.7,1.6,.7),8)))
            if kind in('man',):G.append((tor((0,.8,.01),.268,.028,None,(1,1.2,.95)),'#4a2f1c'))
    bc={'foot':('#20262e','#3a434f'),'cook':('#26292f','#40454d'),'doc':('#e8edf3','#ffffff'),'fire':('#1c1e22','#3a3d44'),'hero':('#e8b020','#ffdc5a'),'king':('#7a3f22','#a8623a'),'astro':('#c3cedb','#e6edf5')}.get(kind,bc);G.append((boots,tone(*bc,9)));G.append((sole,'#3a2416' if kind not in('astro','doc') else '#8a96a6'))
    AR=lambda s:((s*.2,1.09,0),[((s*.27,1.05,0),(s*.41,.9,.02),.085),((s*.41,.9,.02),(s*.52,.52,.11),.07)]);LG=lambda s:((s*.15,.64,0),[((s*.15,.52,0),(s*.16,.05,.03),.12)])
    return dict(g=G,lo=(-.7,-.02,-.72),hi=(.7,1.34,.7),res=.0082,bones=[('body',None,(0,0,0),[((0,.68,0),(0,1.1,0),.24)]+([((0,.9,0),(0,.42,0),.4)] if kind=='dress' else [((0,.82,0),(0,.55,0),.33)] if kind in('king','doc','cook','fire') else [])),('armL',0,*AR(-1)),('armR',0,*AR(1)),('legL',None,*LG(-1)),('legR',None,*LG(1))],tri=5200,tex=512)
# ---------- papaqlar
def straw(p):
    r=np.hypot(p[...,0],p[...,2]+.02);a=np.arctan2(p[...,0],p[...,2]);u=np.where(p[...,1]>2.02,p[...,1]*1.15,r);w=np.sin(u*150);z=np.sin(a*70+np.floor(u*150/np.pi)*np.pi);c=mixc(H('#e2ab4a')*one(p),H('#ffdd86'),.5+.33*w*z+.35*N(p,12));return c*(1-.25*ss(.4,-1,w))[...,None]
def hat(k):
    G=[];Y=1.985;stud=lambda pts,r,c:G.append((smin(.002,*[ell(q,(r,r,r)) for q in pts]),c))
    if k in('straw','cowboy'):
        R=.66 if k=='straw' else .72
        def brim(p):
            r=np.hypot(p[...,0],p[...,2]);a=np.arctan2(p[...,0],p[...,2]);y=p[...,1]-(Y+.03*np.sin(2*a+.6)*(r/.7)**2-.05*np.maximum(r-.45,0)+.35*np.maximum(r-.52,0)**1.3) if k=='straw' else p[...,1]-(Y-.05*np.cos(a)**2+.42*np.abs(p[...,0])**2.2-.12*(np.abs(p[...,2])>.3)*(np.abs(p[...,2])-.3));return np.maximum(np.abs(y)-.018,r-R)*.7
        crown=sub(smin(.06,ell((0,2.03,-.03),(.45,.32,.44)),ell((0,2.19,-.03),(.35,.17,.34))),ell((0,2.42,.02),(.13,.12,.26) if k=='straw' else (.09,.17,.34)),.12);crown=inter(crown,half((0,-1,0),-(Y-.03)),.01);ht=smin(.035,brim,crown);G.append((ht,straw if k=='straw' else tone('#7a4a28','#a8703f',9),(lambda p:.0045*np.sin(np.where(p[...,1]>2.02,p[...,1]*1.15,np.hypot(p[...,0],p[...,2]+.02))*150)) if k=='straw' else (lambda p:.004*N(p,20))));G.append((lambda p:np.maximum(crown(p)-.018,np.abs(p[...,1]-2.065)-.045),tone('#c9252b','#ec4a45',9) if k=='straw' else '#3a2418'))
        if k=='straw':G.append((smin(.015,ell((.42,2.07,.2),(.075,.055,.035),rot(0,1.05,.35)),ell((.29,2.07,.37),(.075,.055,.035),rot(0,.6,-.35)),ell((.365,2.065,.3),(.035,.035,.035))),'#d92c30'))
        else:G.append((ell((0,2.065,.455),(.05,.045,.02)),'#ffcf4a'))
    if k=='cap':
        dm=inter(ell((0,1.96,-.03),(.5,.32,.485)),half((0,-1,0),-1.93),.02);seam=lambda p:.006*ss(.95,1,np.abs(np.cos(np.arctan2(p[...,0],p[...,2])*3)));G.append((dm,tone('#c4242b','#ea4540',7),seam));G.append((lambda p:np.maximum(np.abs(p[...,1]-(1.965-.35*np.maximum(p[...,2]-.4,0)-.55*p[...,0]**2))-.02,np.hypot(p[...,0]/.4,(p[...,2]-.36)/.4)-1)*.33,tone('#a81c24','#c9303a',7)));G.append((ell((0,2.28,-.03),(.035,.025,.035)),'#ffffff'));G.append((inter(off(dm,.012),lambda p:np.maximum(np.hypot(p[...,0],p[...,1]-2.09)-.1,-p[...,2]),.01),'#fffaf0'))
    if k=='crown':
        sh=lambda p:np.maximum(np.maximum(np.abs(np.hypot(p[...,0],p[...,2]+.03)-(.42+.1*(p[...,1]-2)))-.02,1.97-p[...,1]),p[...,1]-(2.13+.11*np.cos(np.arctan2(p[...,0],p[...,2]+.03)*7)))*.8;G.append((smin(.012,sh,tor((0,1.99,-.03),.42,.028),*[ell((np.sin(i*.8976)*.455,2.26,np.cos(i*.8976)*.455-.03),(.035,.035,.035)) for i in range(7)]),tone('#e8a417','#ffe06a',8)))
        for c,o in(('#e5343d',0),('#2f7fe0',1),('#36b45a',2)):stud([(np.sin(i*.8976)*.45,2.07,np.cos(i*.8976)*.45-.03) for i in range(7) if i%3==o],.036,c)
    if k=='santa':
        G.append((chain([(0,2.02,-.02),(0,2.25,-.04),(.05,2.46,-.08),(.2,2.58,-.12),(.38,2.5,-.12),(.47,2.36,-.1)],[.42,.33,.22,.13,.08,.05],.06),tone('#c8202a','#ea4a46',7),lambda p:.01*N(p*A(1,1.6,1),8)));G.append((tor((0,2.0,-.02),.45,.075),tone('#eef1f5','#ffffff',12),lambda p:.012*N(p,26)));G.append((ell((.49,2.29,-.1),(.1,.1,.1)),tone('#eef1f5','#ffffff',12),lambda p:.012*N(p,26)))
    if k=='papaq':
        G.append((smin(.08,inter(lambda p:np.hypot(p[...,0],p[...,2]+.03)-(.485+.05*(p[...,1]-2.1)),lambda p:np.abs(p[...,1]-2.13)-.2,.09),ell((0,2.3,-.03),(.42,.1,.41))),tone('#3a281c','#77583f',16),lambda p:.03*N(p,20)+.016*N(p,40)))
    if k=='wizard':
        G.append((smin(.05,lambda p:np.maximum(np.abs(p[...,1]-(1.985+.03*np.sin(np.arctan2(p[...,0],p[...,2])*3)))-.018,np.hypot(p[...,0],p[...,2])-.68)*.8,chain([(0,2.0,-.02),(0,2.25,-.03),(.03,2.5,-.07),(.12,2.74,-.13),(.25,2.84,-.13)],[.44,.29,.17,.08,.02],.06)),tone('#5a2fb0','#8458dc',7),lambda p:.012*N(p*A(1,1.6,1),8)));G.append((tor((0,2.03,-.02),.43,.045),'#ffcf4a'));stud([(.22,2.25,.2),(-.2,2.35,.13),(.05,2.5,.1),(-.3,2.16,.1),(.27,2.2,-.15),(-.12,2.3,-.3),(.12,2.18,.32)],.034,'#ffe88a')
    if k=='party':
        cc=cone((0,2.06,0),(0,2.62,0),.32,.03);G.append((inter(cc,half((0,-1,0),-2.04),.01),lambda p:np.where((np.floor((np.arctan2(p[...,0],p[...,2])/6.283*6+p[...,1]*4.5))%2==0)[...,None],H('#ff4f8b'),H('#ffd23f'))));G.append((smin(.03,*[ell((np.sin(i*2.4)*.05,2.65+.03*(i%3),np.cos(i*2.4)*.05),(.055,.055,.055)) for i in range(9)]),'#4dc3ff'));G.append((tor((0,2.06,0),.3,.03),'#ffffff'))
    if k=='chef':
        G.append((inter(lambda p:np.hypot(p[...,0],p[...,2]+.03)-.45,lambda p:np.abs(p[...,1]-2.06)-.11,.02),tone('#eef1f5','#ffffff',7),lambda p:.005*np.sin(np.arctan2(p[...,0],p[...,2])*40)));G.append((smin(.07,ell((0,2.3,-.03),(.42,.2,.42)),*[ell((np.sin(i*.785)*.33,2.3,np.cos(i*.785)*.33-.03),(.23,.2,.23)) for i in range(8)]),tone('#eef1f5','#ffffff',5)))
    if k=='doc':G.append((tor((0,1.98,-.03),.468,.034,rot(.06,0,0)),'#fbfdff'));G.append((sub(ell((0,2.06,.45),(.17,.17,.05)),ell((0,2.06,.52),(.15,.15,.05)),.01),tone('#cfdbe8','#ffffff',5)));G.append((ell((0,2.06,.475),(.035,.035,.02)),'#4a5670'))
    if k=='fire':
        dm=inter(ell((0,1.97,-.03),(.52,.4,.52)),half((0,-1,0),-1.94),.02);G.append((smin(.04,dm,lambda p:np.maximum(np.abs(p[...,1]-(1.95+.2*np.maximum(np.abs(p[...,0])-.4,0)-.25*np.maximum(-p[...,2]-.4,0)))-.022,np.hypot(p[...,0]/.66,(p[...,2]+.08)/.76)-1)*.5,inter(off(dm,.04),lambda p:np.abs(p[...,0])-.045,.02)),tone('#b81a16','#e8382c',7)));G.append((ell((0,2.13,.5),(.13,.15,.035),rot(-.35,0,0)),tone('#e8a417','#ffe06a',9)));G.append((ell((0,2.13,.535),(.06,.08,.02),rot(-.35,0,0)),'#c9252b'))
    if k=='mask':
        hd=ell((0,1.66,.005),(.468,.45,.468));G.append((sub(inter(hd,lambda p:np.maximum(np.abs(p[...,1]-1.665-.05*np.abs(p[...,0]))-.135,-p[...,2]-.1),.03),mir(ell((.163,1.65,.42),(.14,.14,.3))),.02),tone('#1f49b8','#3f74ee',7)));G.append((tor((0,1.69,-.03),.492,.03,None,(1,1.6,1)),tone('#1f49b8','#3f74ee',7)));G.append((smin(.02,cone((0,1.69,-.52),(.12,1.52,-.62),.035,.02),cone((0,1.69,-.52),(-.1,1.5,-.62),.035,.02),ell((0,1.69,-.53),(.05,.05,.04))),'#2f5fd6'))
    if k=='helmet':
        o=ell((0,1.68,-.01),(.64,.62,.62));sh=sub(sub(o,ell((0,1.68,-.01),(.59,.57,.57)),.01),lambda p:np.maximum(np.hypot(p[...,0]/.46,(p[...,1]-1.65)/.4)-1,-p[...,2]+.05)*.4,.03);G.append((sub(sh,half((0,1,0),1.2),.02),tone('#e4eaf2','#ffffff',5)));rm=lambda p:np.maximum(np.abs(np.hypot(p[...,0]/.47,(p[...,1]-1.65)/.41)-1)*.42-.032,np.abs(o(p)+.0)-.035);G.append((inter(rm,lambda p:.1-p[...,2],.01),'#ff8f2e'));G.append((mir(ell((.64,1.66,0),(.06,.14,.14))),'#c3cedb'));G.append((cone((.42,2.12,-.1),(.5,2.4,-.1),.018,.014),'#8a96a6'));G.append((ell((.5,2.42,-.1),(.05,.05,.05)),'#f0392f'))
    return dict(g=G,lo=(-.8,1.12 if k=='helmet' else 1.42 if k=='mask' else 1.85,-.86),hi=(.8,2.92 if k=='wizard' else 2.75 if k=='party' else 2.52,.8),res=.0085,bones=None,pivot=HP,tri=1700,tex=256)
BR=('#6b3a14','#b06a2c','#2a1508');GR=('#3f7a3a','#7fc05a','#16321a');BL=('#2a62b8','#6cb0f2','#12284e');HZ=('#7a5a22','#c49a48','#3a2a10')
HEADS=dict(aylin=lambda:head(hair=('#54301a','#a4663a'),style='pig',brow='#54301a',lash=1,iris=HZ),ugur=lambda:head(hair=('#2a1a12','#5c3e2a'),brow='#2a1a12',iris=BR),ravin=lambda:head(iris=('#2f8a3c','#86d65a','#123c1c')),boy=lambda:head(hair=('#1f1410','#4a342a'),brow='#1f1410',iris=BR),kid=lambda:head(hair=('#b0702a','#f0bc62'),style='spiky',brow='#a0692c',iris=BL),girl=lambda:head(hair=('#6b3a1c','#b8743a'),style='pig',brow='#6b3a1c',lash=1,iris=GR),mom=lambda:head(hair=('#4a2614','#94552c'),style='long',brow='#4a2614',lash=1,iris=HZ),dad=lambda:head(skin='#efb288',hair=('#24160f','#543724'),style='man',brow='#24160f',stache=1,cheek=.35),man=lambda:head(skin='#eeb68e',hair=('#9a9aa0','#dcdce0'),style='man',brow='#a6a6ac',stache=1,beard=1,iris=BL,cheek=.5),woman=lambda:head(hair=('#b57a26','#f3c768'),style='bun',brow='#a87430',lash=1,iris=BL))
BODIES=dict(aylin=lambda:body('farm',dict(shirt='#fff3e0',shirt2='#ff9ec4',pants='#9a63d8',pants2='#c49bf0',boot=('#c8487a','#f08ab0'))),ugur=lambda:body('farm',dict(shirt='#46a85c',shirt2='#246a38',pants='#40587c',pants2='#7390b8',boot=('#4a3020','#7a5438'))),farm=lambda:body(),dad=lambda:body('farm',dict(shirt='#3c9a5c',shirt2='#1f6038',pants='#6a4a2c',pants2='#a07a4e',boot=('#3a2418','#5e3c28')),'#efb288'),boy=lambda:body('boy',dict(shirt='#3f9ae8',shirt2='#fffaf0',pants='#4f7a3a',pants2='#7fae5c',shorts=1)),kid=lambda:body('farm',dict(shirt='#ffc42e',shirt2='#e08a14',pants='#7a4fc0',pants2='#a884e4')),man=lambda:body('man',dict(shirt='#dfe9f4',shirt2='#ffffff',pants='#4a4f64',pants2='#6c728a',long=1),'#eeb68e'),mom=lambda:body('dress',dict(shirt='#e8609c',shirt2='#c23c78',apron=1)),girl=lambda:body('dress',dict(shirt='#ffb52e',shirt2='#ff7a3c')),woman=lambda:body('dress',dict(shirt='#5a8fe0',shirt2='#3560b0',apron=1)),**{k:(lambda k=k:body(k)) for k in('foot','cook','doc','fire','hero','king','astro','santa')})
HATS={k:(lambda k=k:hat(k)) for k in('straw','cap','crown','cowboy','wizard','party','chef','doc','fire','mask','helmet','santa','papaq')}
ALL={**{'h_'+k:v for k,v in HEADS.items()},**{'b_'+k:v for k,v in BODIES.items()},**{'t_'+k:v for k,v in HATS.items()}}
