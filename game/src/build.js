// 8.0: fermanı Ravin özü qurur: al, yerə qoy, yerini dəyiş
import * as T from 'three';
import * as AS from './assets.js';
import {obs,PENS,BEDS,PLOTS,FENCE,frx,LIM,lrx,pathD,inField,rnd,GS,GW,RACE,MARKET,CLUB,DAIRY,HOME,BARN,COOP,HIVES,POND} from './world.js';
import {el} from './club.js';
import {A} from './audio.js';
const $=q=>document.getElementById(q),V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z);
// [ad, qiymət, radius, düzülüş (ardıcıl qoyulur, addım)]
const AK={tile:[1,.75,1.5],rail:[1,1,2],fence:[1,1.05,2.05],pot0:[2,.45],pot1:[2,.45],pot2:[2,.45],bush:[2,.7],bed:[3,1.1],cr0:[2,.7],cr1:[2,.7],hay:[2,1.1],barrel:[2,.55],barrow:[3,.9],tree0:[4,1],tree1:[4,1],tree2:[5,1],lamp:[4,.45],scare:[5,.7],bench:[5,1],pinw:[6,.5],garl:[6,1.8],picnic:[8,1.5],mush:[10,1.5],tent:[12,1.6],sandb:[12,1.6],slide:[15,1.9],pool:[20,2]};
const SOFT=['tile','rail','fence','garl'],FLAT={tile:.7,sandb:1.35,pool:1.6,bed:.9};
export function initBuild(X){const{S,save,scene,MIS,later,burst,part,act,pl,pos,ask,done,walk,evt,here,W,firework}=X;S.bl??=[];S.dp??={};
const mk=k=>{const g=new T.Group();if(/^tree|bush/.test(k))g.add(W.treeMesh(k==='bush'?3:+k[4]));else{const e=new T.Mesh(AS.geo(k),AS.worldMat(AS.pageOf(k)));e.castShadow=e.receiveShadow=true;g.add(e);if(k==='pinw'){const b=new T.Mesh(AS.geo('pinwb'),e.material);b.position.set(0,2.2,.1);b.castShadow=true;g.add(b);g.userData.sp=b}}return g};
const own=[];const grass=()=>W.maskCircles(own.filter(o=>FLAT[o.k]).map(o=>[o.d[1],o.d[2],FLAT[o.k]]));
function addObj(d){const k=d[0],g=mk(k);g.position.set(d[1],0,d[2]);g.rotation.y=d[3]*Math.PI/4;scene.add(g);const o={k,d,g,r:AK[k][1],ob:null};if(!SOFT.includes(k)){o.ob={x:d[1],z:d[2],r:AK[k][1]*.85};obs.push(o.ob)}own.push(o);return o}
S.bl=S.bl.filter(d=>AK[d[0]]);S.bl.forEach(addObj);if(own.length)grass();
const drop=o=>{scene.remove(o.g);if(o.ob)obs.splice(obs.indexOf(o.ob),1);own.splice(own.indexOf(o),1);S.bl.splice(S.bl.indexOf(o.d),1)};
// ---------- yer uyğundurmu
const KEEP=[[-9.3,50.6,6.2],[16.6,-1.6,2.6],[11.4,-1.2,2.6],[15.4,74.6,2.6],[-13.6,80.6,2.6],[-11.8,86.6,2.6],[14.2,87.4,2.6],[-13.5,29.2,2.4],[-17.4,79.4,1],[-15.4,88.2,1],[17.8,90,1],[0,GS.z,3.4],[GW.x,0,3.4],[RACE.x,RACE.z+2.7,1.4],[MARKET.x,MARKET.z+3,2.6],[CLUB.x+1.2,CLUB.z+5.6,2],[DAIRY.x-1.4,DAIRY.z+3.7,2],[HOME.x,HOME.z+7,2.8],[BARN.x+1,BARN.z+6.1,2.4],[COOP.x+.6,COOP.z+5.6,2.6],[COOP.x-3,COOP.z+3,2.4],[HIVES.x,HIVES.z+1.6,2.6],[POND.x-POND.r-1,POND.z+.4,1.6]].concat(PENS.map(q=>[q.x,q.z+q.hd+1.2,3]),PLOTS.map(p=>[p.x,p.z,1.9]));
function okAt(k,x,z,skip){const r=AK[k]?AK[k][1]:skip.r,soft=SOFT.includes(k);if(Math.hypot((x-LIM.x)/lrx(x),(z-LIM.z)/LIM.rz)>.96)return false;if(Math.abs(Math.hypot(x/frx(x),z/FENCE.rz)-1)*FENCE.rz<r*.5+.5)return false;if(Math.hypot(x-POND.x,z-POND.z)<POND.r+r+.4)return false;
 if(k!=='tile'&&(pathD(x,z)<1.5+(soft?.3:r*.75)||KEEP.some(q=>Math.hypot(q[0]-x,q[1]-z)<q[2]+r*.6)))return false;if(inField(x,z,soft?.3:r*.7)||Math.abs(x+24)<8.8+r*.5&&Math.abs(z-50)<7+r*.5)return false;
 for(const o of obs)if(!o.pond&&o!==skip?.ob&&!(skip?.obl||[]).includes(o)&&Math.hypot(o.x-x,o.z-z)<o.r+(soft?.35:r*.85))return false;for(const o of own)if(o!==skip&&Math.hypot(o.d[1]-x,o.d[2]-z)<(o.k===k&&soft?AK[k][2]*.8:soft&&SOFT.includes(o.k)?.5:(o.r+r)*.72))return false;return true}
// ---------- rejim
let on=0,gh=null,drag=0,built=0;const bar=$('tray'),ctl=$('bctl');
const rmat=new T.MeshBasicMaterial({color:'#4cd964',transparent:true,opacity:.55,depthWrite:false}),rg=new T.Mesh(new T.RingGeometry(.86,1,40).rotateX(-Math.PI/2),rmat);rg.visible=false;rg.renderOrder=3;scene.add(rg);
const icon=k=>X.thumb('bi_'+k,()=>mk(k),170,170,'#fff3d6',.6,1.05);
function tray(){bar.innerHTML='';for(const k in AK){const p=AK[k][0],e=el('button',S.coins<p?'low':'',`<img><span><i class="gold"></i><b>${p}</b></span>`);e.dataset.k=k;e.onclick=()=>{if(S.coins<p){A.no();A.say('shop_no');e.animate([{transform:'none'},{transform:'translateX(-1.5vmin)'},{transform:'translateX(1.5vmin)'},{transform:'none'}],240);return}A.pop();start(k,0,null);A.say('build2')};bar.append(e)}fill()}
// şəkillər hər kadrda bir dənə çəkilir ki, oyun ilişməsin
let fl=0;function fill(){const id=++fl,l=[...bar.children],go=()=>{if(id!==fl)return;const e=l.shift();if(!e)return;const h=!IC[e.dataset.k];e.firstChild.src=IC[e.dataset.k]??=icon(e.dataset.k);h?requestAnimationFrame(go):go()};go()}const IC={};
const ui=()=>{$('build').classList.toggle('act',!!on);document.body.classList.toggle('bld',!!on);document.body.classList.toggle('gho',!!gh);bar.className=on&&!gh?'on':'';ctl.className=on&&gh?'on':'';$('bok').classList.toggle('no',!!gh&&!gh.ok)};
function set(x,z){if(!gh)return;gh.x=rd(gh.k,x);gh.z=rd(gh.k,z);gh.g.position.set(gh.x,0,gh.z);gh.ok=okAt(gh.k,gh.x,gh.z,gh.from);rmat.color.set(gh.ok?'#4cd964':'#ff3b30');rg.position.set(gh.x,.07,gh.z);rg.scale.setScalar(gh.r+.25);rg.visible=true;$('bok').classList.toggle('no',!gh.ok)}
const rd=(k,v)=>{const s=SOFT.includes(k)&&k!=='tile'?.25:.1;return Math.round(v/s)*s};
const free=(k,x,z,from)=>{for(let r=0;r<14;r+=.7)for(let i=0;i<16;i++){const a=i*.3927,p=[rd(k,x+Math.sin(a)*r),rd(k,z+Math.cos(a)*r)];if(okAt(k,p[0],p[1],from))return p;if(!r)break}return[x,z]};
function start(k,rot,from,at){const h=here(),q=at||free(k,h.x,h.z-3.4,from);const g=from?from.g:mk(k);if(!from)scene.add(g);gh={k,r:AK[k]?AK[k][1]:from.r,g,rot,from,x:0,z:0,ok:0};g.rotation.y=rot*Math.PI/4;set(q[0],q[1]);ui()}
const back=()=>{if(!gh)return;if(gh.from){const o=gh.from;o.g.position.set(o.d[1],0,o.d[2]);o.g.rotation.y=o.d[3]*Math.PI/4;o.g.scale.setScalar(1)}else scene.remove(gh.g);gh=null;rg.visible=false;tray();ui()};
function ok(){if(!gh)return;if(!gh.ok){A.no();if(!A.talking())A.say('build3');return}const g=gh,o0=g.from;gh=null;rg.visible=false;let o;g.g.scale.setScalar(1);
 if(o0){o=o0;const dx=g.x-o.d[1],dz=g.z-o.d[2];o.d[1]=g.x;o.d[2]=g.z;o.d[3]=g.rot;if(o.deco){S.dp[o.deco]=[g.x,g.z,g.rot];X.decoObs(o.deco,g.x,g.z,g.rot*Math.PI/4)}else if(o.ob){o.ob.x+=dx;o.ob.z+=dz}}
 else{scene.remove(g.g);X.coins(-AK[g.k][0]);const d=[g.k,+g.x.toFixed(2),+g.z.toFixed(2),g.rot];S.bl.push(d);o=addObj(d)}
 save();grass();built++;const p=V(g.x,.4,g.z);A.dig();burst('dust',p,12,{sp:2.6,z:.8});burst('star',p.clone().setY(1.2),9,{sp:3,up:3});pop(o.g);evt('built',o);
 const st=!o0&&AK[g.k][2];if(!o0&&st&&S.coins>=AK[g.k][0]){const a=g.rot*Math.PI/4,q=[g.x+Math.cos(a)*st,g.z-Math.sin(a)*st];if(okAt(g.k,q[0],q[1]))return start(g.k,g.rot,null,q);const q2=[g.x-Math.cos(a)*st,g.z+Math.sin(a)*st];if(okAt(g.k,q2[0],q2[1]))return start(g.k,g.rot,null,q2)}
 if(!A.talking()&&!(X.mis&&X.mis.id==='build'))A.say('build4');tray();ui()}
const pop=g=>{const t0=X.clock,tk=X.addTick(()=>{const t=Math.min(1,(X.clock-t0)/.7);if(gh&&gh.g===g){tk();return}g.scale.setScalar(Math.max(.01,1-Math.pow(1-t,3)*Math.cos(t*9)));if(t===1)tk()})};
function open(){if(on){close();return}if(!X.started()||!X.canRace()||X.riding()||X.playing||$('foods').className){A.no();return}on=X.building=1;pl.to=null;pl.cb=null;act('cheer',.7);A.ding();tray();ui();A.say('build1')}
function close(){if(!on)return;back();on=X.building=0;ui();A.pop();if(X.mis&&X.mis.id==='build')X.mis.again()}
X.closeBuild=()=>on?(gh?back():close(),true):false;
$('build').onclick=()=>open();$('bok').onclick=ok;$('bx').onclick=()=>{if(!gh)return;A.pop();back()};
$('brot').onclick=()=>{if(!gh)return;gh.rot=(gh.rot+1)%8;gh.g.rotation.y=gh.rot*Math.PI/4;A.tone(520,0,.09,'triangle',.18,760);set(gh.x,gh.z)};
$('bdel').onclick=()=>{if(!gh||!gh.from||gh.from.deco)return;const o=gh.from,p=V(o.d[1],1,o.d[2]);gh=null;rg.visible=false;drop(o);save();grass();burst('dust',p,14,{sp:3,z:1});X.coinFly(p,AK[o.k][0]);tray();ui()};
// dükandan alınmış böyük bəzəklər də yerini dəyişir
const decos=()=>Object.entries(X.placed).filter(([k])=>k!=='airb').map(([k,p])=>({k,deco:k,g:p.g,r:p.d[6]||1.6,ob:null,obl:p.ob,d:[k,p.g.position.x,p.g.position.z,Math.round(p.g.rotation.y/Math.PI*4+8)%8]}));
X.bldDown=e=>{if(!on)return false;X.idle=0;const p=X.ground(e);if(!p)return true;if(gh){drag=1;const d=Math.hypot(p.x-gh.x,p.z-gh.z);if(d<gh.r+1.2){gh.ox=gh.x-p.x;gh.oz=gh.z-p.z}else{gh.ox=gh.oz=0;set(p.x,p.z);A.pop()}return true}
 let b=null,bd=1e9;for(const o of own.concat(decos())){const s=X.scr(V(o.d[1],.6,o.d[2])),q=Math.min(Math.hypot(p.x-o.d[1],p.z-o.d[2])/(o.r+.5),Math.hypot(s.x-e.clientX,s.y-e.clientY)/(innerHeight*.07));if(q<1&&q<bd){bd=q;b=o}}
 if(b){A.pop();const o=b;gh={k:b.k,r:b.r,g:b.g,rot:b.d[3],from:o,x:0,z:0,ok:0};set(b.d[1],b.d[2]);$('bdel').style.display=b.deco?'none':'';A.say('build5');ui();return true}return false};
X.bldMove=e=>{if(!on||!gh||!drag)return on&&gh;const p=X.ground(e);if(p)set(p.x+gh.ox,p.z+gh.oz);return true};X.bldUp=()=>{drag=0};
// ---------- hər kadr, oyuncaqların istifadəsi
X.addTick(()=>{const h=here();for(const o of own){const d=Math.hypot(o.d[1]-h.x,o.d[2]-h.z);o.g.visible=d<75;if(o.g.userData.sp)o.g.userData.sp.rotation.z-=X.dt*(1.6+W.rainy*3)}if(on){X.idle=0;$('bdel').style.display=gh&&gh.from&&!gh.from.deco?'':'none';if(gh){gh.g.scale.setScalar(1+Math.sin(X.clock*6)*.035);if(!drag&&!pl.to&&Math.hypot(gh.x-h.x,gh.z-h.z)>8)X.goTo(gh.x,gh.z,5)}}});
const joy=q=>{X.kids.forEach(k=>{if(k.p.distanceTo(q)<16){k.w=1.6;k.look=here()}})};
const tw=(a,b,d,h,r,end,sit)=>{pl.tw={t:0,d,a,b,h,ra:pl.rot,rb:r,sa:1,sb:1,sit,end(){pl.rot=r;end()}}};
function use(o){if(on||pl.tw)return;const q=V(o.d[1],0,o.d[2]),a=o.d[3]*Math.PI/4,L=(x,y,z)=>V(q.x+Math.cos(a)*x+Math.sin(a)*z,y,q.z-Math.sin(a)*x+Math.cos(a)*z),P=X.P,legs=()=>P.legs.forEach(l=>l.rotation.set(0,0,0)),out=p=>{pos.set(p.x,0,p.z);legs();act('cheer',1);joy(q)};
 if(o.k==='slide'){const s=L(0,0,-2.6);walk(s.x,s.z,.7,()=>{if(pl.tw)return;const top=L(0,1.8,-.6);A.tone(300,0,.6,'sine',.12,700);tw(P.g.position.clone(),top,1.1,.7,a,()=>{legs();A.tone(1100,0,.7,'sine',.14,320);const e=L(0,.25,2.2);tw(top,e,.75,-.25,a,()=>{burst('star',e.clone().setY(1),12,{sp:3.4});A.ding();const g=L(0,0,3.3);tw(e,g,.35,.4,a,()=>out(g))},1)})});return}
 if(o.k==='pool'){const s=L(0,0,2.6);walk(s.x,s.z,.8,()=>{if(pl.tw)return;const c=L(0,.1,0);tw(P.g.position.clone(),c,.8,1.9,pl.rot+6.28,()=>{legs();A.splash();burst('drop',c.clone().setY(.8),34,{sp:4.6,up:3,z:.35});let n=0;const j=()=>{if(++n>3){const g=L(0,0,2.7);tw(c,g,.8,1.6,0,()=>out(g));return}tw(c,c,.5,.5,pl.rot,()=>{legs();A.splash();burst('drop',c.clone().setY(.8),14,{sp:3.4,up:2,z:.3});j()})};j()})});return}
 if(o.k==='sandb'){const s=L(0,0,2);walk(s.x,s.z,.6,()=>{pl.face=q;act('dig',1.6);for(let i=0;i<4;i++)later(()=>{A.noise(0,.12,900,.2);burst('dust',q.clone().setY(.4),7,{sp:2,z:.7})},i*350);later(()=>{act('cheer',.9);A.ding();burst('star',q.clone().setY(1),10,{sp:3});joy(q)},1700)});return}
 const s=L(0,0,o.r+1);walk(s.x,s.z,.7,()=>{pl.face=q;act(o.k==='picnic'?'give':'cheer',.9);joy(q);if(o.k==='picnic'){A.munch();later(()=>{burst('heart',q.clone().setY(2),12,{sp:2,g:-1});act('cheer',1)},1100)}else{A.ding();burst('star',q.clone().setY(1.8),12,{sp:3,up:3})}})}
const it=X.items;X.items=l=>{it(l);for(const o of own)if(['slide','pool','sandb','picnic','tent','mush','pinw'].includes(o.k)&&o.g.visible)l.push({p:V(o.d[1],0,o.d[2]),r:o.r*.9,h:.8,act:()=>use(o)})};
// ---------- tapşırıq
MIS.build=()=>{if(S.coins<2){MIS.market();return}X.mis={id:'build',target:()=>null,again(){later(()=>{if(X.mis&&X.mis.id==='build'&&!on)ask('build')},3000)},on(e){if(e==='built')later(()=>{if(X.mis&&X.mis.id==='build'){done('build4');}},500)},tick(){$('build').classList.toggle('pu',!on)},off(){$('build').classList.remove('pu')}};ask('build')};
X.own=own;X.bldOk=okAt;return X}
