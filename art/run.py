# run.py ad... : model -> /tmp/art/m/ad.npz
import sys,time,numpy as np,pickle;from sdf import build
def reg(n):
    import people
    if n in people.ALL:return people.ALL[n]()
    import animals;return animals.ALL[n]()
if __name__=='__main__':
    import os;os.makedirs('/tmp/art/m',exist_ok=True)
    for n in sys.argv[1:]:
        t=time.time();M=reg(n);v,f,c,k=build(M['g'],M['lo'],M['hi'],M['res']);np.savez(f'/tmp/art/m/{n}.npz',v=v,f=f,c=c,k=k);print(n,len(v),round(time.time()-t),flush=True)
