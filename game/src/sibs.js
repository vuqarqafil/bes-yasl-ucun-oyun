// 7.0: Aylin və Uğur: Ravinin yanında yaşayır, oynayır, kömək edir
import * as T from 'three';
import {penAt,penVia} from './farm.js';
import {HOME,HOMEIN,rnd} from './world.js';
import {A} from './audio.js';
const V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z);
export function initSibs(X){const{S,MIS,later,burst,act,pl,pos,ask,done,walk,evt,number,here,push,kids,W}=X;const[AY,UG]=kids;let follow=0,said=0;
// hasarları, darvazanı dolanaraq gediş
function go(h,x,z,sp,cb){h.look=null;const id=h.id=(h.id||0)+1;h.st=0;const step=()=>{if(h.id!==id)return;const g=X.via(x,z,h.p),w=(x<300&&penVia(h.p,g?g[0]:x,g?g[1]:z,.8))||g;h.sp=sp;h.to=V(w?w[0]:x,0,w?w[1]:z);h.cb=w?step:()=>{if(h.id===id&&cb)cb()}};step()}
const stop=h=>{h.id=(h.id||0)+1;h.to=null;h.cb=null};X.sibGo=go;
const okP=p=>{const o=p.clone();push(p,.6);return p.distanceTo(o)<.1&&!penAt(p)&&X.inF(p.x,p.z)===X.inF(here().x,here().z)};
const spot=(r0,r1)=>{const c=here();for(let i=0;i<60;i++){const a=rnd(6.283),r=rnd(r0,r1),p=V(c.x+Math.cos(a)*r,0,c.z+Math.sin(a)*r);if(okP(p))return p}return V(c.x+2,0,c.z+1.5)};
const nearBy=(h,r=30)=>{if(h.p.distanceTo(here())>r){stop(h);h.p.copy(spot(15,20))}};X.sibNear=()=>kids.forEach(h=>nearBy(h,24));
// ---------- gündəlik həyat
let was=false,bt=0;kids.forEach((h,i)=>{h.t=2+i*2;h.cd=20+i*12});
X.addTick(()=>{const dt=X.dt,ins=X.inside();if(ins!==was){was=ins;kids.forEach((h,i)=>{stop(h);h.hide=false;h.t=2+i;if(ins)h.p.set(HOMEIN.x+[-2.3,3.3][i],0,[1.5,2.7][i]);else h.p.set(HOME.x+[-2.4,2.2][i],0,HOME.z+8)})}
 for(const h of kids){h.cd-=dt;if(X.playing&&X.playing!=='tag'&&X.playing!=='team')continue;if(h.to){const x=h.p.x,z=h.p.z;push(h.p,.4);const d=Math.hypot(h.p.x-(h.lx??x),h.p.z-(h.lz??z));h.st=d<h.sp*dt*.3?(h.st||0)+dt:0;if(h.st>1.4){h.st=0;const q=h.to;h.p.lerp(q,Math.min(1,2.2/Math.max(.1,h.p.distanceTo(q))))}}h.lx=h.p.x;h.lz=h.p.z;
  if(X.playing||h.busy)continue;h.t-=dt;const D=h.p.distanceTo(here());if(h.wait>0){h.wait-=dt;h.look=here();continue}
  if(ins){if(h.t<0&&!h.to){h.t=rnd(3,7);const q=V(HOMEIN.x+rnd(-4,5),0,rnd(.4,3.6));push(q,.5);go(h,q.x,q.z,2.2)}continue}
  if(D>46){if(h.t<0){h.t=3;nearBy(h,46)}continue}
  if(follow){const r=X.rotOf(),i=kids.indexOf(h)?1:-1,q=V(here().x-Math.sin(r)*2.3+Math.cos(r)*i*1.2,0,here().z-Math.cos(r)*2.3-Math.sin(r)*i*1.2);if(D>3.4&&h.t<0){h.t=.35;push(q,.5);go(h,q.x,q.z,Math.min(12,3+D*1.1))}else if(D<=3.4&&!h.to)h.look=here();continue}
  if(h.t>0||h.to)continue;h.t=rnd(2.5,6);const M=X.mis&&X.mis.id;
  if(h.cd<0&&W.nT!==1&&!W.nT){if(h===AY&&!['pens','team','feed'].includes(M)){const n=X.pens.filter(n=>n.pen&&!n.lock&&X.state(n)===0&&V(n.st.x,0,n.st.z).distanceTo(here())<26)[0];if(n){h.cd=55;h.busy=1;go(h,n.st.x+.8,n.st.z,4.5,()=>{h.busy=0;if(X.state(n)===0&&!n.lock){X.feedBy(n,h);if(said<3&&!A.talking()){said++;A.say('help_a')}}});later(()=>h.busy=0,15000);continue}}
   if(h===UG&&M!=='sow'){const d=X.beds.find(d=>!d.lock&&X.bst(d)===1&&d.p.distanceTo(here())<26);if(d){h.cd=30;h.busy=1;go(h,d.x+1.4,d.z+3.3,4.5,()=>{h.busy=0;if(X.bst(d)===1&&!d.lock){X.waterBy(d,h);if(said<3&&!A.talking()){said++;A.say('help_u')}}});later(()=>h.busy=0,15000);continue}}}
  if(D<9&&Math.random()<.35){h.look=here();h.w=1.1;continue}const q=spot(4,9);go(h,q.x,q.z,D>14?7:3.2)}});
// ---------- toxunanda: salam və oyun seçimi
const PL=[['ball','ball'],['seek','seek'],['tag','tag'],['race','flag'],['follow','feet']];
function choose(h){const b=X.UI.panel('sib',h.n==='aylin'?'Aylin':'Uğur',`<div class="sb"><img class="rv" src="${X.thumb('sb_'+h.n,()=>X.sibDoll(h.n),300,380,'#ffeec4',.25,1.25)}"><div class="pg">${PL.map(([k,i])=>`<button data-p="${k}" class="${k==='follow'&&follow?'on':''}"><img src="img/${i}.svg"></button>`).join('')}</div></div>`);A.say([h.n,'sibplay']);b.querySelectorAll('[data-p]').forEach(e=>e.onclick=()=>{const k=e.dataset.p;A.pop();A.hush();X.UI.close();if(k==='follow'){follow=follow?0:1;if(follow){A.say('follow');kids.forEach(h=>{h.w=1.2;h.t=0;h.wait=0})}else kids.forEach(h=>h.wait=0);return}if(k==='race'){X.racePick();return}X.sideMis(()=>{MIS[k]();if(k==='ball'&&X.mis&&X.mis.go)later(()=>X.mis&&X.mis.id==='ball'&&X.mis.go(),900)})})}
X.sibTap=h=>{h.w=1.3;h.look=here();A.tone(700,0,.12,'sine',.12,1100);const M=X.mis;if(X.building||X.playing||X.cam()||pl.tw||X.crk()||W.nT||M&&M.free)return;stop(h);h.busy=0;h.wait=7;walk(h.p.x,h.p.z,1.7,()=>{if(X.cam()||X.playing)return;pl.face=h.p;h.wait=3;h.w=1.6;act('cheer',.7);burst('heart',h.p.clone().setY(2.6),9,{sp:1.8,g:-1});if(X.mis&&X.mis.id==='sib'){A.say(h.n);evt('sib',h)}else if(X.canRace())choose(h);else A.say(h.n)})};
// ---------- tapşırıqlar
Object.assign(MIS,{
sib(){kids.forEach(h=>nearBy(h,26));const l=[...kids];X.mis={id:'sib',ah:3.6,target:()=>l[0]?l[0].p:null,go(){l[0]&&X.sibTap(l[0])},on(e,h){if(e!=='sib')return;const i=l.indexOf(h);if(i<0)return;l.splice(i,1);X.idle=0;number(2-l.length);if(!l.length)later(()=>done('sib2',h.p),1300)}};ask('sib1')},
tag(){X.playing='tag';const c={aylin:0,ugur:0};let n=0,fin=0;kids.forEach(h=>{stop(h);h.run=0;h.wait=0;h.busy=0;h.hide=false;h.p.copy(spot(6,9));h.look=pos;h.w=1.5});
 const chase=(h,k=0)=>{if(h.run||c[h.n]>1||fin)return;walk(h.p.x,h.p.z,1.5,()=>{if(h.run||c[h.n]>1||fin)return;if(h.p.distanceTo(here())>3&&k<4){chase(h,k+1);return}n++;c[h.n]++;X.idle=0;number(n);burst('star',h.p.clone().setY(1.8),9,{sp:3});act('give',.4);if(c[h.n]>1){h.w=3;h.look=pos;A.say(h===AY?'tag_a':'tag_u');if(n===4){fin=1;later(()=>{X.playing=null;done('tag2',h.p)},1700)}return}
  A.say('n'+n);h.run=1;const q=spot(7,11);go(h,q.x,q.z,9.5,()=>{h.run=0;h.look=pos;h.w=1});later(()=>h.run=0,4500)})};
 const up=()=>kids.filter(h=>c[h.n]<2&&!h.run);X.mis={id:'tag',ah:3.4,target:()=>{const l=up();return l.length?l.reduce((a,b)=>a.p.distanceTo(here())<b.p.distanceTo(here())?a:b).p:null},go(){const p=X.mis.target(),h=kids.find(h=>h.p===p);h&&chase(h)},items:()=>kids.filter(h=>c[h.n]<2).map(h=>({p:h.p,r:1.3,h:1.4,act:()=>chase(h)})),off(){X.playing=null}};ask('tag')},
team(){const D=n=>Math.hypot(n.st.x-here().x,n.st.z-here().z),l=X.pens.filter(n=>n.pen&&X.state(n)===0&&!n.lock).sort((a,b)=>D(a)-D(b)).slice(0,4);if(l.length<4){MIS.pens();return}kids.forEach(h=>{nearBy(h,24);stop(h);h.busy=0;h.wait=0});X.playing='team';const me=l.slice(0,2),left=new Set(l);
 kids.forEach((h,i)=>{const n=l[2+i],run=()=>go(h,n.st.x+.6,n.st.z,5.5,()=>{if(left.has(n)&&X.state(n)===0)X.feedBy(n,h)});later(run,900);later(()=>{if(left.has(n)){h.p.set(n.st.x+.6,0,n.st.z);X.state(n)===0&&!n.lock?X.feedBy(n,h):left.delete(n)}},16000)});
 let fin=0;const chk=()=>{if(!left.size&&!fin){fin=1;later(()=>{X.playing=null;kids.forEach(h=>{h.w=2.4;h.look=here()});done('team2')},900)}};
 X.mis={id:'team',ah:4,target:()=>{const n=me.find(n=>left.has(n));return n?n.tr:null},go(){const n=me.find(n=>left.has(n));n&&X.penGo(n)},on(e,n){if(e!=='fed')return;left.delete(n);X.idle=0;number(4-left.size);if(!A.talking())A.say('n'+(4-left.size));chk()},tick:chk,off(){X.playing=null}};ask('team')}});
return X}
