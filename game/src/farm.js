// 6.0: damlar (yemlə → gözlə → yığ), əkin sahələri, limitsiz anbar
import * as T from 'three';
import * as m from './models.js';
import * as AS from './assets.js';
import {PENS,BEDS,WALLS,BLOCKS,POND,BARN,obs,rnd} from './world.js';
import {GOODS} from './fun.js';
import {el} from './club.js';
import {A} from './audio.js';
const $=q=>document.getElementById(q),V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),now=()=>Date.now()/1000;
// ---------- yol tapma: hasarı dolan, dama qapıdan gir
export const penAt=p=>PENS.find(q=>Math.abs(p.x-q.x)<q.hw&&Math.abs(p.z-q.z)<q.hd)||null;
const cut=(a,b,r,g)=>{let t0=0,t1=1;const dx=b.x-a.x,dz=b.z-a.z;for(const[p,q]of[[-dx,a.x-(r[0]-g)],[dx,r[2]+g-a.x],[-dz,a.z-(r[1]-g)],[dz,r[3]+g-a.z]]){if(Math.abs(p)<1e-6){if(q<0)return false;continue}const t=q/p;if(p<0)t0=Math.max(t0,t);else t1=Math.min(t1,t);if(t0>t1)return false}return t1>0&&t0<1};
export const crossPen=(a,b)=>BLOCKS.some(r=>cut(a,b,r,.15));
export function penVia(h,x,z,r,noIn){let t={x,z};const a=penAt(h),b=noIn?null:penAt(t);let way=null;
 if(a&&a!==b){const f=a.z+a.hd;return Math.abs(h.x-a.x)<.6&&h.z>f-1.6?[a.x,f+1.3,.35]:[a.x,f-.9,.35]}
 if(b&&a!==b){const f=b.z+b.hd;if(Math.abs(h.x-b.x)<.7&&h.z>f&&h.z<f+2.1)return[b.x,f-1.1,.35];t={x:b.x,z:f+1.3};way=[t.x,t.z,.4]}
 if(a)return null;
 for(const q of BLOCKS)if(cut(h,t,q,.15)){let bs=null,bc=1e9;for(const cx of[q[0]-r,q[2]+r])for(const cz of[q[1]-r,q[3]+r]){const c={x:cx,z:cz},d=Math.hypot(cx-h.x,cz-h.z);if(d<.75)continue;const k=d+Math.hypot(cx-t.x,cz-t.z)+(BLOCKS.some(w=>cut(h,c,w,.05))?500:0)+(cut(c,t,q,.05)?20:0);if(k<bc){bc=k;bs=c}}if(bs&&bc<500)return[bs.x,bs.z,.55];break}
 return way}
