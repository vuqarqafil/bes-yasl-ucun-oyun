# voice.sh TOXUM : gen bitənə qədər gözlə, qiymətləndir, zəifləri 3 dəfə təkrar et, ən yaxşısını oyuna yaz
cd /opt/tts; s=$1; while pgrep -f "gen4.p[y] $s" >/dev/null; do sleep 3; done
score(){ for i in 0 1; do v/bin/python sel.py $i/2 $1 >/dev/null 2>&1 & done; wait; python3 - <<'P'
import json
A={}
for i in(0,1):A.update(json.load(open(f'/opt/tts/score.{i}.json')))
json.dump(A,open('/opt/tts/score3.json','w'));b={}
for k,v in A.items():
    n=k.rsplit('.',1)[0]
    if v[0]>b.get(n,(-1,))[0]:b[n]=(v[0],v[1])
json.dump([k for k,v in b.items() if v[0]<.75],open('/opt/tts/weak.json','w'));print(len(b),sorted((v[0],k,v[1]) for k,v in b.items())[:9])
P
}
score $s; [ "$(cat weak.json)" = "[]" ] || { vv/bin/python gen4.py $((s+2)) $((s+5)) >/dev/null 2>&1; score $s,$((s+2)),$((s+3)),$((s+4)); }
python3 asm3.py >/dev/null; echo BITDI
