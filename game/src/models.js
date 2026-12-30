import * as T from 'three';
import {mergeGeometries,mergeVertices} from 'three/addons/utils/BufferGeometryUtils.js';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';

import {time,wind,cut,sea,fine,mat} from './mat.js';import * as AS from './assets.js';export {time,wind,cut,sea,fine,mat};
export const M=mat(),MSway=mat({},.022,'tree'),MPine=mat({},.012,'pine'),MCrop=mat({},.07,'crop'),MBush=mat({},.022,'bush'),MW=mat({},0,'w'),MGrass=mat({side:T.DoubleSide,roughness:1},.16),MShiny=mat({roughness:.28});

const tmp=new T.Color(),tmp2=new T.Color();
export class B_{
 constructor(){this.l=[]}
 add(g,c,x=0,y=0,z=0,o={}){if(!g.index)g=mergeVertices(g);g.deleteAttribute('uv');
  if(o.s)Array.isArray(o.s)?g.scale(...o.s):g.scale(o.s,o.s,o.s);
  if(o.r){g.rotateX(o.r[0]);g.rotateY(o.r[1]);g.rotateZ(o.r[2])}
  g.translate(x,y,z);g.computeBoundingBox();const n=g.attributes.position.count,a=new Float32Array(n*3),b=g.boundingBox,p=g.attributes.position;
  tmp.set(c);tmp2.set(o.c2??c);if(o.c2===undefined)tmp2.multiplyScalar(o.ao??.8);
  for(let i=0;i<n;i++){const t=(p.getY(i)-b.min.y)/(b.max.y-b.min.y||1);const k=Math.min(1,t*1.5);a[i*3]=tmp2.r+(tmp.r-tmp2.r)*k;a[i*3+1]=tmp2.g+(tmp.g-tmp2.g)*k;a[i*3+2]=tmp2.b+(tmp.b-tmp2.b)*k}
  g.setAttribute('color',new T.BufferAttribute(a,3));this.l.push(g);return this}
 sph(r,c,x,y,z,o={}){return this.add(new T.SphereGeometry(r,o.q||18,o.q?Math.ceil(o.q*.7):13),c,x,y,z,o)}
 cap(r,h,c,x,y,z,o){return this.add(new T.CapsuleGeometry(r,h,r>.2?5:3,r>.2?14:8),c,x,y,z,o)}
 box(w,h,d,c,x,y,z,o={}){return this.add(new RoundedBoxGeometry(w,h,d,Math.min(w,h,d)>.45?2:1,o.rad??Math.min(w,h,d)*.18),c,x,y,z,o)}
 cyl(a,b,h,c,x,y,z,o={}){return this.add(new T.CylinderGeometry(a,b,h,o.q||18),c,x,y,z,o)}
 cone(r,h,c,x,y,z,o={}){return this.add(new T.ConeGeometry(r,h,o.q||18),c,x,y,z,o)}
 tor(r,t,c,x,y,z,o={}){return this.add(new T.TorusGeometry(r,t,8,o.q||22,o.arc||6.2832),c,x,y,z,o)}
 at(x,y,z,ry,f){const s=this.l.length;f(this);for(const g of this.l.slice(s)){g.rotateY(ry);g.translate(x,y,z)}return this}
 geo(){const g=mergeGeometries(this.l);this.l=[];return g}
 mesh(m=M,cast=true){const e=new T.Mesh(this.geo(),m);e.castShadow=cast;e.receiveShadow=true;return e}}
export {B_ as B};
const G=(...c)=>{const g=new T.Group();c.forEach(x=>x&&g.add(x));return g};
const piv=(p,x,y,z,m)=>{const g=new T.Group();g.position.set(x,y,z);m&&g.add(m);p.add(g);return g};
const DK='#241a1a';
function eyes(par,sp,y,z,r,tilt=.12){const b=new B_();for(const s of[-1,1]){b.sph(r,DK,s*sp,0,0,{s:[.82,1.12,.6],ao:1});b.sph(r*.36,'#fff',s*sp-r*.22,r*.42,r*.5,{q:8,ao:1});b.sph(r*.17,'#fff',s*sp+r*.28,-r*.35,r*.5,{q:6,ao:1})}
 return piv(par,0,y,z,b.mesh(MShiny,false))}

