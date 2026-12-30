# 6.0 üçün yazılacaq cümlələr: siyahi3.json və ses-siyahisi-13.1.pdf üçün html (372-dən)
import sys,json,os;sys.dont_write_bytecode=True;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from phrases import P5,P6,P7,P8,P9,P10,P11,P12,P13,P14
P={**P5,**P6,**P7,**P8,**P9,**P10,**P11,**P12,**P13,**P14}
G=[('Damlar, əkin və anbar',[k for k in P5 if k[:2]!='g_' and k[:4]!='buy_']),('Məhsulların adları',[k for k in P5 if k[:2]=='g_']),('Bazarda yeni alıcılar',[k for k in P5 if k[:4]=='buy_']),('Aylin və Uğur',list(P6)),('Fermanı qururuq',list(P7)),('Sifarişlər',list(P8)),('Mətbəx',[k for k in P9 if k[:2]!='g_' and k[:4]!='buy_']),('Yeməklər',[k for k in P9 if k[:2]=='g_' or k[:4]=='buy_']),('Heyvan balaları',list(P10)),('Bayramlar',list(P11)),('Məktəbə hazırlıq',list(P12)),('Xəritə',list(P13)),('Yeni dərslər',list(P14))]
n=371;J={};h='<meta charset=utf-8><style>@page{size:A4;margin:16mm}body{font:13pt/1.7 "Liberation Sans",sans-serif;color:#111}h1{font-size:20pt;margin:0}h2{font-size:15pt;margin:16pt 0 4pt}p{margin:4pt 0}.c div{padding-left:13mm;text-indent:-13mm}b{display:inline-block;width:13mm;text-indent:0;color:#666}</style><h1>Ravinin ferması: yeni səslər (6.0–13.1)</h1><p>Hissənin adını deyin, cümlələri sıra ilə oxuyun, aralarında 2 saniyə susun. Nömrələri oxumayın.</p>'
for j,(t,l) in enumerate(G,19):
    h+=f'<h2>Hissə {j}. {t}</h2><div class=c>'
    for k in l:n+=1;J[n]=[j,k,P[k]];h+=f'<div><b>{n}.</b>{P[k]}</div>'
    h+='</div>'
assert len(J)==len(P);d=os.path.dirname(os.path.abspath(__file__));json.dump(J,open(d+'/siyahi3.json','w'),ensure_ascii=False,indent=0);open(sys.argv[1],'w').write(h);print([(j,min(k for k in J if J[k][0]==j),max(k for k in J if J[k][0]==j)) for j in range(19,32)])
