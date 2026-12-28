# 3.0 üçün yazılacaq yeni cümlələr: siyahi2.json və siyahi2.html (272-dən davam edir)
import sys,json,os;sys.dont_write_bytecode=True;sys.path.insert(0,os.path.dirname(__file__))
from phrases import P3,P4,SYL
P=dict(P3);P.update(P4)
for i,(w,s) in enumerate(SYL.items()):
    c=lambda x:x[0].replace('i','İ').upper()+x[1:];P[f'syl_{i}']=' … '.join(c(x) for x in s.split('-'))+f' … {c(w)}!'
pre=lambda *a:[k for k in P if any(k.startswith(x) for x in a)]
G=[('Fəsillər və qar adamı',['spring','summer','autumn','winter','flowers','flowers2','flowers3','melon','leaves','snowman','snow3','snow4']),
('Bazar və mağaza',['market','market0']+pre('buy_')+['market2','market3','shop','shop_no','shop_ok']),
('Hecalar',pre('syl_')),('Klubun yeni oyunları',['q_syl','q_name','name_ok','q_add','plus','equal','q_color','color_ok','q_puz']+pre('c_')),
('Geyimlər və dostlar',['dress','dress_new','dress_no']+pre('o_')+['friends','ball','goal','seek','found1','seek2']),
('Yarış, tülkü, xəzinə',list(P4))]
al=[k for _,l in G for k in l];assert sorted(al)==sorted(P),set(P)^set(al)
n=271;J={};h='<meta charset=utf-8><style>@page{size:A4;margin:14mm}body{font:12pt/1.55 "Liberation Sans",sans-serif;color:#111}h1{font-size:20pt;margin:0}h2{font-size:14pt;margin:14pt 0 4pt;break-after:avoid}p{margin:4pt 0}.c{columns:2;column-gap:10mm}.c div{break-inside:avoid;padding-left:11mm;text-indent:-11mm}b{display:inline-block;width:11mm;text-indent:0;color:#666}</style><h1>Ravinin ferması: yeni səslər</h1><p>Əvvəlki kimi: hər hissənin adını deyin, sonra cümlələri sıra ilə oxuyun, cümlələrin arasında 2 saniyə fasilə, nömrələri oxumayın.</p>'
for j,(t,l) in enumerate(G,13):
    h+=f'<h2>Hissə {j}. {t}</h2>'+('<p>Hər hecanı ayrı-ayrı, arada yarım saniyə susmaqla deyin, sonra sözü bütöv deyin.</p>' if t=='Hecalar' else '')+'<div class=c>';print(f'\n**Hissə {j}. {t}**\n')
    for k in l:n+=1;J[n]=[j,k,P[k]];h+=f'<div><b>{n}.</b>{P[k]}</div>';print(f'{n}. {P[k]}')
    h+='</div>'
d=os.path.dirname(os.path.abspath(__file__));json.dump(J,open(d+'/siyahi2.json','w'),ensure_ascii=False,indent=0);open('/tmp/siyahi2.html','w').write(h)
