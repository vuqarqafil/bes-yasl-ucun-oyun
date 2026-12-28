# bütün modelləri bir fayla yığır: www/art/a.bin + a.json, fakturalar ayrıca webp
import json,glob,os,shutil,sys
O='/home/user/ravin-ferma/game/www/art/';M={};b=b''
for f in sorted(glob.glob('/tmp/art/out/*.json')):
    n=os.path.basename(f)[:-5];m=json.load(open(f));d=open(f[:-4]+'bin','rb').read();m['o']=len(b);b+=d;M[n]=m
    if os.path.exists(f[:-4]+'webp'):shutil.copy(f[:-4]+'webp',O+n+'.webp')
for p in('p1','p2','p3','p4','p5','p6','p7'):shutil.copy('/tmp/art/out/'+p+'.webp',O+p+'.webp')
open(O+'a.bin','wb').write(b);json.dump(M,open(O+'a.json','w'),separators=(',',':'));print(len(M),len(b)//1024,'KB')
