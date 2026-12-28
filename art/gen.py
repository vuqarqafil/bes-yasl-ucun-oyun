import sys,importlib,time,numpy as np;from sdf import build
for n,r in(('ravin',.0085),('cow',.0095)):
    if len(sys.argv)>1 and n not in sys.argv[1:]:continue
    t=time.time();G,lo,hi=importlib.import_module(n).make();v,f,c=build(G,lo,hi,r);np.savez(f'/tmp/art/{n}.npz',v=v,f=f,c=np.clip(c,0,1));print(n,len(v),len(f),round(time.time()-t))