// ---------- heyvanlar və insanlar: hamar, sümüklü modellər (art/ qovluğunda hazırlanıb)
function rig(n,o){const g=new T.Group(),s=AS.skin(n,g),N=s.N,legs=s.bs.filter((b,i)=>AS.meta(n).b[i][0].startsWith('leg'));if(n==='sheep'){const w=AS.mesh('wool');N.body.children.unshift(w);w.parent=N.body}g.add(s.e);const k=(o.k||1)*(AS.meta(n).s||1);g.scale.setScalar(k);
 return{g,body:N.body,head:N.head,eyes:N.eyes,legs,tail:N.tail,wings:N.wing0?[N.wing0,N.wing1]:[],r:o.r,h:o.h,low:o.low||.35,two:legs.length===2,mesh:s.e}}
const AN={cow:{r:1.1,h:2.3,low:.55},calf:{r:.75,h:1.5,low:.55,k:.62},sheep:{r:.9,h:1.8,low:.42},horse:{r:1.1,h:2.7,low:.6},foal:{n:'horse',r:.75,h:1.8,low:.6,k:.6},donkey:{r:.95,h:2.5,low:.5,k:.88},camel:{r:1.25,h:3.2,low:.75,k:.96},buffalo:{r:1.2,h:2.3,low:.55},goat:{r:.85,h:1.9,low:.42},dog:{r:.8,h:1.7,low:.36},cat:{r:.7,h:1.5,low:.32},fox:{r:.7,h:1.6,low:.32},bear:{r:1.1,h:2.4,low:.42},rabbit:{r:.6,h:1.55,low:.1},hedgehog:{r:.5,h:.95,low:.08},squirrel:{r:.5,h:1.2,low:.1},turtle:{r:.6,h:.95,low:.08},frog:{r:.4,h:.8,low:.06},chicken:{r:.5,h:1.25,low:.18},rooster:{r:.55,h:1.45,low:.2},duck:{r:.5,h:1.25,low:.14},goose:{r:.62,h:1.75,low:.2},turkey:{r:.7,h:1.6,low:.2},peacock:{r:.6,h:1.8,low:.2},chick:{r:.24,h:.55,low:.1,k:.44}};
export const ANIMALS=Object.fromEntries(Object.entries(AN).map(([k,o])=>[k,(q=1)=>{const a=rig(o.n||k,{...o,k:(o.k||1)*q});if(q!==1){a.r*=q;a.h*=q}return a}]));
ANIMALS.duckling=()=>ANIMALS.chick(1.12);
export const HATS=['straw','cap','crown','cowboy','wizard','party','chef','doc','fire','mask','helmet','santa','papaq'],hatMesh=n=>AS.mesh('t_'+n);
export function person(o={}){const g=new T.Group(),hn='h_'+(o.head||'ravin'),b0='b_'+(o.body||'farm'),s=AS.skin(b0,g),B=s.N,HP=AS.meta(hn).b[0][2],head=new T.Bone(),eyes=new T.Bone();head.position.set(...HP);B.body.add(head);const EP=AS.meta(hn).b[1][2];eyes.position.set(EP[0]-HP[0],EP[1]-HP[1],EP[2]-HP[2]);head.add(eyes);const h=AS.skin(hn,g,[head,eyes]);g.add(s.e,h.e);
 const hat=new T.Group();head.add(hat);const setHat=n=>{hat.clear();if(n)hat.add(hatMesh(n))};if(o.hat)setHat(o.hat);const arms=[B.armL,B.armR],legs=[B.legL,B.legR];
 const c=new B_();c.cyl(.2,.22,.34,'#3fc0da',0,0,0);c.tor(.21,.022,'#1b8ea6',0,.15,0,{r:[1.57,0,0]});c.tor(.225,.022,'#1b8ea6',0,-.12,0,{r:[1.57,0,0]});c.cyl(.04,.05,.45,'#3fc0da',0,.06,.36,{r:[.95,0,0]});c.cyl(.13,.07,.08,'#ffc928',0,.21,.56,{r:[.95,0,0]});c.tor(.16,.03,'#1b8ea6',0,.2,-.1,{r:[0,1.57,0]});const can=piv(arms[1],.33,-.66,.16,c.mesh());can.visible=false;
 const setFit=n=>{const k=!n||n==='farm'?b0:'b_'+n;s.e.geometry=AS.geo(k);s.e.material=AS.matOf(k)};
 return{g,body:B.body,head,eyes,arms,legs,can,hat,setHat,setFit,r:.45,h:2.6}}

