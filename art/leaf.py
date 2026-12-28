# yarpaq, şam, ot, buğda, lavanda, qarğıdalı kartları (şəffaf fonlu webp)
import numpy as np,math,random;from PIL import Image,ImageDraw,ImageFilter
R=random.Random(2);O='/home/user/ravin-ferma/game/www/art/'
def leaf(d,x,y,L,a,c1,c2,wd=.42):
    n=16;P=[];Q=[]
    for i in range(n+1):t=i/n;w=math.sin(math.pi*t**.8)*L*wd*.5;P.append((t*L,w));Q.append((t*L,-w))
    r=lambda p:(x+p[0]*math.cos(a)-p[1]*math.sin(a),y+p[0]*math.sin(a)+p[1]*math.cos(a));m=[(i/n*L,0) for i in range(n+1)];d.polygon([r(p) for p in P+Q[::-1]],fill=c1);d.polygon([r(p) for p in P+m[::-1]],fill=c2);d.line([r(p) for p in m],fill=tuple(int(min(255,v*.85+45)) for v in c2[:3])+(255,),width=max(2,int(L*.022)))
def shade(c,k):return tuple(int(min(255,v*k)) for v in c)+(255,)
def save(im,n,sz,white=0):
    a=np.array(im).astype(np.float32);al=a[...,3:]/255;m=al[...,0]>.5;avg=a[m][:,:3].mean(0);b=Image.fromarray(a.astype(np.uint8)).resize((sz,sz),Image.LANCZOS);a=np.array(b).astype(np.float32);
    # şəffaf yerlərə yaxın rəng yayılır ki, kənarlar tünd olmasın
    rgb=a[...,:3];w=(a[...,3:]>128).astype(np.float32);acc=rgb*w;ww=w.copy()
    for s in(2,4,8,16,32):
        from scipy.ndimage import uniform_filter;q=uniform_filter(acc,(s*2+1,s*2+1,0));z=uniform_filter(ww,(s*2+1,s*2+1,0));f=(ww<.5)&(z>.001);rgb=np.where(f,q/np.maximum(z,1e-4),rgb);acc=np.where(f,rgb,acc);ww=np.where(f,1,ww)
    rgb=np.where(ww<.5,avg,rgb);a=np.concatenate([rgb,a[...,3:]],-1)
    if white:a[:24,:24]=255
    Image.fromarray(np.clip(a,0,255).astype(np.uint8),'RGBA').save(O+n+'.webp',quality=90,method=6,exact=True)
S=2048;im=Image.new('RGBA',(S,S),(70,140,40,0));d=ImageDraw.Draw(im);N=175
for i in range(N):
    q=i/N;r=(1-q)**.8*S*.35*R.uniform(.5,1.12);a=R.random()*6.283;x=S/2+r*math.cos(a);y=S/2+r*math.sin(a);k=.62+.5*q+R.uniform(-.06,.1);g=R.choice(((128,204,60),(108,188,52),(154,220,72)));leaf(d,x,y,S*R.uniform(.12,.17),a+R.uniform(-.8,.8),shade(g,k*.86),shade(g,k))
save(im,'leaf',512,1)
im=Image.new('RGBA',(S,S),(40,110,60,0));d=ImageDraw.Draw(im)
def twig(x,y,a,L,w0,k):
    n=int(L/16)
    for i in range(n):
        t=i/n;X=x+math.cos(a)*L*t;Y=y+math.sin(a)*L*t
        for s in(-1,1):
            b=a+s*R.uniform(.55,.95);l=w0*(1-t*.75)*R.uniform(.75,1.1);g=R.choice(((58,142,78),(74,160,88),(46,124,68)));d.line([(X,Y),(X+math.cos(b)*l,Y+math.sin(b)*l)],fill=shade(g,k*(.85+.4*t)),width=11)
    d.line([(x,y),(x+math.cos(a)*L,y+math.sin(a)*L)],fill=(92,72,48,255),width=9)
for s,k in((0,.7),(1,1)):
    for i in range(9):
        t=i/9;Y=S*(.04+.72*t)
        for q in(-1,1):twig(S/2,Y,math.pi/2-q*(.95-.35*t),S*(.44-.22*t)*(1 if s else 1.05),S*.075,k)
    twig(S/2,S*.02,math.pi/2,S*.95,S*.08,k)
