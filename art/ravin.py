from sdf import *
N=Noise(3)
def make():
    G=[];H=hexc
    # ---- baş
    head=smin(.12,ell((0,1.66,0),(.445,.43,.42)),mir(ell((.2,1.5,.17),(.21,.19,.21))),ell((0,1.36,.12),(.2,.13,.19)))
    head=smin(.035,head,ell((0,1.555,.435),(.062,.055,.06)),mir(ell((.032,1.545,.42),(.04,.035,.04))))
    ear=mir(sub(ell((.455,1.6,-.01),(.075,.125,.1),rot(0,.35,0)),ell((.505,1.605,.035),(.04,.08,.055),rot(0,.35,0)),.03));head=smin(.04,head,ear)
    head=sub(head,mir(ell((.165,1.65,.435),(.115,.135,.055))),.05)
    mouth=inter(ell((0,1.455,.4),(.15,.088,.2)),lambda p:p[...,1]-(1.448+1.5*p[...,0]**2),.02);head=sub(head,mouth,.022)
    head=smin(.05,head,cone((0,1.16,-.01),(0,1.36,0),.115,.12))
    def skin(p):
        c=np.broadcast_to(H('#f7c199'),p.shape).copy();x=np.abs(p[...,0])
        c=mixc(c,H('#f08a72'),.62*np.exp(-(((x-.27)/.095)**2+((p[...,1]-1.5)/.07)**2)));c=mixc(c,H('#ec9a7c'),.55*np.exp(-((p[...,0]/.07)**2+((p[...,1]-1.55)/.05)**2))*(p[...,2]>.38));c=mixc(c,H('#ea9477'),.5*ss(.44,.5,x)*(p[...,1]>1.4))
        c=mixc(c,H('#d98a68'),.35*np.exp(-(((x-.165)/.14)**2+((p[...,1]-1.655)/.15)**2))*(p[...,2]>.2));mm=np.exp(-(np.maximum(np.abs(mouth(p)),0)/.0065)**2)*(p[...,2]>.3);c=mixc(c,H('#c25f50'),.7*mm);return c*(1+.03*N(p,30))[...,None]
    G.append((head,skin))
    # ağız içi, dişlər, dil
    G.append((inter(ell((0,1.45,.27),(.15,.12,.14)),half((0,1,0),1.5)),'#7a1f22'));G.append((inter(off(ell((0,1.45,.27),(.15,.12,.14)),.007),lambda p:np.abs(p[...,1]-1.447-1.5*p[...,0]**2)-.024,.008),'#fffaf0'));G.append((ell((0,1.388,.33),(.075,.03,.075)),'#ee7d80'))
    # gözlər
    eye=mir(ell((.165,1.65,.335),(.1,.125,.085)))
    def eyec(p):
        x=np.abs(p[...,0])-.158;y=p[...,1]-1.645;r=np.hypot(x/.93,y);c=np.broadcast_to(H('#fdfdfb'),p.shape).copy();c=mixc(c,H('#b9c4d6'),.6*ss(.05,.13,y));c=mixc(c,H('#3a1e0e'),ss(.078,.072,r));c=mixc(c,mixc(H('#8a4b1e')*np.ones_like(c),H('#c98436'),ss(.01,-.06,y)),ss(.066,.06,r));c=mixc(c,H('#120806'),ss(.04,.035,r))
        hx=np.hypot(p[...,0]*1-np.sign(p[...,0])*.158+.026,y-.036);c=mixc(c,H('#ffffff'),ss(.026,.021,hx));hx=np.hypot(p[...,0]-np.sign(p[...,0])*.158-.028,y+.032);return mixc(c,H('#ffffff'),.8*ss(.013,.009,hx))
    G.append((eye,eyec))
    lid=lambda s:chain([(s*.075,1.728,.432),(s*.11,1.768,.436),(s*.165,1.785,.43),(s*.228,1.765,.4),(s*.275,1.715,.358)],[.003,.007,.011,.011,.005]);G.append((smin(.01,lid(1),lid(-1)),'#3a2014'))
    br=lambda s:chain([(s*.1,1.89,.412),(s*.175,1.9,.396),(s*.255,1.862,.352)],[.012,.017,.008]);G.append((smin(.01,br(1),br(-1)),'#4a2a16'))
    # saç: tel dəstələri
    cap=inter(ell((0,1.72,-.045),(.475,.44,.455)),lambda p:np.maximum(p[...,2]-.24,-(p[...,1]-1.5)-.12*(p[...,2]<-.1)),.05);tf=[cap];rg=np.random.default_rng(5)
    for i in range(13):
        t=(i-6)/6;x=t*.4;z=.41-abs(t)**2.2*.26;L=.13+.05*rg.random()-(.02 if abs(t)<.5 else -.06);sw=.05*(1 if i%3 else -1);tf.append(chain([(x*.92,1.96,z-.06),(x+sw*.3,1.955-L*.5,z+.035),(x+sw,1.955-L,z+.02)],[.07,.052,.008]))
    for s in(-1,1):
        for i in range(6):z=.2-i*.1;tf.append(chain([(s*.42,1.85,z),(s*.475,1.72,z),(s*(.475+.01*(i%2)),1.55-.05*(i%2)-.012*i,z+.03)],[.075,.06,.01]))
    for i in range(11):
        a=np.pi+(i-5)*.27;tf.append(chain([(np.sin(a)*.42,1.75,np.cos(a)*.42-.03),(np.sin(a)*.47,1.52,np.cos(a)*.46-.03),(np.sin(a)*.45+.02,1.34+.05*(i%2),np.cos(a)*.44-.03)],[.09,.07,.01]))
    hair=smin(.03,*tf);G.append((hair,lambda p:mixc(H('#5a3218')*np.ones_like(p),H('#a5652f'),.35+.9*N(np.stack([np.arctan2(p[...,0],p[...,2])*3.2,p[...,1]*.35,p[...,1]*0],-1),9)),lambda p:.007*np.sin(np.arctan2(p[...,0],p[...,2]+.03)*58+4*N(p,5))))
    # həsir papaq
    def brim(p):
        r=np.hypot(p[...,0],p[...,2]);a=np.arctan2(p[...,0],p[...,2]);y=p[...,1]-(1.955+.045*np.sin(2*a+.6)*(r/.8)**2-.05*np.maximum(r-.45,0)+.10*np.maximum(r-.62,0)**1.3*3);return np.maximum(np.abs(y)-.018,r-.79-.004*np.sin(a*9))*.8
    crown=sub(smin(.06,ell((0,2.0,-.03),(.425,.33,.415)),ell((0,2.16,-.03),(.33,.17,.32))),ell((0,2.40,.02),(.13,.12,.24)),.12);crown=inter(crown,half((0,-1,0),-1.93),.01);hat=smin(.035,brim,crown)
    def straw(p):
        r=np.hypot(p[...,0],p[...,2]+.02);a=np.arctan2(p[...,0],p[...,2]);u=np.where(p[...,1]>1.995,p[...,1]*1.15,r);w=np.sin(u*150);z=np.sin(a*70+np.floor(u*150/np.pi)*np.pi);c=mixc(H('#e2ab4a')*np.ones_like(p),H('#ffdd86'),.5+.33*w*z+.35*N(p,12));return c*(1-.25*ss(.4,-1,w))[...,None]
    G.append((hat,straw,lambda p:.0045*np.sin(np.where(p[...,1]>1.995,p[...,1]*1.15,np.hypot(p[...,0],p[...,2]+.02))*150)))
    band=lambda p:np.maximum(crown(p)-.018,np.abs(p[...,1]-2.03)-.05);G.append((band,lambda p:mixc(H('#c9252b')*np.ones_like(p),H('#ec4a45'),.5+.5*np.sin(p[...,1]*190))));bow=smin(.015,ell((.40,2.04,.2),(.075,.055,.035),rot(0,1.05,.35)),ell((.27,2.04,.36),(.075,.055,.035),rot(0,.6,-.35)),ell((.345,2.035,.295),(.035,.035,.035)));G.append((bow,'#d92c30'))
    # köynək (dama-dama)
    tor0=smin(.1,cone((0,.8,0),(0,1.1,-.01),.265,.19),ell((0,.74,.05),(.27,.2,.24)));slL=chain([(.17,1.13,0),(.33,1.02,.0),(.42,.9,.02)],[.1,.115,.12],.05);slR=chain([(-.17,1.12,0),(-.36,1.1,.03),(-.49,1.16,.06)],[.1,.115,.12],.05)
    col=lambda s:box((s*.075,1.2,.115),(.075,.02,.05),.015,rot(.5,s*.5,s*-.35));shirt=smin(.06,tor0,slL,slR);shirt=smin(.02,shirt,tor((0,1.19,-.005),.125,.032,rot(.12,0,0)),col(1),col(-1))
    def plaid(p):
        g=lambda v,f:ss(.15,.5,np.sin(v*f));u=p[...,0]+.4*(np.abs(p[...,0])>.3)*p[...,1];c=H('#d8332f')*np.ones_like(p);c=mixc(c,H('#8f1a22'),.6*g(u,42));c=mixc(c,H('#8f1a22'),.6*g(p[...,1],42));return mixc(c,H('#ffe9d0'),.75*np.maximum(ss(.93,.98,np.sin(u*42+1.9)),ss(.93,.98,np.sin(p[...,1]*42+1.9))))
    G.append((shirt,plaid,lambda p:.012*N(p*A(1,1.7,1),9)))
    G.append((smin(.01,tor((.425,.895,.02),.105,.03,rot(0,0,.62)),tor((-.495,1.17,.062),.105,.03,rot(.1,0,1.05))),plaid))
    # qollar və əllər
    def hand(c,up,s):
        c=A(*c);up=A(*up);side=A(s*1.,.0,.15) if abs(up[1])>.6 else A(0,0,1);f=[ell(tuple(c),(.066,.078,.05))]
        for i in range(4):b=c+side*(-.045+.03*i)+up*.045;t=b+up*(.088-.014*abs(i-1.4))+side*(-.014+.011*i)+A(0,0,.012);f.append(cone(tuple(b),tuple(t),.021,.0185))
        b=c-side*.05;f.append(cone(tuple(b),tuple(b-side*.045+up*.045+A(0,0,.02)),.024,.02));return smin(.018,*f)
    armL=chain([(.41,.92,.02),(.485,.74,.07),(.515,.61,.13)],[.076,.07,.054]);armR=chain([(-.48,1.15,.06),(-.63,1.27,.12),(-.7,1.44,.16)],[.076,.07,.054])
    G.append((smin(.05,armL,hand((.522,.565,.145),(.05,-1,.18),-1)),skin));G.append((smin(.05,armR,hand((-.72,1.51,.17),(-.18,1,.05),1)),skin))
    # kombinezon
    pel=smin(.09,ell((0,.66,.02),(.285,.2,.255)),mir(cone((.13,.58,.0),(.155,.24,.005),.152,.128)));bib=inter(off(tor0,.03),lambda p:np.maximum(np.maximum(np.abs(p[...,0])-.165,p[...,1]-1.075),-p[...,2]),.02);wst=inter(off(tor0,.022),half((0,1,0),.83+.0),.02)
    st=lambda s:inter(off(smin(.1,tor0,cone((0,1.1,0),(0,1.16,0),.2,.17)),.034),lambda p:np.maximum(np.abs((p[...,0]*s-.135)-.04*np.sign(p[...,2])*(p[...,1]-1.05))-.036,1.03-p[...,1]),.01)
    den=smin(.012,smin(.03,pel,wst),bib,st(1),st(-1));pk=inter(off(tor0,.045),lambda p:np.maximum(np.maximum(np.abs(p[...,0])-.095,np.abs(p[...,1]-.925)-.07),-p[...,2]),.015);den=smin(.006,den,pk)
    def denim(p):
        c=mixc(H('#2f5fae')*np.ones_like(p),H('#6d9ade'),.38+.28*np.sin((p[...,0]+p[...,1])*210)*.5+.55*N.fbm(p,7,3));x=np.abs(p[...,0]);f=p[...,2]>0;s=np.zeros(p.shape[:-1]);dash=np.sin(p[...,1]*150+p[...,0]*150)>-.2
        s=np.maximum(s,(np.abs(x-.148)<.005)*(p[...,1]>.84)*(p[...,1]<1.07)*f);s=np.maximum(s,(np.abs(p[...,1]-1.057)<.005)*(x<.15)*f);s=np.maximum(s,(np.abs(x-.083)<.0045)*(p[...,1]>.86)*(p[...,1]<.99)*f);s=np.maximum(s,(np.abs(p[...,1]-.978)<.0045)*(x<.088)*f);s=np.maximum(s,(np.abs(p[...,1]-.868)<.0045)*(x<.088)*f);return mixc(c,H('#ffcf6b'),.9*s*dash)
    G.append((den,denim,lambda p:.013*N(p*A(.7,1.6,.7),8)*ss(.85,.5,p[...,1])))
    G.append((mir(smin(.01,tor((.155,.235,.005),.125,.028))),lambda p:H('#9dc0ee')*(1+.15*np.sin((p[...,0]+p[...,1])*200))[...,None]))
    G.append((mir(ell((.13,1.04,.238),(.03,.03,.014))),'#f6b92e'))
    bt=mir(smin(.05,cone((.158,.2,0),(.16,.1,.0),.108,.105),ell((.165,.075,.085),(.115,.085,.165))));bt=inter(bt,half((0,-1,0),-.035),.01);G.append((bt,lambda p:mixc(H('#7a4320')*np.ones_like(p),H('#a9662f'),.45+.9*N(p,9))));sole=mir(inter(smin(.05,ell((.165,.05,.08),(.127,.09,.178)),cone((.16,.05,0),(.16,.06,-.02),.112,.112)),lambda p:np.abs(p[...,1]-.025)-.025,.008));G.append((sole,'#3a2416'))
    return G,(-.98,-.02,-.84),(.88,2.48,.88)