export const ravin=()=>person({hat:'straw'});
export function tractor(col='#e53935'){const g=new T.Group(),bodyG=piv(g,0,0,0),pt=AS.mesh('trp'),pm=mat({map:AS.texOf(AS.pageOf('trp')),vertexColors:false,roughness:.32},0,'');pt.material=pm;bodyG.add(pt,AS.mesh('trm'));
 const wheels=[[-.95,.82,-.75,.82,'whb'],[.95,.82,-.75,.82,'whb'],[-.72,.48,1.05,.48,'whs'],[.72,.48,1.05,.48,'whs']].map(([x,y,z,r,n])=>{const p=piv(g,x,y,z,AS.mesh(n));p.userData.r=r;return p});const setColor=c=>pm.color.set(c);setColor(col);return{g,bodyG,wheels,r:1.7,h:3.6,setColor}}
export function house(b){b.box(6.4,3.4,5,'#fff0d2',0,1.7,0,{rad:.12,c2:'#e8cfa6'});b.box(6.6,.5,5.2,'#a9a198',0,.25,0,{rad:.1});
 for(const s of[-1,1])b.box(4.3,.26,6,'#e2574c',s*1.72,4.55,0,{r:[0,0,s*-.72],rad:.08});b.cyl(.01,2.42,2.2,'#fff0d2',0,4.25,0,{q:4,r:[0,.7854,0],s:[1.35,1,1]});b.box(.8,1.7,.8,'#b5654a',1.7,5.4,-1);b.box(1,.2,1,'#8d4a36',1.7,6.25,-1);
 b.box(1.4,2.3,.16,'#7a4a2b',0,1.45,2.52);b.box(1.15,2.05,.16,'#3f8f58',0,1.4,2.58);b.sph(.08,'#ffc928',.4,1.4,2.7,{q:8});b.box(2.2,.24,1.1,'#c9bfae',0,.12,3);
 for(const s of[-1,1]){b.box(1.5,1.5,.14,'#fff',s*2.05,2,2.52);b.box(1.6,.3,.45,'#8a5a36',s*2.05,1.12,2.75);for(let i=0;i<6;i++)b.sph(.16,['#ff5d73','#ffd23f','#fff'][i%3],s*2.05-.62+i*.25,1.36,2.82,{q:8});b.box(.42,1.6,.12,'#3f8f58',s*2.05-.98,2,2.56);b.box(.42,1.6,.12,'#3f8f58',s*2.05+.98,2,2.56)}}
