# hamar modelləşdirmə: SDF hissələri -> yüksək dəqiqlikli mesh + rəng
import numpy as np
from skimage.measure import marching_cubes
from scipy.ndimage import gaussian_filter
A=lambda *v:np.array(v,np.float32)
def hexc(h):h=h.lstrip('#');c=np.array([int(h[i:i+2],16)/255 for i in(0,2,4)],np.float32);return np.where(c<.04045,c/12.92,((c+.055)/1.055)**2.4).astype(np.float32)
def rot(rx=0,ry=0,rz=0):
    c,s=np.cos,np.sin;X=np.array([[1,0,0],[0,c(rx),-s(rx)],[0,s(rx),c(rx)]]);Y=np.array([[c(ry),0,s(ry)],[0,1,0],[-s(ry),0,c(ry)]]);Z=np.array([[c(rz),-s(rz),0],[s(rz),c(rz),0],[0,0,1]]);return (Z@Y@X).astype(np.float32)
def ell(c,r,R=None):
    c=A(*c);r=A(*r)
    def f(p):
        q=p-c
        if R is not None:q=q@R
        k0=np.linalg.norm(q/r,axis=-1);k1=np.linalg.norm(q/(r*r),axis=-1);return k0*(k0-1)/np.maximum(k1,1e-6)
    return f
def cone(a,b,r1,r2):
    a=A(*a);b=A(*b);ba=b-a;L=float(ba@ba)
    def f(p):h=np.clip(((p-a)@ba)/L,0,1);return np.linalg.norm(p-a-h[...,None]*ba,axis=-1)-(r1+(r2-r1)*h)
    return f
def chain(pts,rs,k=.02):return smin(k,*[cone(pts[i],pts[i+1],rs[i],rs[i+1]) for i in range(len(pts)-1)])
def box(c,b,r=.02,R=None):
    c=A(*c);b=A(*b)-r
    def f(p):
        q=p-c
        if R is not None:q=q@R
        q=np.abs(q)-b;return np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)-r
    return f
def tor(c,R0,r,R=None,s=(1,1,1)):
    c=A(*c);s=A(*s)
    def f(p):
        q=p-c
        if R is not None:q=q@R
        q=q/s;return np.hypot(np.hypot(q[...,0],q[...,2])-R0,q[...,1])-r
    return f
def smin(k,*fs):
    def f(p):
        d=fs[0](p)
        for g in fs[1:]:
            e=g(p);h=np.maximum(k-np.abs(d-e),0)/k;d=np.minimum(d,e)-h*h*k*.25
        return d
    return f
def sub(a,b,k=.01):
    def f(p):
        d,e=a(p),-b(p);h=np.maximum(k-np.abs(d-e),0)/k;return np.maximum(d,e)+h*h*k*.25
    return f
inter=lambda a,b,k=.01:sub(a,lambda p:-b(p),k)
off=lambda a,o:(lambda p:a(p)-o)
half=lambda n,d:(lambda p:p@A(*n)-d)
def mir(f):return lambda p:f(np.concatenate([np.abs(p[...,:1]),p[...,1:]],-1))
class Noise:
    def __init__(s,seed=1,n=48):
        g=np.random.default_rng(seed).random((n,n,n)).astype(np.float32);s.g=gaussian_filter(g,.6,mode='wrap');s.g=(s.g-s.g.mean())/s.g.std()*.33;s.n=n
    def __call__(s,p,f):
        q=(p*f)%s.n;i=np.floor(q).astype(int);t=q-i;t=t*t*(3-2*t);r=0
        for a in(0,1):
            for b in(0,1):
                for c in(0,1):r=r+s.g[(i[...,0]+a)%s.n,(i[...,1]+b)%s.n,(i[...,2]+c)%s.n]*np.where(a,t[...,0],1-t[...,0])*np.where(b,t[...,1],1-t[...,1])*np.where(c,t[...,2],1-t[...,2])
        return r
    def fbm(s,p,f,o=3):return sum(s(p+7.3*k,f*2**k)*.5**k for k in range(o))
def build(groups,lo,hi,res):
    """groups: [(sdf, rəng_funksiyası|hex, relyef|None)]; yalnız səthə yaxın bloklar dəqiq hesablanır"""
    n=[int(np.ceil((hi[i]-lo[i])/res/12))*12+1 for i in range(3)];ax=[lo[i]+np.arange(n[i],dtype=np.float32)*res for i in range(3)];D=np.full(n,9,np.float32);B=12;R=B*res*.866*1.7+.03
    def ev(P):
        d=np.full(P.shape[:-1],9,np.float32)
        for g in groups:
            e=g[0](P)
            if len(g)>2 and g[2]:
                m=np.abs(e)<.06
                if m.any():e[m]+=g[2](P[m])
            h=np.maximum(.012-np.abs(d-e),0)/.012;d=np.minimum(d,e)-h*h*.003
        return d
    c=[ax[i][:-1].reshape(-1,B).mean(1) for i in range(3)];C=np.stack(np.meshgrid(*c,indexing='ij'),-1);dc=np.full(C.shape[:3],9,np.float32)
    for g in groups:dc=np.minimum(dc,g[0](C))
    for a,b,q in np.argwhere(np.ones(dc.shape,bool)):
        sl=tuple(slice(t*B,t*B+B+1) for t in(a,b,q))
        if abs(dc[a,b,q])>R:D[sl]=np.where(D[sl]==9,dc[a,b,q],D[sl])
    K=np.argwhere(np.abs(dc)<=R);u=np.arange(B+1)
    for k in range(0,len(K),64):
        kk=K[k:k+64];P=np.stack([np.stack(np.meshgrid(ax[0][a*B+u],ax[1][b*B+u],ax[2][q*B+u],indexing='ij'),-1) for a,b,q in kk]);d=ev(P)
        for (a,b,q),e in zip(kk,d):D[a*B:a*B+B+1,b*B:b*B+B+1,q*B:q*B+B+1]=e
    v,f,_,_=marching_cubes(D,0,spacing=(res,)*3);v=v.astype(np.float32)+A(*lo);ds=np.stack([g[0](v) for g in groups],-1);k=ds.argmin(-1);w=np.exp(-(ds-ds.min(-1,keepdims=True))/(res*.3));w/=w.sum(-1,keepdims=True);col=np.zeros((len(v),3),np.float32)
    for i,g in enumerate(groups):
        m=w[:,i]>.01
        if m.any():col[m]+=w[m,i:i+1]*(hexc(g[1]) if isinstance(g[1],str) else g[1](v[m]))
    a,b,q=v[f[:,0]],v[f[:,1]],v[f[:,2]]
    if np.einsum('ij,ij->i',a,np.cross(b,q)).sum()<0:f=f[:,::-1]
    return v,f,np.clip(col,0,1),k
def mixc(a,b,t):t=np.clip(t,0,1)[...,None];return a*(1-t)+b*t
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
