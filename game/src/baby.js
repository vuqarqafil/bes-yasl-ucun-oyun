// 11.0: heyvan balaları: ad qoy, yedizdir, yu, oynat; böyüyüb sürüyə qoşulur
import * as T from 'three';
import {PENS,rnd} from './world.js';
import {A} from './audio.js';
const $=q=>document.getElementById(q),V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),now=()=>Date.now()/1000;
export const KIN={calf:'cow',lamb:'sheep',kid:'goat',foal:'horse',bunny:'rabbit',puppy:'dog'};
const NAMES=['star','cloud','sun','bolt','candy','flower','snow','moon','nut','wool','honey','apple'],MAX=8,CAP=2,NEED={m:['bottle','care_m'],w:['sponge','care_w'],p:['ball','care_p']};
export function initBabies(X){const{S,save,scene,MIS,later,burst,part,act,pl,pos,ask,done,evt,number,here,byK,zoo,cry,W}=X;S.bb??={};S.hd??=[];
const im=n=>`img/n_${n}.svg`,B={},penOf=k=>PENS.find(q=>q.k===KIN[k]);
// böyümüş, adlı heyvanlar
function grown(h){const q=PENS.find(p=>p.k===h.k),x=q?q.x+rnd(-1.5,2.2):6+rnd(-2,2),z=q?q.z+rnd(.6,2):12,a=X.addAnimal(h.k,x,z,2.2);a.extra=1;a.nm=h.n;if(q){a.pen=q.k;const n=X.pens.find(n=>n.k===q.k);n.ls.push(a)}tag(a);return a}
X.grown=k=>S.hd.filter(h=>h.k===k).length;
// ad nişanı: kiçik dairə
const TX={},tex=n=>TX[n]??=(()=>{const c=document.createElement('canvas');c.width=c.height=96;const x=c.getContext('2d'),t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;const i=new Image();i.onload=()=>{x.fillStyle='#7a3f12';x.beginPath();x.arc(48,48,46,0,7);x.fill();x.fillStyle='#fff6d8';x.beginPath();x.arc(48,48,40,0,7);x.fill();x.drawImage(i,18,18,60,60);t.needsUpdate=true};i.src=im(n);return t})();
function tag(a){if(a.tg)scene.remove(a.tg);a.tg=null;if(!a.nm)return;const s=new T.Sprite(new T.SpriteMaterial({map:tex(a.nm),fog:false}));s.scale.setScalar(.62);scene.add(s);a.tg=s}
const size=b=>.78+.62*b.d.g/MAX,fit=b=>b.a.g.scale.copy(b.s0).multiplyScalar(size(b));
for(const k in KIN){let a=byK(k);if(!a){const q=penOf(k);a=X.addAnimal(k,q?q.x+1:3.2,q?q.z+1.6:11.4,2);if(q){a.pen=q.k;X.pens.find(n=>n.k===q.k).ls.push(a)}}if(k!=='calf')a.extra=1;const d=S.bb[k]??={g:0,t:0,n:''};if(d.t>now()+900)d.t=now()+60;const b=B[k]={k,a,d,s0:a.g.scale.clone(),b:X.bubble(V())};a.bb=b;a.nm=d.n;tag(a);fit(b)}
S.hd.forEach(grown);
const need=b=>now()>=b.d.t,type=b=>'mwp'[(b.d.g+(b.d.o||0))%3];let cur=null;
// ---------- ad seçmək
function naming(b,cb){const used=[...Object.values(S.bb),...S.hd].map(o=>o.n);let sel=null;const p=X.UI.panel('nam','Adı nə olsun?',`<div class="nb"><img class="fc" src="${X.thumb('bb_'+b.k,()=>X.mkBaby(b.k),260,260,'#ffeec4',.5,1.15)}"><div class="ng">${NAMES.map(n=>`<button data-n="${n}" class="${used.includes(n)?'u':''}"><img src="${im(n)}"></button>`).join('')}</div><button class="yo"><svg viewBox="0 0 24 24"><path d="M4 13l5 5L20 6" fill="none" stroke="#fff" stroke-width="4.4" stroke-linecap="round" stroke-linejoin="round"/></svg></button></div>`,()=>cb(sel&&sel.ok?sel.n:null));A.say('care1');const y=p.querySelector('.yo');p.querySelectorAll('[data-n]').forEach(e=>e.onclick=()=>{A.pop();sel={n:e.dataset.n};A.say('nm_'+sel.n);p.querySelectorAll('[data-n]').forEach(q=>q.classList.toggle('on',q===e));y.classList.add('on')});y.onclick=()=>{if(!sel){A.no();A.say('care1');return}sel.ok=1;A.ding(2);X.UI.close()}}
// böyük heyvanlar kənara çəkilir ki, bala və Ravin görünsün
function clear(b){const q=X.penAt(b.a.p),L=(q?X.pens.find(n=>n.k===q.k).ls:zoo.filter(o=>o.k==='dog')).filter(o=>o!==b.a&&o!==X.mounted()&&o.p.distanceTo(b.a.p)<(q?12:4)),c=[];if(q)for(const x of[-3.4,-1.7,0,1.7,3.4])for(const z of[-.4,1])c.push(V(q.x+x,0,q.z+z));else for(let i=0;i<6;i++)c.push(V(b.a.p.x+(i%2?4:-4),0,b.a.p.z-1.5-i));const D=p=>Math.min(p.distanceTo(b.a.p),p.distanceTo(pos))+(p.z>b.a.p.z+.2?-6:0),used=[];for(const o of L){const w=c.filter(p=>!used.includes(p)).sort((x,y)=>D(y)-D(x)-0)[0];if(!w)continue;used.push(w);o.hold=1;o.look=b.a.p;const f=o.p.clone(),t0=X.clock,tk=X.addTick(()=>{const t=Math.min(1,(X.clock-t0)/.7);o.p.x=f.x+(w.x-f.x)*t;o.p.z=f.z+(w.z-f.z)*t;if(t===1)tk()})}return()=>L.forEach(o=>{o.hold=0;o.look=null})}
// ---------- qayğı: böyük düyməyə 4 toxunuş
function care(b){const a=b.a,ty=type(b),[ic,v]=NEED[ty],bt=$('care');cur=b;a.hold=1;a.st='idle';pl.face=a.p;const cf={p:a.p,d:4.9};X.camSet(cf);const freeUp=clear(b);bt.innerHTML=`<img src="img/${ic}.svg">`;bt.className='on';A.say(v);let n=0,idle=0,busy=0;
 const end=ok=>{tk();bt.className='';bt.onclick=null;a.hold=0;a.look=null;freeUp();later(()=>X.camSet(null,cf),ok?1700:0);later(()=>cur=null,ok?1800:50)};
 const tk=X.addTick(()=>{idle+=X.dt;X.idle=0;if(idle>25||X.inside())end(0)});
 bt.onclick=()=>{if(busy||n>=4)return;busy=1;setTimeout(()=>busy=0,260);idle=0;n++;number(n);bt.animate([{transform:'translateX(-50%) scale(1)'},{transform:'translateX(-50%) scale(1.2) rotate(-10deg)'},{transform:'translateX(-50%) scale(1)'}],240);const h=a.p.clone().setY(a.h*.7);
  if(ty==='m'){act('give',.5);a.eat=.8;A.munch();part('drop',h,{c:'#ffffff',v:V(0,1,0),g:5,l:.6,z:.25})}
  else if(ty==='w'){act('give',.4);A.bubble();for(let i=0;i<12;i++)part('bubble',a.p.clone().add(V(rnd(-.6,.6),rnd(.2,1.1),rnd(-.1,.6))),{v:V(rnd(-.4,.4),rnd(.5,1.2),.2),l:1.3,z:rnd(.2,.42)})}
  else{act('cheer',.5);a.j=1;A.tone(420+n*90,0,.16,'triangle',.25,800);burst('star',h,7,{sp:2.6})}
  if(n<4){A.say('n'+n);return}
  bt.className='';later(()=>{const d=b.d;d.o=(d.o||0);d.g=Math.min(MAX,d.g+1);d.t=now()+110+d.g*20;save();cry(b.k==='bunny'?'rabbit':b.k==='puppy'?'dog':b.k);a.j=1;burst('heart',a.p.clone().setY(a.h),16,{sp:2.2,g:-1,z:.6});A.win();
   const z0=a.g.scale.clone(),z1=b.s0.clone().multiplyScalar(size(b)),t0=X.clock,t2=X.addTick(()=>{const t=Math.min(1,(X.clock-t0)/.9),q=t+Math.sin(t*3.14)*.25;a.g.scale.lerpVectors(z0,z1,t).multiplyScalar(1+Math.sin(t*3.14)*.12);if(t===1){t2();fit(b);if(d.g>=MAX&&X.grown(KIN[b.k])<CAP)later(()=>up(b),500)}});
   const big=d.g>=MAX&&X.grown(KIN[b.k])<CAP;if(!big)A.say('care_ok');X.coinFly(a.p.clone().setY(1.6),1);end(1);later(()=>evt('cared',b),big?3600:900)},500)}}
// ---------- böyüdü: sürüyə qoşulur, yeni bala doğulur
function up(b){const h={k:KIN[b.k],n:b.d.n},p=b.a.p.clone();S.hd.push(h);const n=grown(h);n.p.copy(p);n.j=1;burst('spark',p.clone().setY(1.2),34,{sp:4,up:3,z:.45});A.say('care_big');for(let i=0;i<3;i++)later(()=>X.firework(p.clone().add(V(rnd(-5,5),8,-6))),i*400);b.d.g=0;b.d.t=now()+45;b.d.o=(b.d.o||0)+1;b.d.n='';b.a.nm='';tag(b.a);save();b.a.g.visible=false;b.a.p.add(V(1.2,0,.6));fit(b);b.a.born=X.clock+3.2;later(()=>{b.a.born=0;b.a.j=1;burst('heart',b.a.p.clone().setY(1),10,{sp:1.8,g:-1});if(!A.talking())A.say('care_new')},3200)}
X.bbTap=a=>{const b=a.bb;if(a.nm&&!b){a.j=1;cry(a.k);if(!A.talking())A.say('nm_'+a.nm);return false}if(!b)return false;if(cur||a.born||X.cam()||pl.tw||X.crk()||X.building||W.nT||X.playing||$('foods').className||X.mis&&X.mis.free)return false;X.idle=0;if(!need(b)&&b.d.n){a.j=1;cry(b.k==='bunny'?'rabbit':b.k==='puppy'?'dog':b.k);burst('heart',a.p.clone().setY(a.h),4,{sp:1.2,g:-.6});if(!A.talking())A.say(['nm_'+b.d.n,'care_no']);return true}
 a.hold=1;const g=()=>X.beside(a,.8,()=>{if(cur||X.cam()){a.hold=0;return}if(!b.d.n){naming(b,n=>{a.hold=0;if(!n)return;b.d.n=a.nm=n;tag(a);save();a.j=1;burst('heart',a.p.clone().setY(1.2),10,{sp:2,g:-1});if(need(b))later(()=>care(b),500);else evt('cared',b)});return}care(b)});X.riding()?X.offDo(g):g();later(()=>{if(cur!==b&&!pl.to)a.hold=0},9000);return true};
let sl=0;X.addTick(()=>{sl-=X.dt;const h=here(),vis=!X.inside()&&W.night<.5&&!X.building;for(const k in B){const b=B[k],a=b.a,s=b.b.s;if(a.born)a.g.visible=false;const near=Math.hypot(a.p.x-h.x,a.p.z-h.z);s.visible=vis&&!X.cam()&&!a.born&&near<34&&(need(b)||!b.d.n);if(s.visible){s.position.set(a.p.x,a.h*size(b)+1.05+Math.abs(Math.sin(X.clock*3+a.ph*.1))*.15,a.p.z);s.scale.setScalar(1.15);b.b.draw('need','img/'+(b.d.n?NEED[type(b)][0]:'n_star')+'.svg',0)}}
 for(const a of zoo)if(a.tg){a.tg.visible=a.g.visible&&vis&&!X.cam()&&Math.hypot(a.p.x-h.x,a.p.z-h.z)<16&&!(a.bb&&a.bb.b.s.visible);if(a.tg.visible)a.tg.position.set(a.p.x,a.p.y+a.h*(a.bb?size(a.bb):1)+.55,a.p.z)}});
MIS.care=()=>{const l=Object.values(B).filter(b=>(need(b)||!b.d.n)&&!b.a.born).sort((a,b)=>a.a.p.distanceTo(here())-b.a.p.distanceTo(here()));if(!l.length){MIS.pens();return}const b=l[0];X.mis={id:'care',ah:2.6,target:()=>cur?null:b.a.p,go(){X.bbTap(b.a)},on(e,o){if(e==='cared'&&o===b)later(()=>done(null,b.a.p),700)}};ask('care')};
X.babies=B;X.bbNeed=need;return X}