export function windows(){const b=new B_();for(const s of[-1,1])for(const x of[-.32,.32])for(const y of[-.32,.32])b.box(.56,.56,.06,'#fff',s*2.05+x,2+y,2.6,{ao:1,rad:.04});return b.geo()}
export function barn(b){const R='#c9382f',W='#fff6ea';b.box(7.4,3.8,7,R,0,1.9,0,{rad:.08,c2:'#9e2a24'});b.box(7.6,.4,7.2,'#8f877d',0,.2,0);
 for(let i=-9;i<=9;i++)b.box(.05,3.6,.05,'#a82e27',i*.39,1.95,3.51);
 const sh=new T.Shape([[-3.7,0],[3.7,0],[2.6,1.7],[0,2.8],[-2.6,1.7]].map(p=>new T.Vector2(...p)));const e=new T.ExtrudeGeometry(sh,{depth:7,bevelEnabled:false});e.deleteAttribute('uv');b.add(e,R,0,3.75,-3.5,{c2:R});
 for(const s of[-1,1]){b.box(2.35,.22,7.8,'#5d6470',s*3.25,4.6,0,{r:[0,0,s*-.98]});b.box(3,.22,7.8,'#6b7380',s*1.36,6.02,0,{r:[0,0,s*-.41]});b.box(.2,3.1,.12,W,s*1.62,1.75,3.56);b.box(.24,3.8,.24,W,s*3.7,1.9,3.5)}
 b.box(3.4,.2,.12,W,0,3.3,3.56);b.box(3,3,.1,'#7f221d',0,1.7,3.54);for(const s of[-1,1])b.box(.18,4.1,.08,W,0,1.7,3.6,{r:[0,0,s*.76]});b.box(1.5,1.3,.12,W,0,4.75,3.52);b.box(1.2,1,.12,'#4a1d1a',0,4.75,3.56);b.sph(.4,'#f2c14e',0,4.45,3.6,{s:[1.3,.6,.5]})}
export function coop(b){for(const x of[-.9,.9])for(const z of[-.6,.6])b.cyl(.08,.08,.8,'#8a5a36',x,.4,z,{q:8});b.box(2.3,1.3,1.7,'#ffd27a',0,1.35,0,{rad:.08});for(const s of[-1,1])b.box(1.75,.14,2.2,'#4fa3d1',s*.68,2.35,0,{r:[0,0,s*-.68]});b.cyl(.01,.95,.9,'#ffd27a',0,2.35,0,{q:4,r:[0,.7854,0],s:[1.2,1,1]});b.sph(.36,'#5a3a24',0,1.3,.82,{s:[1,1.15,.2]});b.box(.6,.07,1.5,'#8a5a36',0,.42,1.45,{r:[.6,0,0]});for(let i=0;i<4;i++)b.box(.6,.05,.06,'#6b4427',0,.2+i*.2,1.85-i*.28);b.sph(.45,'#f2d479',-1.7,.12,.8,{s:[1,.5,1]})}
export function well(b){b.cyl(1,1.05,.9,'#b9b2a8',0,.45,0,{q:20});for(let i=0;i<14;i++){const a=i/14*6.283;b.box(.4,.26,.3,i%2?'#cfc8bd':'#a59d92',Math.sin(a)*1,.8,Math.cos(a)*1,{r:[0,a,0]})}b.cyl(.8,.8,.05,'#3aa6dd',0,.9,0,{ao:1});for(const s of[-1,1]){b.cyl(.08,.08,2,'#8a5a36',s*.9,1.6,0,{q:8});b.box(1.4,.12,1.5,'#e2574c',s*.55,2.75,0,{r:[0,0,s*-.6]})}b.cyl(.09,.09,1.8,'#6b4427',0,1.95,0,{r:[0,0,1.57],q:8});b.cyl(.2,.16,.3,'#8a5a36',0,1.45,0)}
export function hay(b,k=1){b.cyl(.95*k,.95*k,1.3*k,'#eec353',0,.93*k,0,{r:[0,0,1.57],q:22,c2:'#cf9a35'});for(const s of[-1,1]){b.cyl(.72*k,.72*k,.04,'#d9a63e',s*.66*k,.93*k,0,{r:[0,0,1.57]});b.cyl(.36*k,.36*k,.05,'#f3d27a',s*.67*k,.93*k,0,{r:[0,0,1.57]})}}
export function windmillBase(b){b.cyl(1.05,1.75,6.4,'#fff3dd',0,3.2,0,{q:10,c2:'#e2cda8'});b.cone(1.4,1.5,'#e2574c',0,7.1,0,{q:12});b.box(.95,1.7,.2,'#8a5a36',0,.95,1.66,{r:[-.1,0,0]});b.box(.7,.7,.16,'#7ec8f2',0,3.6,1.42,{r:[-.1,0,0]});b.cyl(.13,.13,.8,'#6b4427',0,6.1,1.25,{r:[1.57,0,0]})}
export function blades(){const b=new B_();for(let i=0;i<4;i++){const a=i*1.5708,s=Math.sin(a),c=Math.cos(a);b.box(.14,3.2,.1,'#8a5a36',s*1.6,c*1.6,0,{r:[0,0,-a]});b.box(.8,2.3,.05,'#fffaf0',s*2+c*.4,c*2-s*.4,0,{r:[0,0,-a],rad:.02});for(let k=0;k<4;k++)b.box(.8,.05,.08,'#c98a55',s*(1.1+k*.6)+c*.4,c*(1.1+k*.6)-s*.4,.02,{r:[0,0,-a],rad:.02})}b.sph(.26,'#e2574c',0,0,.08);return b.mesh()}
function canopy(b,L,top,bot,cy){const n=b.l.length;for(const[x,y,z,r]of L)b.sph(r,top,x,y,z,{q:8,ao:1});let lo=1e9,hi=-1e9;const gs=b.l.slice(n),A=new T.Color(top),C=new T.Color(bot),v=new T.Vector3();for(const g of gs){g.computeBoundingBox();lo=Math.min(lo,g.boundingBox.min.y);hi=Math.max(hi,g.boundingBox.max.y)}
 gs.forEach((g,q)=>{const p=g.attributes.position,m=g.attributes.normal,c=g.attributes.color,[ox,oy,oz,r]=L[q];for(let i=0;i<p.count;i++){const t=(p.getY(i)-lo)/(hi-lo),u=(p.getY(i)-oy)/r*.5+.5,k=Math.min(1,Math.max(0,t*.62+u*.5-.08));c.setXYZ(i,C.r+(A.r-C.r)*k,C.g+(A.g-C.g)*k,C.b+(A.b-C.b)*k);v.set(p.getX(i),p.getY(i)-cy,p.getZ(i)).normalize().multiplyScalar(.75).add(tv.fromBufferAttribute(m,i)).normalize();m.setXYZ(i,v.x,v.y,v.z)}})}
