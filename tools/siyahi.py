# Valideynin yazacağı cümlələrin nömrəli siyahısı: siyahi.json (nömrə -> ad) və siyahi.html
import sys,json,os;sys.dont_write_bytecode=True;sys.path.insert(0,os.path.dirname(__file__))
from phrases import P,LET
P=dict(P);P.pop('bed',None);P['hf_12']='Bu, I hərfidir. Işıq!';P['hq_12']='Işıq hansı hərflə başlayır?'
for i,w in enumerate('Bir İki Üç Dörd Beş Altı Yeddi Səkkiz Doqquz On'.split(),1):P[f'n{i}']=w+'!'
N='A Be Ce Çe De E Ə Fe Ge Ğe He Xe I İ Je Ke Qe Le Me Ne O Ö Pe Re Se Şe Te U Ü Ve Ye Ze'.split()
for i,n in enumerate(N):
    if i!=9 and i!=12:P[f'hf_{i}']=f'Bu, {n} hərfidir. '+P[f'hf_{i}'].split('. ')[1]
P['hf_9']='Bu, Ğe hərfidir. Dağ sözündə!'
pre=lambda *a:[k for k in P if any(k.startswith(x+'_') for x in a)]
G=[('Rəqəmlər',[f'n{i}' for i in range(1,21)]),
('Tərif və salamlaşma',['p1','p2','p3','p4','p5','p6','p7','p8','right','retry','hello','bye','exit','morning','sleep','soon','rest','tap','gift']),
('Ana və ata',['mom1','mom2','mom3','dad1','dad2']),
('Tapşırıqlar',None),
('Yumurta, əkin, şarlar, hədiyyələr, süd evi',pre('eggs','plant','bal','u','dairy','made')),
('Heyvan acıb',pre('ask')),('Heyvan yeyir',pre('yes')),('Səhv yemək',pre('no')),('Heyvanların adı',pre('name')),
('Oyun klubu',['go_club','club','club2']+pre('q')),('Hərflər',pre('hf')),('Hansı hərflə başlayır?',pre('hq'))]
u={k for _,l in G if l for k in l};G[3]=(G[3][0],[k for k in P if k not in u])
al=[k for _,l in G for k in l];assert len(al)==len(set(al))==len(P)
n=0;J={};h='<meta charset=utf-8><style>@page{size:A4;margin:14mm}body{font:12pt/1.5 "Liberation Sans",sans-serif;color:#111}h1{font-size:20pt;margin:0}h2{font-size:14pt;margin:14pt 0 4pt;break-after:avoid}p{margin:4pt 0}.c{columns:2;column-gap:10mm}.c div{break-inside:avoid;padding-left:11mm;text-indent:-11mm}b{display:inline-block;width:11mm;text-indent:0;color:#666}</style><h1>Ravinin ferması: səs siyahısı</h1><p>Hər hissəni bir səs faylı kimi yazın. Cümlələri sıra ilə oxuyun, aralarında 2 saniyə susun, nömrələri oxumayın. Səhv etsəniz, həmin cümləni təkrar deyin.</p>'
for j,(t,l) in enumerate(G,1):
    h+=f'<h2>Hissə {j}. {t}</h2><div class=c>';print(f'\n**Hissə {j}. {t}**')
    for k in l:n+=1;J[n]=[j,k,P[k]];h+=f'<div><b>{n}.</b>{P[k]}</div>';print(f'{n}. {P[k]}')
    h+='</div>'
d=os.path.dirname(os.path.abspath(__file__));json.dump(J,open(d+'/siyahi.json','w'),ensure_ascii=False,indent=0);open('/tmp/siyahi.html','w').write(h);print(n)