save(im,'pine',512,1)
S=1024;im=Image.new('RGBA',(S,S),(90,160,45,0));d=ImageDraw.Draw(im)
def blade(d,x,h,b,w,c0,c1,k,by=S):
    p=None
    for j in range(15):
        t=j/14;X=x+b*t*t;Y=by-h*t;W=w*(1-t**1.6)
        if p:c=tuple(int(min(255,(c0[i]+(c1[i]-c0[i])*t)*k)) for i in range(3))+(255,);d.polygon([(p[0]-p[2],p[1]),(p[0]+p[2],p[1]),(X+W,Y),(X-W,Y)],fill=c)
        p=(X,Y,W)
    return p
for i in range(48):x=S*(.12+.76*R.random());blade(d,x,S*R.uniform(.45,.95)*(1-abs(x/S-.5)*.7),(x-S/2)*R.uniform(.1,.55)+R.uniform(-60,60),S*R.uniform(.014,.024),(88,152,44),(176,226,84),R.uniform(.86,1.1))
save(im,'grass',256)
im=Image.new('RGBA',(S,S),(220,180,80,0));d=ImageDraw.Draw(im)
for i in range(17):
    x=S*(.08+.84*(i+.5)/17)+R.uniform(-18,18);h=S*R.uniform(.62,.76);b=R.uniform(-70,70);k=R.uniform(.88,1.1);p=blade(d,x,h,b,9,(176,142,56),(226,186,84),k);
    if i%2:blade(d,x,h*.6,b*3+R.uniform(-90,90),12,(170,150,60),(214,184,90),k)
    X,Y=p[0],p[1];a0=b*2/h
    for j in range(8):
        for s in(-1,1):leaf(d,X+a0*j*17+s*6,Y+14-j*20,54,-math.pi/2+s*.55+a0*.3,shade((214,158,52),k),shade((250,206,96),k),.5)
        d.line([(X+a0*j*17,Y+10-j*20),(X+a0*j*17+R.uniform(-38,38),Y-70-j*20)],fill=(240,206,120,255),width=4)
save(im,'wheat',512)
im=Image.new('RGBA',(S,S),(130,90,200,0));d=ImageDraw.Draw(im)
for i in range(34):x=S*(.2+.6*R.random());blade(d,x,S*R.uniform(.2,.42),(x-S/2)*.9+R.uniform(-60,60),12,(84,132,72),(140,184,112),R.uniform(.85,1.1))
for i in range(21):
    x=S*(.18+.64*R.random());h=S*R.uniform(.45,.72);b=(x-S/2)*.55+R.uniform(-30,30);k=R.uniform(.86,1.12);p=blade(d,x,h,b,6,(96,140,84),(130,160,110),k)
    for j in range(9):
        w=(30-abs(j-3)*3)
        for s in(-1,0,1):g=R.choice(((150,98,220),(128,78,204),(176,128,240)));d.ellipse([p[0]+s*w*.55-w*.42,p[1]-j*24-17,p[0]+s*w*.55+w*.42,p[1]-j*24+17],fill=shade(g,k*(1 if s else 1.12)))
save(im,'lav',512)
im=Image.new('RGBA',(S,S),(90,170,60,0));d=ImageDraw.Draw(im)
for q in range(1):
    x=S/2;blade(d,x,S*.9,10,20,(86,140,52),(130,190,80),1)
    for i in range(9):
        y=S*(.9-.085*i);s=1 if i%2 else -1;L=S*(.44-.022*i);P=[];Q=[]
        for j in range(18):t=j/17;X=x+s*L*t;Y=y-S*.2*math.sin(t*2.5)+S*.13*t*t;w=S*.036*math.sin(math.pi*min(1,t*.93+.07))**.7;P.append((X,Y-w));Q.append((X,Y+w))
        k=R.uniform(.88,1.12);d.polygon(P+Q[::-1],fill=shade((92,172,62),k));d.polygon(P+[((a[0]+b[0])/2,(a[1]+b[1])/2) for a,b in zip(P,Q)][::-1],fill=shade((126,206,82),k))
    for sx,y in((1,.52),(-1,.42)):
        X=x+sx*S*.055;Y=S*y
        for r_ in range(13):
            for c_ in range(5):d.ellipse([X-38+c_*17,Y-92+r_*14,X-20+c_*17,Y-76+r_*14],fill=(255,206+R.randint(-14,14),62,255))
        leaf(d,X-34,Y+110,190,-math.pi/2-.16,(104,178,70,255),(140,210,96,255),.32);leaf(d,X+34,Y+110,190,-math.pi/2+.16,(104,178,70,255),(140,210,96,255),.32)
    for i in range(12):a=-math.pi/2+(i-5.5)*.15;d.line([(x+10,S*.11),(x+10+math.cos(a)*S*.1,S*.11+math.sin(a)*S*.1)],fill=(232,200,112,255),width=9)
save(im,'corn',512)
