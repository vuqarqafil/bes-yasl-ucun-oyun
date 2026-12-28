// game qovluğunda: npx esbuild ../tools/sinaq/ders.mjs --bundle --platform=node | node
import {learn,SK,LORD} from '../../game/src/learn.js';import {LET} from '../../game/src/letters.js';
const bad={},say=new Set();let n=0;
for(const k of Object.keys(SK).filter(k=>k!=='trace'))for(let L=1;L<=5;L++){const ST={l:{},n:{}},E=learn(ST,()=>{});ST.k[k]=[L+.1,0,0];for(let i=0;i<31;i++)ST.b['l'+i]=[(i*7+L)%6,1];for(let i=1;i<=10;i++)ST.b['n'+i]=[L,1];
 for(let t=0;t<1500;t++){n++;const q=E.Q[k]();const er=m=>bad[k+L+' '+m]=(bad[k+L+' '+m]||0)+1;[].concat(q.say,q.after||[]).forEach(v=>say.add(v));if(q.seq){const z=q.items.map(o=>o.i).sort();if(new Set(z).size!==q.items.length)er('sıra');const s=q.items.slice().sort((a,b)=>a.i-b.i);if(L<4&&s.some((o,i)=>i&&o.z<=s[i-1].z))er('ölçü');continue}
  if(q.opts.filter(o=>o.ok).length!==1)er('düz cavab '+q.opts.filter(o=>o.ok).length);if(q.opts.length<2)er('az seçim');if(k!=='odd'&&new Set(q.opts.map(o=>String(o.h))).size!==q.opts.length)er('təkrar seçim');if(/undefined|NaN|null/.test(q.top+q.opts.map(o=>o.h).join()))er('undefined');if(k==='odd'){const w=q.opts.find(o=>o.ok).h;if(q.opts.filter(o=>String(o.h)===String(w)).length!==1)er('artıq tək deyil')}}}
console.log(n,'sual; səhvlər:',bad);console.log('SƏS',[...say].join(' '));
// "şagird": bəzi hərfləri bilir, qalanını hər düz cavabdan sonra 45% ehtimalla öyrənir
const ST={l:{},n:{}},E=learn(ST,()=>{}),kn=new Set(['A','R','V','İ','N'].map(c=>LET.findIndex(l=>l[0]===c)));const cnt={},T=Date.now;let clk=T();Date.now=()=>clk;
for(let d=1;d<=24;d++){clk+=864e5;let ok=0,al=0,ask=[];for(let r=0;r<12;r++){const q=E.Q[r%2?'find':'first'](),i=q.st[1],k=kn.has(i)||Math.random()<1/q.opts.length;ask.push(i);E.mark(q.st,r%2?'find':'first',k);al++;if(k)ok++;if(!kn.has(i)&&Math.random()<.3)kn.add(i);clk+=3e4}if(d%4===0)console.log('gün',d,'düz',Math.round(ok/al*100)+'%','bilir',kn.size,'sistem bilir sayır',LORD.filter(i=>E.box('l'+i)>=3).length,'səviyyə',E.lv('find'),E.lv('first'),'soruşulan',[...new Set(ask)].map(i=>LET[i][0]).join(''))}
const wk=[];for(const i of LORD)if(E.box('l'+i)>=3&&!kn.has(i))wk.push(LET[i][0]);console.log('səhvən bilir sayılan:',wk.join()||'yox');
const c={};for(let t=0;t<300;t++)E.plan().forEach(k=>c[k]=(c[k]||0)+1);console.log('dərs planı (300 dərs):',c,'uzunluq',E.plan().length);