const tv=new T.Vector3();
const puff=(n,R,cy,sy,r0)=>{const l=[[0,cy,0,R*.86]];for(let i=0;i<n;i++){const y=1-2*(i+.5)/n,t=i*2.4,q=Math.sqrt(1-y*y);l.push([Math.cos(t)*q*R*.72,cy+y*R*sy,Math.sin(t)*q*R*.72,r0*(.85+.3*((i*7)%5)/5)])}return l};
export function tree(k){const b=new B_();if(k===0){b.cyl(.2,.38,1.9,'#8a5a36',0,.95,0,{q:9});for(const[a,h]of[[.6,1.5],[-.7,1.6]])b.cyl(.08,.13,.9,'#8a5a36',Math.sin(a)*.35,h,0,{r:[0,0,-a],q:6});canopy(b,puff(15,1.62,2.95,.8,.74),'#8edb4a','#2c8436',2.7)}
 else if(k===1){b.cyl(.2,.32,1.1,'#7a4a2b',0,.5,0,{q:8});for(let i=0;i<5;i++){const R=1.6-i*.29,y=1.05+i*.72;b.cone(R,1.35,'#3fa262',0,y+.45,0,{q:11,c2:'#17603c',r:[0,i*.4,0]});for(let j=0;j<9;j++){const a=j/9*6.283+i*.35;b.sph(.2*(1-i*.1),'#49b06c',Math.cos(a)*R*.86,y-.12,Math.sin(a)*R*.86,{q:5,c2:'#1d6d44'})}}}
 else{b.cyl(.18,.34,1.7,'#8a5a36',0,.85,0,{q:9});canopy(b,puff(13,1.42,2.6,.82,.66),'#a0e256','#37923b',2.4);for(let i=0;i<16;i++){const y=.75-1.5*(i+.5)/16,a=i*2.4,q=Math.sqrt(1-y*y)*1.5;b.sph(.16,'#f5382e',Math.sin(a)*q,2.6+y*1.5,Math.cos(a)*q,{q:7,c2:'#b01f22'})}}return b.geo()}