export function pushWall(p,r){for(const[x0,z0,x1,z1]of WALLS){const cx=Math.max(x0,Math.min(x1,p.x)),cz=Math.max(z0,Math.min(z1,p.z)),dx=p.x-cx,dz=p.z-cz,d=Math.hypot(dx,dz),R=r+.12;if(d<R&&d>1e-4){p.x=cx+dx/d*R;p.z=cz+dz/d*R}}}
// ---------- heyvanlar və əkinlər: [məhsul, say, saniyə]
const PD={chicken:['egg',4,60],duck:['egg',3,80],cow:['milk',3,120],sheep:['wool',3,150],goat:['cheese',2,170],horse:['coin',3,140],rabbit:['wool',2,90],goose:['feather',3,90],turkey:['egg',3,100],peacock:['feather',3,110],donkey:['coin',3,120],camel:['wool',3,170],buffalo:['milk',4,200]};
const CROP={wheat:60,carrot:90,cabbage:120,tomato:150,corn:200,pumpkin:260};
export const SHOW=['egg','milk','wool','cheese','feather','honey','fish','apple','wheat','carrot','cabbage','tomato','corn','pumpkin','bread','pie','omlet','salad','soup','popcorn','butter','yogurt','ice'];
export function initFarm(X){const{S,save,scene,MIS,later,burst,part,act,pl,ask,done,walk,evt,number,here,foodTex,fly,byK,cry,zoo,FOOD,W,P,scr}=X;
S.pn??={};S.fd??=BEDS.map(()=>null);while(S.fd.length<BEDS.length)S.fd.push(null);for(const o of[...Object.values(S.pn),...S.fd])if(o&&o.t>now()+5)o.t=now();
const put=(n,x,z,ry=0,y=0)=>{const e=m.asset(n);e.position.set(x,y,z);e.rotation.y=ry;scene.add(e);return e},pic=g=>g==='pumpkin'?X.goodPic(g):`img/${g}.svg`;
// ---------- anbar
const cnt=g=>S.bag[g]||0,total=()=>SHOW.reduce((a,g)=>a+cnt(g),0);
X.store=(g,n)=>{S.bag[g]=cnt(g)+n;save()};
function toBarn(p,g,n){if(g==='coin'){X.coinFly(p.clone().setY(1.6),n);return}X.store(g,n);for(let i=0;i<n;i++)later(()=>{const q=scr(p.clone().setY(1.2)),e=el('img','gfly');e.src=pic(g);e.style.left=q.x+'px';e.style.top=q.y+'px';document.body.append(e);const t=$('barn').getBoundingClientRect();e.animate([{transform:'translate(-50%,-50%) scale(.3)'},{transform:'translate(-50%,-140%) scale(1.3)',offset:.35},{transform:`translate(${t.left+t.width/2-q.x}px,${t.top+t.height/2-q.y}px) translate(-50%,-50%) scale(.55)`}],{duration:900,easing:'ease-in-out'}).onfinish=()=>{e.remove();A.pop();$('barn').animate([{transform:'scale(1)'},{transform:'scale(1.22)'},{transform:'scale(1)'}],220)}},i*170)}
X.toBarn=toBarn;
function openStore(){A.init();const has=total()>0;const b=X.UI.panel('str','Anbar',`<div class="gg">${SHOW.map(g=>`<button data-g="${g}" class="${cnt(g)?'':'z'}"><img src="${pic(g)}"><b>${cnt(g)}</b></button>`).join('')}</div>${has?`<div class="sf"><button class="sl"><i class="gold"></i>Bazarda sat</button></div>`:''}`,()=>evt('store'));A.say(has?'store2':'store3');b.querySelectorAll('[data-g]').forEach(e=>e.onclick=()=>{const g=e.dataset.g,n=cnt(g);A.pop();e.animate([{transform:'scale(1)'},{transform:'scale(1.12)'},{transform:'scale(1)'}],240);A.say(n>0&&n<=20?['n'+n,'g_'+g]:'g_'+g)});const s=b.querySelector('.sl');if(s)s.onclick=()=>{A.hush();X.UI.close();later(X.sellNow,60)}}
X.openStore=openStore;$('barn').onclick=()=>{if(X.started()&&!busy()){A.pop();openStore()}};
const BP=Object.assign(V(BARN.x+1,0,BARN.z+6.1),{h:9.6,rg:1});const goBarn=()=>walk(BP.x,BP.z,.7,()=>{pl.face=V(BARN.x,0,BARN.z);if(X.mis&&X.mis.load&&X.mis.load())return;openStore()});
put('silo',BARN.x+7.2,BARN.z+2.6,.3);
// ---------- nişan köpükləri
const IM={},img=u=>IM[u]??=(()=>{const i=new Image();i.src=u;return i})();
function bubble(p){const c=document.createElement('canvas');c.width=c.height=128;const x=c.getContext('2d'),t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;const s=new T.Sprite(new T.SpriteMaterial({map:t,depthTest:false,transparent:true,fog:false}));s.renderOrder=6;s.position.copy(p);scene.add(s);let key='';
 return{s,p,draw(kind,u,f=0){const q=u?img(u):null,ok=!q||q.complete,k=kind+u+Math.round(f*24)+ok;if(k===key)return;key=k;x.clearRect(0,0,128,128);const col={need:'#ffffff',wait:'#e9e2d2',ripe:'#ffe27a'}[kind];x.fillStyle='#7a3f12';x.beginPath();x.arc(64,60,58,0,7);x.fill();x.beginPath();x.moveTo(48,108);x.lineTo(80,108);x.lineTo(64,127);x.fill();x.fillStyle=col;x.beginPath();x.arc(64,60,52,0,7);x.fill();if(kind==='wait'){x.fillStyle='#7ed957';x.beginPath();x.moveTo(64,60);x.arc(64,60,52,-1.571,-1.571+6.283*f);x.fill();x.fillStyle=col;x.beginPath();x.arc(64,60,40,0,7);x.fill()}if(q&&ok&&q.naturalWidth){x.globalAlpha=kind==='wait'?.55:1;const z=kind==='wait'?56:76;x.drawImage(q,64-z/2,60-z/2,z,z);x.globalAlpha=1}else if(u==='')0;t.needsUpdate=true}}}
IM['drop']=(()=>{const c=document.createElement('canvas');c.width=c.height=64;const x=c.getContext('2d');x.fillStyle='#3fa9ff';x.beginPath();x.moveTo(32,4);x.quadraticCurveTo(62,40,32,60);x.quadraticCurveTo(2,40,32,4);x.fill();x.fillStyle='#fff9';x.beginPath();x.ellipse(24,40,5,9,.4,0,7);x.fill();c.complete=true;c.naturalWidth=64;return c})();
IM['coin']=(()=>{const c=document.createElement('canvas');c.width=c.height=64;const x=c.getContext('2d');x.fillStyle='#c97a08';x.beginPath();x.arc(32,32,30,0,7);x.fill();x.fillStyle='#ffd338';x.beginPath();x.arc(32,32,25,0,7);x.fill();x.fillStyle='#b36a05';x.font='800 34px Baloo,sans-serif';x.textAlign='center';x.textBaseline='middle';x.fillText('R',32,35);c.complete=true;c.naturalWidth=64;return c})();
// ---------- damlar
const pens=PENS.map(q=>({k:q.k,pen:q,tr:V(q.x-q.hw+1.75,0,q.z+q.hd-.75),st:V(q.x-q.hw+1.75,0,q.z+q.hd+1.05)}));
pens.push({k:'chicken',tr:V(2.7,0,-5.9),st:V(2.7,0,-4.7)},{k:'duck',tr:V(POND.x-POND.r+1.2,-.2,POND.z+.4),st:V(POND.x-POND.r-.75,0,POND.z+.4),water:1});
put('sh_dog',6.4,7.3,.5);obs.push({x:6.4,z:7.3,r:1.15});const dh=put('sh_duck',POND.x+2.2,POND.z-2.3,-.45,-.12);dh.scale.setScalar(.9);
for(const n of pens){if(!n.water)put('trough',n.tr.x,n.tr.z);n.b=bubble(n.tr.clone().setY(2.5));n.d=PD[n.k];n.ls=zoo.filter(a=>a.pen===n.k)}
const state=n=>{const o=S.pn[n.k];if(!o)return 0;return now()-o.t>=n.d[2]?2:1},frac=n=>Math.min(1,(now()-S.pn[n.k].t)/n.d[2]);
const busy=()=>!!(X.building||X.cam()||pl.tw||X.crk()||X.inside()||$('foods').className||X.mis&&X.mis.free||W.nT);
X.fed=k=>{const n=pens.find(n=>n.k===k);if(n&&state(n)===0){S.pn[k]={t:now()};save()}};
function penGo(n,quiet){if(busy()||n.lock)return false;const s=state(n);X.idle=0;if(s===1){A.pop();n.ls.forEach(a=>a.j||(a.j=.5));cry(n.k);if(!quiet&&!A.talking())A.say('pwait');return true}
 walk(n.st.x,n.st.z,.4,()=>{if(busy()||n.lock||state(n)!==s)return;n.lock=1;pl.face=n.tr;
  if(s===0){act('give',.8);const f=FOOD[n.k];for(let i=0;i<3;i++)later(()=>{const q=new T.Sprite(new T.SpriteMaterial({map:foodTex(f),depthTest:false}));q.scale.setScalar(.8);scene.add(q);fly.push({s:q,t:0,from:X.pos.clone().setY(1.4),to:()=>V(n.tr.x+(i-1)*.5,.6,n.tr.z),end(){scene.remove(q);if(n.water){A.splash();burst('drop',n.tr.clone().setY(.2),6,{sp:2,z:.25})}else A.pop()}})},i*180);
   n.ls.forEach((a,i)=>{if(a.hold||a===X.mounted())return;a.look=null;a.st='walk';a.t=5;a.to=V(n.tr.x+(i%4-1.2)*.95,0,n.tr.z-(n.water?-1:a.r+.45));a.din=X.clock+5});
   later(()=>{A.munch();cry(n.k);n.ls.forEach(a=>{burst('heart',a.p.clone().setY(a.h),4,{sp:1.4,g:-1,z:.5})})},1500);later(()=>{n.lock=0;S.pn[n.k]={t:now()};save();evt('fed',n)},1700)}
  else{act('dig',.5);A.ding();delete S.pn[n.k];const[g,q]=n.d;n.ls.slice(0,3).forEach(a=>{a.j=1;burst('star',a.p.clone().setY(a.h),5,{sp:2})});cry(n.k);const qq=q+(X.grown?X.grown(n.k):0);toBarn(n.tr,g,qq);number(qq);if(!quiet)A.say(g==='coin'?'n'+qq:['n'+qq,'g_'+g]);save();later(()=>{n.lock=0;evt('got',n)},900)}});return true}
X.feedBy=(n,h)=>{if(n.lock||state(n)!==0)return;n.lock=1;h.look=n.tr;h.pose=1;const f=FOOD[n.k];for(let i=0;i<2;i++)later(()=>{const q=new T.Sprite(new T.SpriteMaterial({map:foodTex(f),depthTest:false}));q.scale.setScalar(.75);scene.add(q);fly.push({s:q,t:0,from:h.p.clone().setY(1.5),to:()=>V(n.tr.x+(i-.5)*.6,.6,n.tr.z),end(){scene.remove(q)}})},i*220);n.ls.forEach((a,i)=>{if(a.hold||a===X.mounted())return;a.look=null;a.st='walk';a.t=5;a.to=V(n.tr.x+(i%4-1.2)*.95,0,n.tr.z-a.r-.45);a.din=X.clock+5});later(()=>{cry(n.k);n.ls.forEach(a=>burst('heart',a.p.clone().setY(a.h),3,{sp:1.4,g:-1,z:.5}))},1300);later(()=>{n.lock=0;S.pn[n.k]={t:now()};save();h.w=1.2;evt('fed',n)},1600)};
X.waterBy=(d,h)=>{const f=S.fd[d.i];if(d.lock||!f||f.w)return;d.lock=1;h.look=d.p;h.pose=1.6;h.wt=1;A.splash();later(()=>{d.lock=0;if(S.fd[d.i]===f){f.w=1;f.t-=CROP[f.c]*.3;save();burst('drop',d.p.clone().setY(1),16,{sp:3,z:.25});h.w=1.2;evt('watered',d)}},1600)};
X.penTap=a=>{const n=a.pen&&pens.find(n=>n.k===a.pen);if(!n||a.k==='horse'||state(n)===1||a.st==='walk'&&a.leader===X.me||n.ls.length&&a.p.distanceTo(n.tr)>12)return false;return penGo(n)};
// ---------- əkin sahələri
const cg=t=>t==='wheat'?W.cropGeo('wheat'):t==='cabbage'?W.cropGeo('cab'):(()=>{const e=m.CROPS[t]();return[e.geometry,e.material]})(),GC={},LAY={wheat:[12,9,1],carrot:[8,5,1.35],cabbage:[6,5,1.05],tomato:[6,4,1.25],corn:[7,4,1.2],pumpkin:[4,3,1.75]},O=new T.Object3D();
const beds=BEDS.map((q,i)=>({i,x:q.x,z:q.z,p:V(q.x,0,q.z),b:bubble(V(q.x,2.7,q.z)),o:null,g:0}));
function show(d){if(d.o){scene.remove(d.o);d.o.dispose();d.o=null}const f=S.fd[d.i];if(!f)return;const[g,mt]=GC[f.c]??=cg(f.c),[nx,nz,k]=LAY[f.c],e=new T.InstancedMesh(g,mt,nx*nz);let i=0;for(let a=0;a<nx;a++)for(let b=0;b<nz;b++){O.position.set((a+.5)/nx*6.4-3.2+rnd(-.08,.08),0,(b+.5)/nz*4.6-2.3);O.rotation.set(0,rnd(6.28),0);O.scale.setScalar(k*rnd(.9,1.1));O.updateMatrix();e.setMatrixAt(i++,O.matrix)}e.castShadow=e.receiveShadow=true;e.computeBoundingSphere();e.position.set(d.x,.24,d.z);scene.add(e);d.o=e}
beds.forEach(show);
const bst=d=>{const f=S.fd[d.i];return!f?0:now()-f.t>=CROP[f.c]?3:f.w?2:1},bfr=d=>{const f=S.fd[d.i];return Math.min(1,(now()-f.t)/CROP[f.c])};let seed=null;
const closeSeed=()=>{if(seed){seed=null;$('foods').className=''}};
function bedGo(d){if(d.lock)return;if(seed){closeSeed()}if(busy())return;const s=bst(d);X.idle=0;if(s===2){A.pop();if(!A.talking())A.say('sow4');return}
 walk(d.x,d.z+3.4,.4,()=>{if(busy()||d.lock||bst(d)!==s)return;pl.face=d.p;if(s===0){seeds(d);return}d.lock=1;const f=S.fd[d.i];
  if(s===1){P.can.visible=true;A.splash();act('water',1.5,()=>{P.can.visible=false;d.lock=0;f.w=1;f.t-=CROP[f.c]*.3;save();burst('drop',d.p.clone().setY(1),16,{sp:3,z:.25});A.ding();evt('watered',d)})}
  else{act('dig',.7,()=>{const c=f.c;S.fd[d.i]=null;show(d);d.lock=0;for(let i=0;i<3;i++)burst('star',V(d.x-2+i*2,1,d.z),6,{sp:2.6});toBarn(d.p,c,6);number(6);A.say(['n6','g_'+c]);save();evt('reaped',d)});A.dig()}})}
function seeds(d){seed=d;const F=$('foods');F.innerHTML='';Object.keys(CROP).forEach(c=>{const b=el('button','',`<img src="${pic(c)}">`);b.dataset.f=c;b.onclick=()=>{if(seed!==d)return;closeSeed();d.lock=1;A.pop();A.say('g_'+c);act('dig',1);A.dig();for(let i=0;i<4;i++)later(()=>burst('dust',V(d.x-2.4+i*1.6,.4,d.z+rnd(-1,1)),6,{sp:1.4,z:.7}),i*200);later(()=>{S.fd[d.i]={c,t:now(),w:0};save();show(d);d.g=0;d.lock=0;A.ding();if(!evt.sow)later(()=>{if(bst(d)===1&&!A.talking())A.say('sow3')},500);evt('sown',d)},1000)};F.append(b)});F.className='on six';A.say('sow2')}
// ---------- hər kadr
let slow=0;X.addTick(()=>{const dt=X.dt,h=here();slow-=dt;if(seed&&(seed.p.distanceTo(h)>7||pl.to&&seed.p.distanceTo(h)>4.2))closeSeed();
 for(const d of beds){if(d.o){const s=bst(d),t=bfr(d),k=.16+.84*t*t*(3-2*t);d.g+=(k-d.g)*Math.min(1,dt*3);d.o.scale.set(1,d.g,1);d.o.position.y=.24-.16*(1-d.g);if(s===3&&Math.random()<dt*1.6&&d.p.distanceTo(h)<26)part('spark',V(d.x+rnd(-3,3),rnd(.6,1.6),d.z+rnd(-2,2)),{c:'#ffe27a',l:.9,z:.35,v:V(0,.7,0)})}}
 for(const o of pens.concat(beds)){const v=o.b.s.visible=!X.inside()&&!X.cam()&&W.night<.5&&o.b.p.distanceTo(h)<40&&!o.lock&&seed!==o;if(!v)continue;const pn=!!o.k,s=pn?state(o):bst(o),rp=pn?s===2:s===3,wt=pn?s===1:s===2;o.b.s.visible=pn||s>0;o.b.s.position.y=o.b.p.y+(wt?0:Math.abs(Math.sin(X.clock*(rp?4:2)+o.b.p.x))*(rp?.35:.12));o.b.s.scale.setScalar(rp?1.75:wt?1.15:1.45);if(slow<0){if(pn)o.b.draw(rp?'ripe':wt?'wait':'need',rp||wt?(o.d[0]==='coin'?'coin':pic(o.d[0])):pic(FOOD[o.k]),wt?frac(o):0);else if(s)o.b.draw(rp?'ripe':wt?'wait':'need',s===1?'drop':pic(S.fd[o.i].c),wt?bfr(o):0)}}
 for(const a of zoo){if(a.din){if(X.clock>a.din-3.2&&a.st==='idle')a.eat=.5;if(X.clock>a.din){a.din=0;a.st='idle';a.t=.5}else if(a.st==='idle')a.t=1}}
 if(slow<0){slow=.4;const M=X.mis;for(const n of pens)if(n.pen){const q=n.pen,c=V(q.x,0,q.z+1),fr=c.distanceTo(h)>32;for(const a of n.ls){if(a===X.mounted()||a.hold||a.leader===X.me)continue;const i=penAt(a.p)===q;if(i){a.home.set(q.x+.7,0,q.z+1.3)}else if(fr&&a.p.distanceTo(h)>30&&!(M&&M.free)){a.p.set(q.x+rnd(-1,2),0,q.z+rnd(.6,2));a.home.set(q.x+.7,0,q.z+1.3);a.st='idle'}}
  for(let i=0;i<n.ls.length;i++)for(let j=i+1;j<n.ls.length;j++){const a=n.ls[i],b=n.ls[j],dx=b.p.x-a.p.x,dz=b.p.z-a.p.z,d=Math.hypot(dx,dz)||.1,r=(a.r+b.r)*.8;if(d<r&&!a.hold&&!b.hold&&!a.din&&a!==X.mounted()&&b!==X.mounted()){const k=(r-d)*.16;a.p.x-=dx/d*k;a.p.z-=dz/d*k;b.p.x+=dx/d*k;b.p.z+=dz/d*k;pushWall(a.p,a.r);pushWall(b.p,b.r)}}}}});
const it=X.items;X.items=l=>{it(l);for(const n of pens)l.push({p:V(n.tr.x,0,n.tr.z),r:1.5,h:1.6,act:()=>penGo(n)});for(const d of beds)l.push({p:d.p,r:2.5,h:.5,act:()=>bedGo(d)});l.push({p:V(BARN.x,0,BARN.z),r:4,h:3,act(){if(!busy())goBarn()}})};
// ---------- dam üstündəki şəkil lövhələri
const bd=new T.PlaneGeometry(.94,.86);for(const q of PENS){const t=new T.TextureLoader().load(X.thumb('pn_'+q.k,()=>m.ANIMALS[q.k]().g,200,184,'#fffaf0',.6,1.75));t.colorSpace=T.SRGBColorSpace;const e=new T.Mesh(bd,new T.MeshStandardMaterial({map:t,roughness:.8}));e.position.set(q.x,q.by,q.sz+q.bz);scene.add(e)}
// ---------- tapşırıqlar
const near=l=>l.slice().sort((a,b)=>(a.st||a.p).distanceTo(here())-(b.st||b.p).distanceTo(here()));
Object.assign(MIS,{
pens(){const rd=near(pens.filter(n=>state(n)===2)).slice(0,3),l=rd.length?rd:near(pens.filter(n=>state(n)===0)).slice(0,3);if(!l.length){MIS.sow();return}let n=0;const N=l.length;X.mis={id:'pens',ah:4,target:()=>l[0]?l[0].tr:null,go(){l[0]&&penGo(l[0])},on(e,o){if(e!==(rd.length?'got':'fed'))return;const i=l.indexOf(o);if(i<0)return;l.splice(i,1);n++;X.idle=0;number(n);if(!rd.length)A.say('n'+n);if(!l.length)later(()=>done(rd.length?'pgot':null,o.tr),rd.length?1700:1100)}};ask(rd.length?'pready':'pfeed')},
sow(){const rp=near(beds.filter(d=>bst(d)===3)).slice(0,3);if(rp.length){let n=0;X.mis={id:'sow',ah:4.2,target:()=>rp[0]?rp[0].p:null,go(){rp[0]&&bedGo(rp[0])},on(e,d){if(e!=='reaped')return;const i=rp.indexOf(d);if(i<0)return;rp.splice(i,1);n++;if(!rp.length)later(()=>done('pgot',d.p),1500)}};ask('reap');return}
 const d=near(beds.filter(d=>bst(d)<2))[0];if(!d){MIS.feed();return}let fin=0;X.mis={id:'sow',ah:4.2,target:()=>fin||seed?null:cur.p,go(){bedGo(cur)},on(e,q){if(e==='sown'){cur=q;ask('sow3')}if(e==='watered'&&!fin){fin=1;later(()=>done(null,q.p),700)}}};let cur=d;ask(bst(d)===1?'sow3':'sow')},
store(){X.mis={id:'store',target:()=>BP,go:goBarn,on(e){if(e==='store')done(null)}};ask('store')}});
Object.assign(X,{pic,bubble,penGo,bedGo,pens,beds,state,bst,total,goBarn});return X}