export function bush(){const b=new B_();canopy(b,[[0,.45,0,.62],[.52,.34,.1,.46],[-.52,.36,0,.5],[0,.32,.42,.44],[.2,.62,-.15,.42],[-.25,.6,.12,.4]],'#8bd94c','#2c8436',.2);for(let i=0;i<9;i++)b.sph(.085,i%3?'#ff8fb8':'#fff',Math.sin(i*2.4)*.55,.55+.09*(i%4),Math.cos(i*2.4)*.45+.14,{q:6});return b.geo()}
export function fence(b){for(const x of[-1,0])b.box(.2,1.15,.2,'#fff8ec',x,.55,0,{rad:.05});for(const y of[.42,.82])b.box(2.05,.15,.09,'#fff8ec',0,y,0,{rad:.03})}
export function gate(b){for(const s of[-1,1]){b.cyl(.26,.32,5,'#8a5a36',s*3.6,2.5,0,{q:10});b.sph(.36,'#a56b3f',s*3.6,5.1,0);b.sph(.3,'#ff6f91',s*3.6,.3,.5,{q:9});b.sph(.3,'#ffd23f',s*3.2,.25,.4,{q:9});b.sph(.36,'#5db548',s*3.95,.25,.3,{q:9})}b.cyl(.18,.18,8,'#8a5a36',0,4.75,0,{r:[0,0,1.57],q:10});b.box(6.2,1.5,.22,'#b57a48',0,3.95,0,{rad:.1})}
export const CROPS={
carrot(){const b=new B_();b.cone(.17,.55,'#ff8a2a',0,.02,0,{r:[3.14,0,0],q:12});b.sph(.17,'#ff8a2a',0,.28,0,{s:[1,.5,1]});for(let i=0;i<6;i++){const a=i*1.05;b.cap(.035,.42,'#4caf50',Math.sin(a)*.12,.55,Math.cos(a)*.12,{r:[Math.cos(a)*.35,0,-Math.sin(a)*.35]})}return b.mesh()},
tomato(){const b=new B_();b.cyl(.03,.03,1.1,'#8a5a36',0,.55,0,{q:6});for(let i=0;i<6;i++)b.sph(.24,'#4caf50',Math.sin(i*2.4)*.17,.25+i*.14,Math.cos(i*2.4)*.17,{q:8});for(let i=0;i<6;i++)b.sph(.13,'#f0392f',Math.sin(i*2.1)*.33,.24+i*.14,Math.cos(i*2.1)*.33,{q:9});return b.mesh()},
corn(){const b=new B_();b.cyl(.04,.06,1.6,'#6fbf4b',0,.8,0,{q:7});for(let i=0;i<6;i++){const a=i*2.6;b.sph(.42,'#5db548',Math.sin(a)*.28,.45+i*.2,Math.cos(a)*.28,{s:[.22,.9,.12],r:[0,a,-.7*Math.sin(a)],q:8})}for(const s of[-1,1]){b.cap(.1,.26,'#ffd23f',s*.17,.95,.08,{r:[0,0,s*-.25]});b.sph(.12,'#7ccf57',s*.16,.8,.06,{s:[1.1,1.3,1.1],q:8})}return b.mesh()},
pumpkin(){const b=new B_();for(let i=0;i<8;i++){const a=i*.785;b.sph(.27,'#ff8f1f',Math.sin(a)*.19,.3,Math.cos(a)*.19,{s:[.75,1,.75],q:10})}b.cyl(.05,.07,.22,'#5a7d2a',0,.64,0,{q:7});b.sph(.2,'#4caf50',.36,.1,.2,{s:[1,.2,1],q:8});b.sph(.2,'#4caf50',-.36,.1,-.1,{s:[1,.2,1],q:8});return b.mesh()}};
export const sprout=()=>new B_().cyl(.03,.03,.2,'#6fbf4b',0,.1,0,{q:6}).sph(.12,'#7ccf57',.1,.22,0,{s:[1,.3,.6],q:8}).sph(.12,'#7ccf57',-.1,.22,0,{s:[1,.3,.6],q:8}).mesh();
export const egg=()=>new B_().sph(.24,'#fff1dc',0,.3,0,{s:[1,1.28,1],c2:'#f0d3ae'}).sph(.36,'#eec353',0,.05,0,{s:[1.1,.35,1.1],q:10}).mesh();
export const balloon=c=>new B_().sph(.62,c,0,0,0,{s:[1,1.16,1]}).cone(.12,.16,c,0,-.77,0,{q:8}).cyl(.012,.012,1.3,'#fff',0,-1.45,0,{q:4}).mesh(MShiny);
export function starMesh(k=1){const s=new T.Shape();for(let i=0;i<10;i++){const a=i*Math.PI/5,r=(i%2?.27:.55)*k;s[i?'lineTo':'moveTo'](Math.sin(a)*r,Math.cos(a)*r)}const g=new T.ExtrudeGeometry(s,{depth:.14*k,bevelThickness:.07*k,bevelSize:.07*k,bevelSegments:3});g.deleteAttribute('uv');g.translate(0,0,-.07*k);return new B_().add(g,'#ffcf24',0,0,0,{c2:'#ff9f0f'}).mesh(MShiny)}
export function gift(){const g=G(AS.mesh('gift'));g.lid=piv(g,0,1.3,0,AS.mesh('giftl'));return g}
export const asset=n=>AS.mesh(n);
export const arrow=()=>new B_().cone(.45,.7,'#ffcf24',0,0,0,{r:[3.1416,0,0],c2:'#ff9f0f'}).cyl(.2,.2,.6,'#ffcf24',0,.6,0).mesh(MShiny);
export function tuft(){const b=new B_();for(let i=0;i<5;i++){const a=i*1.3,g=new T.ConeGeometry(.055,.5+.12*(i%3),3,1,true);g.translate(0,.25,0);b.add(g,'#a5e063',Math.sin(a)*.12,0,Math.cos(a)*.12,{r:[Math.cos(a)*.3,a,-Math.sin(a)*.3],c2:'#4fa53c'})}return b.geo()}
export function flower(c){const b=new B_();b.cyl(.022,.022,.36,'#4fa53c',0,.18,0,{q:3});for(let i=0;i<5;i++){const a=i/5*6.283,g=new T.CircleGeometry(.115,5);g.rotateX(-1.25);b.add(g,c,Math.sin(a)*.115,.385,Math.cos(a)*.115,{r:[0,a,0]})}b.add(new T.OctahedronGeometry(.08,0),c==='#ffd23f'?'#ff8f2e':'#ffc928',0,.4,0);return b.geo()}
export function butterfly(c){const g=new T.Group();g.w=[-1,1].map(s=>{const b=new B_();b.sph(.16,c,s*.16,0,.06,{s:[1,.08,1],q:9,ao:1});b.sph(.11,c,s*.13,0,-.12,{s:[1,.08,1],q:8,ao:1});b.sph(.05,'#fff',s*.18,.01,.07,{s:[1,.2,1],q:6});return piv(g,0,0,0,b.mesh(M,false))});g.add(new B_().cap(.025,.18,DK,0,0,0,{r:[1.57,0,0]}).mesh(M,false));return g}
export const cloudGeo=()=>{const b=new B_();for(const[x,y,z,r]of[[0,0,0,1.5],[1.5,-.2,.1,1.1],[-1.5,-.25,0,1.15],[.7,.7,0,1],[-.6,.6,.2,.95],[2.5,-.45,0,.7],[-2.5,-.5,0,.72]])b.sph(r,'#fff',x,y,z,{q:12,c2:'#dcecf8',s:[1,.8,.9]});return b.geo()};
