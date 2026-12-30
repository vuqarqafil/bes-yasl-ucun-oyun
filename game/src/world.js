import * as T from 'three';
import * as m from './models.js';
import * as b2 from './build2.js';
import * as k3 from './build3.js';
import * as AS from './assets.js';
import * as pl from './plants.js';
import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';
export const rnd=(a=1,b)=>b===undefined?Math.random()*a:a+Math.random()*(b-a);
let sd=7;const sr=()=>(sd=(sd*16807)%2147483647)/2147483647;
const ss=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)};
export const S=290,HALF=S/2;
export const PARTY={x:-9.3,z:50.6};export const RACE={x:-8.4,z:35.4};export const POND={x:17,z:8,r:5.4},GARDEN={x:-15,z:7},HOUSE={x:-13,z:-10},BARN={x:12,z:-10.3},COOP={x:0,z:-11},MILL={x:44,z:-24},WELL={x:-5.5,z:3},PARK={x:6,z:-4},DAIRY={x:17,z:-22.5},CLUB={x:-20,z:19.5},HOME={x:15,z:64},HOMEIN={x:400,z:0},ORCH={x:-34,z:9},HIVES={x:31,z:-19},GOATS={x:-30.5,z:-9.3},WOODPILE={x:25,z:68},MARKET={x:9,z:37};
// əkin zolaqları: [növ, x0, z0, x1, z1]
export const FIELDS=[['wheat',-8,-27,4,-18],['sun',9.5,18,20.5,24],['lav',-12.5,17.5,-4.6,24],['corn',21,32.5,31,37.5],['pump',-28,31.5,-17,36],['wheat',22,-38.4,38,-32.6],['cab',-13,58,-4.5,67],['sun',-43,-30,-30,-25],['lav',-46,20,-38,28]];
// damlar: k, mərkəz, yarımölçü, dam ölçüsü (w,d), lövhə hündürlüyü; qapı cənubdadır
export const PENS=[['cow',24.3,-8,4.8,2.7,2.9],['sheep',33.6,-8,4.6,2.6,2.4],['horse',29.1,7.9,4.8,2.7,3],['goat',-30.5,-9.3,4.4,2.5,2.5],['rabbit',54,-8,3.4,2.1,1.9],['goose',63.4,-8,3.3,2.1,2],['turkey',72.8,-8,3.3,2.1,2],['peacock',82.2,-8,3.6,2.2,2.2],['donkey',54,-21.5,4.4,2.6,2.75],['camel',63.4,-21.5,5,3,2.35],['buffalo',72.8,-21.5,4.8,2.8,2.9]].map(([k,x,z,w,d,by])=>({k,x,z,hw:4.5,hd:4.25,w,d,by,sz:z-4.25+d/2+.4,bz:k==='camel'?1.6:d/2+.24}));
export const BEDS=[];for(const z of[6.6,13.6])for(const x of[53.5,62.2,70.9,79.6])BEDS.push({x,z});
export const WALLS=[],BLOCKS=[[19.8,-12.25,38.1,-3.75],[24.6,3.65,33.6,12.15],[-35,-13.55,-26,-5.05],[49.5,-12.25,86.7,-3.75],[49.5,-25.75,77.3,-17.25]];for(const{x,z,hw,hd}of PENS){const a=x-hw,b=x+hw,c=z-hd,d=z+hd;WALLS.push([a,c,b,c],[a,c,a,d],[b,c,b,d],[a,d,x-1.5,d],[x+1.5,d,b,d])}
const inRect=(x,z,p)=>PENS.some(q=>Math.abs(x-q.x)<q.hw+p&&Math.abs(z-q.z)<q.hd+p)||BEDS.some(q=>Math.abs(x-q.x)<3.7+p&&Math.abs(z-q.z)<2.7+p);
export const inField=(x,z,p=0)=>inRect(x,z,p)||FIELDS.some(f=>x>f[1]-p&&x<f[3]+p&&z>f[2]-p&&z<f[4]+p);
export const ROAD={rx:45,rz:30},FENCE={rx:59,rxe:100,rz:42.5},GS={x:0,z:42.5},GW={x:-59,z:0};
export const LIM={x:-14,z:20,rx:91,rxe:122,rz:76};export const frx=x=>x<0?FENCE.rx:FENCE.rxe,lrx=x=>x<LIM.x?LIM.rx:LIM.rxe;
const roadD=(x,z)=>Math.abs(Math.hypot(x/ROAD.rx,z/ROAD.rz)-1)*36;
const lk=(x,z)=>Math.hypot((x-LIM.x)/lrx(x),(z-LIM.z)/LIM.rz);
export const hills=(x,z)=>{const r=lk(x,z);return ss(1.02,1.5,r)*(8+4*Math.sin(x*.07)+4*Math.cos(z*.08+x*.03))+ss(1.5,2,r)*12};
const PATHS=[[0,96,0,-8],[0,-5,-13,-5],[0,-4.5,11,-5],[0,5,-12,7],[0,5,12,8],[-10,0,-96,0],[0,0,88.5,0],[47.6,0,47.6,-14.7],[47.6,-14.7,88.5,-14.7],[88.5,-14.7,88.5,0],[0,64,14,68.5],[14,69,26,69],[0,82,-18,82],[0,82,20,84],[17,-19,17,-30],[-20,23,-20,27]];
export function pathD(x,z){let d=roadD(x,z);for(const[a,b,c,e]of PATHS){const t=Math.max(0,Math.min(1,((x-a)*(c-a)+(z-b)*(e-b))/((c-a)**2+(e-b)**2)));d=Math.min(d,Math.hypot(x-a-(c-a)*t,z-b-(e-b)*t)*1.6)}return d}
export const obs=[],obsIn=[];export const spots=[],PLOTS=[],APPLES=[];

// ot və güllər oyunçunun ətrafında "sarınır": xəritə nə qədər böyük olsa da xərc sabitdir
const PW=58,PD=48,wrap={uP:{value:new T.Vector2()},uM:{value:null}};
export const treadAt={value:new T.Vector2(999,999)};
function wrapMat(sway){const M=new T.MeshStandardMaterial({vertexColors:true,side:T.DoubleSide,roughness:1,...(sway>.1?{map:AS.texOf('grass'),alphaTest:.4}:{})});M.onBeforeCompile=s=>{Object.assign(s.uniforms,wrap,{uH:treadAt,uT:m.time,uW:m.wind,uS:m.sea});
 s.vertexShader='uniform vec2 uP,uH;vec2 tr;uniform sampler2D uM;uniform float uT,uW;uniform vec4 uS;vec2 wd;\n'+s.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
  vec2 ib=instanceMatrix[3].xz,sz=vec2(${PW}.,${PD}.);wd=floor((uP-ib)/sz+.5)*sz;vec2 wp=ib+wd;
  vec4 mk=texture2D(uM,wp/${S}.+.5);vec2 q=abs(wp-uP)/(sz*.5);float ed=1.-smoothstep(.82,1.,max(q.x,q.y));
  vec2 hv=wp-uH;float hd=length(hv),pu=smoothstep(1.25,.25,hd);tr=hv/(hd+.01)*pu*position.y*.75;float den=mk.r*ed*${sway>.1?'(.62+.6*mk.g)':'smoothstep(.45,.62,mk.g)'};den*=${sway>.1?'(1.-uS.x*.93)':'max(0.,1.-uS.x-uS.y*.65)*(1.+uS.z*.25)'};transformed*=den;transformed.y*=1.-.5*pu;
  float sw=sin(uT*1.8+wp.x*.35+wp.y*.27)+.5*sin(uT*4.1+wp.x*.9);transformed.x+=sw*uW*position.y*${sway.toFixed(2)}*den;transformed.z+=sw*uW*position.y*${(sway*.5).toFixed(2)}*den;
  vColor.rgb*=${sway>.1?'mix(vec3(.82,.95,.7),vec3(1.12,1.04,.8),mk.b)':'vec3(1.)'};${sway>.1?'vColor.rgb=mix(vColor.rgb,vec3(.75,.5,.12)*(.4+vColor.g),uS.y*.55);vColor.rgb=mix(vColor.rgb,vec3(.86,.92,.98),uS.x*.8);':''}`)
 .replace('#include <project_vertex>','vec4 mvPosition=instanceMatrix*vec4(transformed,1.);mvPosition.xz+=wd+tr;mvPosition=modelViewMatrix*mvPosition;gl_Position=projectionMatrix*mvPosition;')
 .replace('#include <worldpos_vertex>','#if defined(USE_ENVMAP)||defined(USE_SHADOWMAP)||NUM_SPOT_LIGHT_COORDS>0\nvec4 worldPosition=instanceMatrix*vec4(transformed,1.);worldPosition.xz+=wd+tr;worldPosition=modelMatrix*worldPosition;\n#endif')};{const o=M.onBeforeCompile;if(sway>.1)M.onBeforeCompile=s=>{o(s);s.fragmentShader=s.fragmentShader.replace('#include <normal_fragment_begin>','#include <normal_fragment_begin>\nnormal=normalize(vNormal);')}}M.customProgramCacheKey=()=>'w'+sway;return M}

export function build(scene,q,R){
 const W={};const Z={};const z=k=>Z[k]??=new m.B();
 // hazır modellər: hüceyrə və faktura səhifəsi üzrə birləşir
 const ZA={},MX=new T.Matrix4(),QU=new T.Quaternion(),UP=new T.Vector3(0,1,0);W.lamps=[];const as=(k,n,x,zz,ry=0,s=1,y=0)=>{if(n==='lamp')W.lamps.push([x,zz]);const g=AS.geo(n).clone();g.applyMatrix4(MX.compose(new T.Vector3(x,y,zz),QU.setFromAxisAngle(UP,ry),typeof s==='number'?new T.Vector3(s,s,s):new T.Vector3(...s)));(ZA[k+':'+AS.pageOf(n)]??=[]).push(g)};
 const put=(k,p,n,r,ry=0,s=1)=>{as(k,n,p.x,p.z,ry,s);if(r)obs.push({x:p.x,z:p.z,r})};
 // ---------- tikililər
 put('c',HOUSE,'house',4.3,.25);put('c',BARN,'barn',5.1,-.18);put('c',COOP,'coop',1.8);put('c',WELL,'well',1.3);put('s',MARKET,'stall',3);put('e',MILL,'mill',2);put('e',DAIRY,'dairy',3.6,-.1,.82);put('w',CLUB,'club',4.3,.2);put('s',HOME,'home',5.4,0,1.36);
 put('s',{x:-20,z:74},'cot0',3.4,.4,.84);put('s',{x:-19,z:89},'cot1',3.4,.7,.84);put('s',{x:23,z:89.5},'cot2',3.4,-.6,.84);
 for(const[x,h]of[[-1.9,1],[0,1.1],[1.9,1]])put('e',{x:HIVES.x+x,z:HIVES.z+h-1},'hive',.65);
 as('s','gate',0,GS.z);as('w','gate',GW.x,0,1.5708);for(const s of[-1,1])obs.push({x:s*3.6,z:GS.z,r:.5},{x:GW.x,z:s*3.6,r:.5});
 for(const[x,zz,h]of[[4.6,-12.2,1],[-21,-4,1.1],[8,3.7,.9],[-7,14,1],[45.5,-30.5,1.1],[86,8,1],[50,21.5,1.1],[-38,-3.6,1.1],[14,35,1],[-31,30.5,1]]){as(x<-28?'w':x>25?'e':'c','hay',x,zz,sr()*.8-.4,h);obs.push({x,z:zz,r:1.15*h});spots.push({x,z:zz,h:1.7*h})}
 as('c','hay',4.6,-12.2,.3,.7,1.75);obs.push({x:POND.x,z:POND.z,r:POND.r+.1,pond:1});as('c','pier',POND.x-POND.r-.9,POND.z+.4);
 // çəpər: cənub və qərb darvazaları açıqdır
 {let px=0,pz=FENCE.rz,ac=.93;for(let i=1;i<=4000;i++){const a=i/4000*6.28319,rx=frx(Math.sin(a)),x=Math.sin(a)*rx,zz=Math.cos(a)*FENCE.rz;ac+=Math.hypot(x-px,zz-pz);px=x;pz=zz;if(ac<1.87)continue;ac-=1.87;if(zz>38&&Math.abs(x)<4.6||x<-55&&Math.abs(zz)<4.6)continue;as(x>50?(zz>0?'y':'y2'):zz>10?'s':x<0?'w':'e','fence',x,zz,Math.atan2(Math.sin(a)*FENCE.rz,Math.cos(a)*rx))}}
 // heyvan həyətləri: dam, hasar, qapı dirəkləri
 for(const q of PENS){const K=q.x>45?(q.z<-14?'y2':'y'):q.x<0?'w':'e';as(K,'sh_'+q.k,q.x,q.sz);if(q.w>4){obs.push({x:q.x-1.15,z:q.sz,r:1.35},{x:q.x+1.15,z:q.sz,r:1.35})}else obs.push({x:q.x,z:q.sz,r:1.55});
  const rl=(x0,z0,x1,z1,n)=>{const L=Math.hypot(x1-x0,z1-z0)/n,ry=Math.atan2(-(z1-z0),x1-x0);for(let i=0;i<n;i++)as(K,'rail',x0+(x1-x0)*(i+.5)/n,z0+(z1-z0)*(i+.5)/n,ry,[L/2,1,1])};const a=q.x-q.hw,b=q.x+q.hw,c=q.z-q.hd,d=q.z+q.hd;rl(a,c,b,c,5);rl(a,d,a,c,4);rl(b,c,b,d,4);rl(a,d,q.x-1.5,d,2);rl(q.x+1.5,d,b,d,2);for(const s of[-1.5,1.5])as(K,'gatep',q.x+s,d)}
 for(const q of BEDS)as('y','fbed',q.x,q.z);
 // tarla
 for(let i=0;i<6;i++){const x=GARDEN.x+(i%3-1)*2.7,zz=GARDEN.z+(i<3?-1.4:1.5),st=as('c','plot',x,zz);PLOTS.push({x,z:zz})}
 as('c','scare',GARDEN.x-5,GARDEN.z,.5);
 // göl kənarı
 {const st=z('c');for(let i=0;i<20;i++){const a=i/20*6.283+sr()*.2,r=POND.r+.3+sr()*.4;if(Math.abs(a-3.14)<.3)continue;as('c','rk'+i%3,POND.x+Math.cos(a)*r,POND.z+Math.sin(a)*r,sr()*6,1.1+sr()*1.1)}
 for(let i=0;i<7;i++){const a=i*.9+.4,r=2+sr()*2.2;st.cyl(.42,.42,.04,'#4caf50',POND.x+Math.cos(a)*r,-.1,POND.z+Math.sin(a)*r,{q:14,ao:1});if(i%2)st.sph(.17,'#ff9ec4',POND.x+Math.cos(a)*r,.02,POND.z+Math.sin(a)*r,{s:[1,.7,1],q:8})}
 for(let i=0;i<14;i++){const a=3.6+sr()*1.8,r=POND.r-.1+sr()*.4,h=1+sr()*.6,x=POND.x+Math.cos(a)*r,zz=POND.z+Math.sin(a)*r;st.cyl(.02,.03,h,'#4fa53c',x,h/2,zz,{q:5});st.cap(.06,.22,'#7a4a2b',x,h,zz)}}
 // ---------- bəzəklər: fermanı dolu və canlı göstərir
 const P3=(k,x,zz,ry,n,r,s=1)=>{as(k,n,x,zz,ry,s);if(r)obs.push({x,z:zz,r})};
 for(const[x,zz,w]of[[-9.2,-5.9,2.2],[-16.8,-5.6,2.2],[-2.6,8.2,2],[2.7,8.4,2],[2.9,18,2.2],[-2.8,20.5,2.2],[-7.4,-9.6,1.8],[3.2,-7.6,1.8],[10.4,68.6,2.4],[19.4,69.4,2.4],[4,73,2],[-4,60,2]])P3(zz>40?'s':'c',x,zz,0,'bed',.9,[w/2.4,1,1]);
 for(const[x,zz]of[[2.7,2.6],[-2.7,-2.7],[2.8,26],[-2.8,33],[-2.8,50],[2.8,58],[-24,2.7],[24,2.7],[-14,21.8],[50.5,2.5],[66,2.5],[83,2.5],[58.7,-14.9+2.3],[77.6,-12.7]])P3(zz>10?'s':x<-20?'w':x>20?'e':'c',x,zz,0,'lamp',.35);
 P3('c',7,-8.6,.4,'barrel',.6);P3('c',6.9,-9.8,0,'barrel',.6);P3('c',17.9,-9.4,-.3,'cr0',.8,1.2);P3('c',17.6,-7.8,.4,'cr1',.8,1.1);P3('c',-20.2,4.4,.6,'barrow',.9);P3('c',-10.3,4.3,-.3,'cr0',.7,1.1);P3('c',-8.9,3.9,.2,'cr2',.7,1);P3('e',21.6,-20.6,.3,'barrel',.6);P3('e',35.2,-18.2,.2,'cr3',.7,1);P3('s',10.7,71.8,.4,'barrow',.9);P3('w',-30,5.6,.2,'cr1',.8,1.2);P3('w',-32.4,14.4,-.2,'cr1',.8,1.1);
 for(const[x,zz,c]of[[-10.4,-6.3,'#ff7fb0'],[-15.2,-6,'#ffd23f'],[13.4,-6.1,'#fff'],[-23.6,24.2,'#ffd23f'],[-15.8,24.6,'#ff7fb0'],[15.5,-19.2,'#6cc7ff'],[5.4,38.6,'#ff7fb0'],[12.7,38.7,'#ffd23f']])P3(zz>10?'s':'c',x,zz,0,c==='#ffd23f'?'pot1':c==='#ff7fb0'?'pot0':'pot2',.45);
 // tarlanın taxta haşiyəsi
 {const b=z('c'),X=GARDEN.x,Y=GARDEN.z;for(const s of[-1,1]){for(let i=0;i<5;i++)b.box(1.6,.26,.2,i%2?'#a9713f':'#b87b42',X-3.3+i*1.65,.12,Y+s*3.1,{rad:.04});for(let i=0;i<3;i++)if(s<0||i!==1)b.box(.2,.26,1.9,'#a9713f',X+s*4.2,.12,Y-2+i*2,{rad:.04})}}
 // keçi təpəsi daşları, odun yığını, meşə kötükləri və göbələklər
 for(const[x,zz,r]of[[-36,-17,1.2],[-34.6,-18.2,.8],[-29,-19.5,.9]]){as('w','rk0',x,zz,sr()*6,r*3.4);as('w','rk1',x+r*.7,zz+r*.6,sr()*6,r*2);obs.push({x,z:zz,r:r*1.1})}
 for(let i=0;i<9;i++)z('s').cyl(.24,.24,1.7,i%2?'#a9713f':'#8a5a36',WOODPILE.x,.25+Math.floor(i/3)*.44,WOODPILE.z-.55+(i%3)*.5,{r:[0,0,1.57],q:10});obs.push({x:WOODPILE.x,z:WOODPILE.z,r:1.2});
 for(let i=0;i<34;i++){const x=-66-sr()*32,zz=-30+sr()*66;if(Math.abs(zz)<3.4)continue;const k=.6+sr()*.6;if(i%4)z('f').cyl(.09*k,.13*k,.4*k,'#fff3df',x,.2*k,zz,{q:8}).sph(.3*k,'#e5343d',x,.4*k,zz,{s:[1,.7,1],q:10}).sph(.05*k,'#fff',x+.12*k,.58*k,zz+.12*k,{q:6}).sph(.05*k,'#fff',x-.1*k,.6*k,zz+.05*k,{q:6});else{z('f').cyl(.42,.5,.6,'#8a5a36',x,.3,zz,{q:12}).cyl(.36,.36,.04,'#e3bd8b',x,.61,zz,{q:12,ao:1});obs.push({x,z:zz,r:.55})}}
 for(const[x,zz,c]of[[-3.2,58,'#ffcf24'],[-54,3,'#7bd66a'],[-15.5,24.5,'#ff8fb8']])as(x<-28?'w':'s','sign',x,zz,x<-28?1.2:.2);
 as('w','goal',-24,42.2);
 for(const s of[-1,1])obs.push({x:RACE.x+s*2.15,z:RACE.z-.7,r:.4});obs.push({x:RACE.x,z:RACE.z,r:1.5});
 // ---------- ağaclar
 const clear=(x,zz,p)=>Math.hypot(x-PARTY.x,zz-PARTY.z)>6.6+p&&obs.every(o=>Math.hypot(o.x-x,o.z-zz)>o.r+p)&&!(Math.abs(x-GARDEN.x)<5.2&&Math.abs(zz-GARDEN.z)<4)&&Math.hypot(x-PARK.x,zz-PARK.z)>2.5&&!(Math.abs(x-HOME.x)<6&&zz>60&&zz<71)&&!inField(x,zz,.8+p*.4)&&Math.hypot(x+24,zz-48)>10.5;
 const O=new T.Object3D(),cell={};const plant=(t,x,zz,s,big)=>{const k=t+':'+Math.round(x/48)+':'+Math.round(zz/48);(cell[k]??=[]).push([x,zz,s]);if(big){obs.push({x,z:zz,r:.75});spots.push({x,z:zz,h:1.5,tree:1})}};
 for(const[x,zz,t]of[[-23,0.8,0],[-7,-15.5,0],[9,15,2],[-10.5,13.8,2],[-22,-14,1],[-4,20,0],[7,-20,1],[28,24,0],[40,17,0],[-40,-10,1],[57,22,2],[66,24.5,0],[75,22.5,2],[84,18.5,0],[48,28,1],[60,29,1],[82,-19,1],[45.5,-20.5,1],[-49,14,0],[-12,-24,1],[-26,-22,0],[10,52,2],[27,58,0],[-27,66,1],[7,76,0],[-8,73,2],[30,78,1]])plant(t,x,zz,1+sr()*.25,1);
 for(const[x,zz]of[[0,0],[4.6,1.2],[-4.4,1.6],[1.6,5],[-3,6]]){plant(2,ORCH.x+x,ORCH.z+zz,1.05,1);APPLES.push({x:ORCH.x+x,z:ORCH.z+zz})}
 for(let i=0,n=0;i<900&&n<120;i++){const x=-63-sr()*42,zz=-42+sr()*100;if(lk(x,zz)>1.12||pathD(x,zz)<5||Math.hypot(x+80,zz-9)<6||Math.hypot(x+76,zz+11)<6||!clear(x,zz,2.6))continue;n++;plant(sr()<.55?1:0,x,zz,1+sr()*.8,lk(x,zz)<1)}
 for(let i=0;i<260;i++){const a=sr()*6.283,k=1.04+sr()*.55,x=LIM.x+Math.cos(a)*(Math.cos(a)<0?LIM.rx:LIM.rxe)*k,zz=LIM.z+Math.sin(a)*LIM.rz*k;if(Math.abs(x)<7&&zz>90)continue;plant(sr()<.5?1:sr()<.8?0:2,x,zz,1.1+sr()*1.1)}
 const tg=[0,1,2].map(pl.tree),LM=pl.plantMat('leaf','tree',.022),PM=pl.plantMat('pine','pine',.012),BM=pl.plantMat('leaf','bush',.022);const inst=(g,mt,l,cast)=>{const e=new T.InstancedMesh(g,mt,l.length);l.forEach((p,i)=>{O.position.set(p[0],hills(p[0],p[1]),p[1]);O.rotation.set(0,sr()*6.28,0);O.scale.setScalar(p[2]);O.updateMatrix();e.setMatrixAt(i,O.matrix)});e.castShadow=cast;e.receiveShadow=true;e.computeBoundingSphere();scene.add(e);return e};
 for(const k in cell)inst(tg[k[0]],k[0]==='1'?PM:LM,cell[k],lk(cell[k][0][0],cell[k][0][1])<1.05);
 const bc={};for(let i=0;i<400;i++){const x=-104+sr()*216,zz=-52+sr()*146;if(lk(x,zz)<1.05&&pathD(x,zz)>3.2&&clear(x,zz,1.2))(bc[Math.round(x/60)+':'+Math.round(zz/60)]??=[]).push([x,zz,.6+sr()*.6])}const bg=pl.bush();for(const k in bc)inst(bg,BM,bc[k],true);
 // ---------- əkin zolaqları və yol daşları
 const crop={wheat:()=>pl.card3(.62,1.35,2),lav:()=>pl.card3(.55,.95,2),corn:()=>pl.card3(.8,2.1,2),
  sun(){const b=new m.B();b.cyl(.035,.045,1.5,'#4fa53c',0,.75,0,{q:4});for(const s of[-1,1])b.sph(.24,'#5db548',s*.2,.6,0,{s:[1,.15,.6],r:[0,0,s*.4],q:6});b.cyl(.34,.34,.05,'#ffc81f',0,1.55,.06,{r:[1.15,0,0],q:11,ao:1});b.cyl(.17,.17,.08,'#6b3f1e',0,1.565,.085,{r:[1.15,0,0],q:9,ao:1});return b.geo()},
  pump(){const b=new m.B();for(let i=0;i<6;i++){const a=i*1.047;b.sph(.3,'#ff8f1f',Math.sin(a)*.2,.3,Math.cos(a)*.2,{s:[.75,1,.75],q:7,c2:'#d9650c'})}b.cyl(.05,.07,.22,'#5a7d2a',0,.62,0,{q:5});for(let i=0;i<4;i++)b.sph(.28,'#55b045',Math.sin(i*1.7)*.55,.1,Math.cos(i*1.7)*.5,{s:[1,.3,1],q:6});return b.geo()},
  cab(){const b=new m.B();b.sph(.28,'#c9ee9a',0,.26,0,{q:8});for(let i=0;i<7;i++){const a=i*.9;b.sph(.26,i%2?'#7fcf55':'#95dc66',Math.sin(a)*.26,.2,Math.cos(a)*.26,{s:[1,.8,.35],r:[-.5,a,0],q:7})}return b.geo()}},SP={wheat:[.62,.5],sun:[.95,1],lav:[.72,.95],corn:[.95,1],pump:[1.5,1.5],cab:[1.05,1.15]},CM={wheat:pl.plantMat('wheat','crop',.05),lav:pl.plantMat('lav','crop',.05),corn:pl.plantMat('corn','crop',.04)};
 W.cropGeo=t=>[crop[t](),CM[t]||m.MCrop];
 W.crops=FIELDS.map(([t,x0,z0,x1,z1])=>{const l=[],[dx,dz]=SP[t];for(let zz=z0+.5;zz<z1-.3;zz+=dz)for(let x=x0+.5;x<x1-.3;x+=dx)if(pathD(x,zz)>2.3)l.push([x+(sr()-.5)*dx*.35,zz+(sr()-.5)*dz*.2,.85+sr()*.3]);const e=inst(crop[t](),CM[t]||m.MCrop,l,t==='sun'||t==='corn');for(let i=0;i<l.length;i++){O.position.set(l[i][0],0,l[i][1]);O.rotation.set(0,t==='sun'?(sr()-.5)*.6:sr()*6.28,0);O.scale.setScalar(l[i][2]);O.updateMatrix();e.setMatrixAt(i,O.matrix)}return e});
 const bg0=bg;W.treeMesh=t=>{const e=new T.Mesh(t===3?bg0:tg[t],t===3?BM:t===1?PM:LM);e.castShadow=e.receiveShadow=true;return e};
 {const pc={},add=(x,zz)=>{const d=pathD(x,zz);if(d<1.75||lk(x,zz)>1)return;(pc[Math.round(x/50)+':'+Math.round(zz/50)]??=[]).push([x+(sr()-.5)*.3,zz+(sr()-.5)*.3,.75+sr()*.7])};
 for(const s of[-1,1])for(let i=0;i<270;i++){const a=i/270*6.283;add(Math.cos(a)*(ROAD.rx+s*2.25),Math.sin(a)*(ROAD.rz+s*2.25))}for(const[a,b,c,e]of PATHS){const L=Math.hypot(c-a,e-b),nx=-(e-b)/L,nz=(c-a)/L;for(const s of[-1,1])for(let t=0;t<L;t+=.95)add(a+(c-a)*t/L+nx*s*1.55,b+(e-b)*t/L+nz*s*1.55)}
 for(const k in pc)for(const j of[0,1,2]){const l=pc[k].filter((_,i)=>i%3===j);if(l.length)inst(AS.geo('rk'+j),AS.worldMat(AS.pageOf('rk'+j)),l,false)}}
 // ---------- torpaq xəritəsi
 const N=q.tex,cv=document.createElement('canvas');cv.width=cv.height=N;const c=cv.getContext('2d'),k=N/S,X=x=>(x+HALF)*k;c.fillStyle='#7fc643';c.fillRect(0,0,N,N);
 for(let i=0;i<1700;i++){const x=sr()*N,y=sr()*N,r=(2+sr()*8)*k,g=c.createRadialGradient(x,y,0,x,y,r),col=['168,226,82','104,186,52','205,232,96','92,172,58'][i%4];g.addColorStop(0,`rgba(${col},.32)`);g.addColorStop(1,`rgba(${col},0)`);c.fillStyle=g;c.fillRect(x-r,y-r,2*r,2*r)}
 const soft=(x,zz,rx,rz,s,e=.6)=>{c.save();c.translate(X(x),X(zz));c.scale(rx*k,rz*k);const g=c.createRadialGradient(0,0,e,0,0,1);g.addColorStop(0,s);g.addColorStop(1,s.replace(/[\d.]+\)$/,'0)'));c.fillStyle=g;c.fillRect(-1,-1,2,2);c.restore()};
 soft(-82,2,34,46,'rgba(58,120,58,.55)',.3);soft(33,12,14,11,'rgba(170,200,90,.45)',.2);soft(33,-8,12,9,'rgba(200,190,110,.4)',.2);
 c.lineCap='round';const road=(w,s)=>{c.strokeStyle=s;c.lineWidth=w*k;c.beginPath();c.ellipse(X(0),X(0),ROAD.rx*k,ROAD.rz*k,0,0,7);c.stroke();c.lineWidth=w*.72*k;for(const[a,b,d,e]of PATHS){c.beginPath();c.moveTo(X(a),X(b));c.lineTo(X(d),X(e));c.stroke()}};
 // biçilmiş çəmən zolaqları
 for(let i=0;i<46;i++){c.fillStyle=i%2?'rgba(255,255,150,.055)':'rgba(30,90,20,.06)';c.save();c.translate(X(0),X(0));c.rotate(.5);c.fillRect(-150*k,(-150+i*6.5)*k,300*k,6.5*k);c.restore()}
 road(5.6,'rgba(70,130,35,.45)');road(4.6,'#b98848');road(4.05,'#dcae6c');road(3.2,'#efcf98');road(1.5,'rgba(255,236,196,.55)');
 for(const[t,x0,z0,x1,z1]of FIELDS){c.fillStyle='rgba(70,110,30,.5)';c.beginPath();c.roundRect?c.roundRect(X(x0-.6),X(z0-.6),(x1-x0+1.2)*k,(z1-z0+1.2)*k,1.6*k):c.rect(X(x0-.6),X(z0-.6),(x1-x0+1.2)*k,(z1-z0+1.2)*k);c.fill();c.fillStyle=t==='wheat'?'#c9983f':'#8a5a34';c.fillRect(X(x0),X(z0),(x1-x0)*k,(z1-z0)*k);for(let zz=z0;zz<z1;zz+=1){c.fillStyle='rgba(60,32,12,.28)';c.fillRect(X(x0),X(zz),(x1-x0)*k,.38*k)}}
 for(const q of PENS){const r=(p,s)=>{c.fillStyle=s;c.beginPath();c.roundRect?c.roundRect(X(q.x-q.hw-p),X(q.z-q.hd-p),(q.hw+p)*2*k,(q.hd+p)*2*k,1.2*k):c.rect(X(q.x-q.hw-p),X(q.z-q.hd-p),(q.hw+p)*2*k,(q.hd+p)*2*k);c.fill()};r(.35,'rgba(90,140,45,.6)');r(0,'#d8b272');r(-.5,'#e6c68c');for(let i=0;i<60;i++){c.strokeStyle=i%2?'rgba(240,205,110,.8)':'rgba(170,125,70,.5)';c.lineWidth=.07*k;const x=q.x+(sr()-.5)*8.4,zz=q.z+(sr()-.5)*8,a=sr()*6.28;c.beginPath();c.moveTo(X(x),X(zz));c.lineTo(X(x+Math.cos(a)*.6),X(zz+Math.sin(a)*.6));c.stroke()}c.strokeStyle='#efcf98';c.lineWidth=2.6*k;c.beginPath();c.moveTo(X(q.x),X(q.z+q.hd-1));c.lineTo(X(q.x),X(q.z+q.hd+2.2));c.stroke()}
 for(let i=0;i<14000;i++){const x=sr()*S-HALF,zz=sr()*S-HALF;if(pathD(x,zz)<1.5){c.fillStyle=i%2?'rgba(190,145,90,.5)':'rgba(255,238,205,.6)';c.beginPath();c.arc(X(x),X(zz),(.05+sr()*.1)*k,0,7);c.fill()}}
 for(const[x,zz,r]of[[POND.x,POND.z,POND.r+1.7],[COOP.x,COOP.z+1,4],[BARN.x,BARN.z+5,4],[DAIRY.x,DAIRY.z+2.5,4],[CLUB.x,CLUB.z,6.2],[HIVES.x,HIVES.z+1,3.6],[WOODPILE.x-1,WOODPILE.z,3],[HOME.x,HOME.z+4,4.5],[MARKET.x,MARKET.z+2.4,4.6]])soft(x,zz,r,r,'rgba(236,206,146,.95)',.72);
 // top meydançası
 {const a=X(-24),b=X(48);c.fillStyle='rgba(120,205,70,.9)';c.fillRect(a-8.5*k,b-6.5*k,17*k,13*k);for(let i=0;i<6;i+=2){c.fillStyle='rgba(255,255,255,.1)';c.fillRect(a-8.5*k+i*17/6*k,b-6.5*k,17/6*k,13*k)}c.strokeStyle='rgba(255,255,255,.9)';c.lineWidth=.17*k;c.strokeRect(a-8*k,b-6*k,16*k,12*k);c.beginPath();c.arc(a,b+1*k,2.1*k,0,7);c.stroke();c.strokeRect(a-3*k,b-6*k,6*k,2.4*k)}
 // obyektlərin altında yumşaq kölgə
 for(const o of obs)if(!o.pond)soft(o.x,o.z,o.r*(o.r<1?2.3:1.32),o.r*(o.r<1?2.3:1.32),'rgba(38,58,14,.42)',.25);for(const p of PLOTS)soft(p.x,p.z,1.75,1.75,'rgba(50,36,10,.4)',.5);
 const tx=new T.CanvasTexture(cv);tx.colorSpace=T.SRGBColorSpace;tx.anisotropy=8;
 // xırda detal teksturası
 const dn=256,dc=document.createElement('canvas');dc.width=dc.height=dn;const d2=dc.getContext('2d');d2.fillStyle='#808080';d2.fillRect(0,0,dn,dn);for(let i=0;i<5200;i++){const x=sr()*dn,y=sr()*dn,l=2+sr()*7,a=sr()*6.28,v=Math.floor(70+sr()*120);d2.strokeStyle=`rgba(${v},${v},${v},.5)`;d2.lineWidth=.8+sr();for(const ox of[0,dn,-dn])for(const oy of[0,dn,-dn]){if(x+ox<-9||x+ox>dn+9||y+oy<-9||y+oy>dn+9)continue;d2.beginPath();d2.moveTo(x+ox,y+oy);d2.lineTo(x+ox+Math.cos(a)*l,y+oy+Math.sin(a)*l);d2.stroke()}}
 const dt=new T.CanvasTexture(dc);dt.wrapS=dt.wrapT=T.RepeatWrapping;dt.anisotropy=8;
 const gg=new T.PlaneGeometry(S,S,150,150);gg.rotateX(-Math.PI/2);const gp=gg.attributes.position;for(let i=0;i<gp.count;i++){const x=gp.getX(i),zz=gp.getZ(i),d=Math.hypot(x-POND.x,zz-POND.z);gp.setY(i,hills(x,zz)-1.1*(1-ss(POND.r-1.8,POND.r+.3,d)))}gg.computeVertexNormals();
 const gm=new T.MeshStandardMaterial({map:tx,roughness:1});gm.onBeforeCompile=s=>{s.uniforms.dt={value:dt};s.uniforms.uS=m.sea;s.uniforms.uF=m.fine;s.vertexShader='varying vec3 wP;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nwP=position;');s.fragmentShader='uniform sampler2D dt;uniform vec4 uS;uniform float uF;varying vec3 wP;\n'+s.fragmentShader.replace('#include <normal_fragment_maps>','#include <normal_fragment_maps>\nif(uF>0.){float fw=clamp(1.-length(fwidth(wP.xz))*5.,0.,1.),e=.012;vec2 g=wP.xz*.31;float a=texture2D(dt,g).r,b=texture2D(dt,g+vec2(e,0.)).r,c=texture2D(dt,g+vec2(0.,e)).r;normal=normalize(normal+(viewMatrix*vec4(a-b,0.,a-c,0.)).xyz*1.5*fw);}').replace('#include <map_fragment>','#include <map_fragment>\nfloat dA=texture2D(dt,wP.xz*.31).r,dB=texture2D(dt,wP.zx*.083).r;diffuseColor.rgb*=.66+.42*dA+.26*dB;\nfloat gn=smoothstep(.0,.12,diffuseColor.g-diffuseColor.r);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.62,.42,.08)*(.55+diffuseColor.g),uS.y*gn*(.35+.5*dB));float sw=uS.x*smoothstep(.18,.55,dA*.6+dB*.55+gn*.45);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.86,.92,.99)*(.86+.2*dB),sw*(.72+.24*gn));')};
 const ground=new T.Mesh(gg,gm);ground.receiveShadow=true;scene.add(ground);
 for(const key in Z){const e=Z[key].mesh(m.MW);scene.add(e)}
 for(const key in ZA){const e=new T.Mesh(mergeGeometries(ZA[key]),AS.worldMat(key.split(':')[1]));e.castShadow=e.receiveShadow=true;scene.add(e)}
 // ---------- uzaq təpə və dağlar
 const far=new m.B();for(let i=0;i<30;i++){const a=i/30*6.283+sr()*.2,r=165+sr()*30+(Math.cos(a)>0?34*Math.cos(a):0);far.sph(34+sr()*16,['#8fd16a','#7cc46b','#9bd87a'][i%3],-14+Math.cos(a)*r,-8,20+Math.sin(a)*r,{s:[1.3,.6+sr()*.3,1],q:14,c2:'#6bb25d'})}for(let i=0;i<14;i++){const a=3.4+i*.21+sr()*.1,r=235,h=68+sr()*36;far.cone(42+sr()*12,h,'#8fa9d6',Math.cos(a)*r,h/2-10,20+Math.sin(a)*r,{q:8,c2:'#a9c9b8'});far.cone(12.9,h*.29,'#fff',Math.cos(a)*r,h*.855-9.4,20+Math.sin(a)*r,{q:8,ao:1})}const fm=far.mesh(m.MW,false);fm.receiveShadow=false;scene.add(fm);
 // pəncərələr, lövhə yazıları
 W.winMat=new T.MeshBasicMaterial({color:'#ffca5e',transparent:true,opacity:0,depthWrite:false,toneMapped:false});const wg=[];for(const[x,y,w,h]of[[-2.05,2.3,1.1,1.15],[2.05,2.3,1.1,1.15],[0,4.75,.7,.75]]){const g=new T.PlaneGeometry(w,h);g.translate(x,y,2.6);wg.push(g)}const wgg=mergeGeometries(wg);W.wins=[];for(const[p,ry,s]of[[HOUSE,.25,1],[HOME,0,1.36],[DAIRY,-.1,.82],[{x:-20,z:74},.4,.84],[{x:-19,z:89},.7,.84],[{x:23,z:89.5},-.6,.84]]){const e=new T.Mesh(wgg,W.winMat);e.position.set(p.x,0,p.z);e.rotation.y=ry;e.scale.setScalar(s);scene.add(e);W.wins.push(e)}
 const text=(s,w,h,col,bg)=>{const e=document.createElement('canvas');e.width=1024;e.height=Math.round(1024*h/w);const x=e.getContext('2d'),f=e.height*.62;x.textAlign='center';x.textBaseline='middle';x.font=`800 ${f*1.12}px Baloo,sans-serif`;x.lineJoin='round';x.lineWidth=f*.17;x.strokeStyle=bg;x.strokeText(s,512,e.height*.54,970);x.fillStyle=col;x.fillText(s,512,e.height*.54,970);const t=new T.CanvasTexture(e);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshStandardMaterial({map:t,transparent:true,roughness:.7}))};
 const lab=(s,w,h,x,y,zz,ry,col='#ffe57a',bg='#5d3720')=>{const p=text(s,w,h,col,bg);p.position.set(x,y,zz);p.rotation.y=ry;scene.add(p)};
 lab('RAVİNİN FERMASI',6,1.35,0,3.95,GS.z+.16,0,'#fff3c4');lab('RAVİNİN FERMASI',6,1.35,0,3.95,GS.z-.16,Math.PI,'#fff3c4');lab('MEŞƏ',4.6,1.3,GW.x+.16,3.95,0,1.5708,'#fff3c4');lab('FERMA',4.6,1.3,GW.x-.16,3.95,0,-1.5708,'#fff3c4');
 {const t=(p,ry,lx,lz)=>[p.x+Math.cos(ry)*lx+Math.sin(ry)*lz,p.z-Math.sin(ry)*lx+Math.cos(ry)*lz];let a=t(CLUB,.2,0,4.35);const bd=new m.B().at(a[0],0,a[1],.2,b=>{b.box(5.2,1.15,.2,'#ffcf24',0,4.05,0,{rad:.12})}).mesh();scene.add(bd);a=t(CLUB,.2,0,4.47);lab('OYUN KLUBU',4.9,.95,a[0],4.05,a[1],.2,'#fff','#6a3fc4');a=t(DAIRY,-.1,0,3.36);const de=new m.B().at(a[0],0,a[1],-.1,b=>b.box(1.75,.5,.1,'#3f8fd6',0,2.7,0,{rad:.05})).mesh(m.MW);scene.add(de);a=t(DAIRY,-.1,0,3.43);lab('MƏTBƏX',1.6,.42,a[0],2.7,a[1],-.1,'#fff','#1f5f9e');{const bd=new m.B().box(3,.72,.12,'#a9713f',HOME.x,4.38,HOME.z+5.78,{rad:.07}).mesh(m.MW);scene.add(bd)}lab('RAVİNİN EVİ',2.75,.56,HOME.x,4.38,HOME.z+5.86,0,'#fff3c4','#5d3720');{const e=AS.meta('barn'),z0=e.mx[2]-.12,ry=-.18,p=[BARN.x+Math.sin(ry)*z0,BARN.z+Math.cos(ry)*z0];scene.add(new m.B().at(p[0],0,p[1],ry,b=>b.box(3.3,.95,.14,'#a9713f',0,4.55,0,{rad:.08})).mesh(m.MW));lab('ANBAR',2.9,.74,p[0]+Math.sin(ry)*.09,4.55,p[1]+Math.cos(ry)*.09,ry,'#fff3c4','#5d3720')}lab('BAZAR',2.3,.5,MARKET.x,3.75,MARKET.z+1.47,0,'#7a2f12','#ffe89a')}
 W.blades=AS.mesh('blades');W.blades.material=AS.worldMat(AS.pageOf('blades'));W.blades.position.set(MILL.x,6.1,MILL.z+2.0);scene.add(W.blades);
 // ---------- ot maskası: R yer var, G gül ləkəsi, B rəng çaları
 const MN=q.mask,md=new Uint8Array(MN*MN*4),big=obs.filter(o=>o.r>=.5).concat(PLOTS.map(p=>({x:p.x,z:p.z,r:1.6})));
 for(let j=0;j<MN;j++)for(let i=0;i<MN;i++){const x=(i+.5)/MN*S-HALF,zz=(j+.5)/MN*S-HALF,o=(j*MN+i)*4;let v=ss(2,3.2,pathD(x,zz));if(v>0){if(lk(x,zz)>1.1||(Math.abs(x-HOME.x)<5&&Math.abs(zz-HOME.z)<4)||inField(x,zz,.2)||Math.abs(x+24)<8.6&&Math.abs(zz-48)<6.6)v=0;else for(const e of big){const dx=e.x-x,dz=e.z-zz;if(dx*dx+dz*dz<(e.r+.35)**2){v=0;break}}}md[o]=v*255;md[o+1]=127+60*Math.sin(x*.33+Math.sin(zz*.2)*2)+60*Math.cos(zz*.37+x*.11);md[o+2]=127+120*Math.sin(x*.09+zz*.05)*Math.cos(zz*.11-x*.03);md[o+3]=255}
 const mt=new T.DataTexture(md,MN,MN);mt.magFilter=mt.minFilter=T.LinearFilter;mt.needsUpdate=true;wrap.uM.value=mt;const md0=md.slice();W.maskCircles=l=>{md.set(md0);for(const[x,zz,r]of l){const i0=Math.floor((x-r+HALF)/S*MN),i1=Math.ceil((x+r+HALF)/S*MN),j0=Math.floor((zz-r+HALF)/S*MN),j1=Math.ceil((zz+r+HALF)/S*MN);for(let j=j0;j<=j1;j++)for(let i=i0;i<=i1;i++){const dx=(i+.5)/MN*S-HALF-x,dz=(j+.5)/MN*S-HALF-zz;if(dx*dx+dz*dz<(r+.3)**2)md[(j*MN+i)*4]=0}}mt.needsUpdate=true};
 const field=(g,sway,n,s0,s1)=>{const e=new T.InstancedMesh(g,wrapMat(sway),n);for(let i=0;i<n;i++){O.position.set((sr()-.5)*PW,0,(sr()-.5)*PD);O.rotation.set(0,sr()*6.28,0);O.scale.setScalar(s0+sr()*s1);O.updateMatrix();e.setMatrixAt(i,O.matrix)}e.frustumCulled=false;e.receiveShadow=true;scene.add(e);return e};
 W.fields=[W.grass=field(pl.card3(.55,.62),.16,26000,.5,.62)];for(const col of['#ff5d73','#ffffff','#ffd23f','#b57bff'])W.fields.push(field(m.flower(col),.06,1300,.75,.7));
 // ---------- su
 W.water=new T.Mesh(new T.CircleGeometry(POND.r+.25,64),new T.ShaderMaterial({transparent:true,uniforms:{t:m.time,n:{value:0},s:m.sea,rf:{value:null},rm:{value:new T.Matrix4()},rk:{value:0}},vertexShader:'varying vec2 u;varying vec3 w;void main(){u=uv*2.-1.;w=(modelMatrix*vec4(position,1.)).xyz;gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);}',
  fragmentShader:`varying vec2 u;varying vec3 w;uniform float t,n,rk;uniform vec4 s;uniform sampler2D rf;uniform mat4 rm;
  float hs(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5);}float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hs(i),hs(i+vec2(1.,0.)),f.x),mix(hs(i+vec2(0.,1.)),hs(i+vec2(1.,1.)),f.x),f.y);}
  float ht(vec2 p){return ns(p*1.6+vec2(t*.45,t*.2))*.55+ns(p*3.3-vec2(t*.38,-t*.5))*.3+ns(p*7.1+t*.7)*.15;}
  void main(){float r=length(u);vec2 p=w.xz;float e=.06,h0=ht(p);vec3 N=normalize(vec3((h0-ht(p+vec2(e,0.)))/e*.16,1.,(h0-ht(p+vec2(0.,e)))/e*.16));vec3 V=normalize(cameraPosition-w);
   float dp=smoothstep(1.,.35,r),fr=.05+.95*pow(1.-max(0.,dot(N,V)),4.);
   // dib: qum, işıq torları, dərinlik rəngi
   vec2 q=p+N.xz*.6;float ca=pow(1.-abs(ns(q*2.1+t*.35)*2.-1.),6.)+pow(1.-abs(ns(q*2.7-t*.3+9.)*2.-1.),6.);vec3 c=mix(vec3(.50,.86,.80),vec3(.03,.34,.56),dp);c+=ca*.13*vec3(.9,1.,.85)*(1.-dp*.55);
   vec3 R=reflect(-V,N),sk=mix(vec3(.80,.93,1.),vec3(.32,.62,.95),clamp(R.y,0.,1.));if(rk>.5){vec4 g=rm*vec4(w+vec3(N.x,0.,N.z)*.7,1.);vec2 k=g.xy/g.w*.5+.5;sk=mix(sk,texture2D(rf,k).rgb,.94);fr=max(fr,.30);}
   c=mix(c,sk,clamp(fr*1.35,0.,.9));vec3 L=normalize(vec3(.52,.78,.25));float sp=pow(max(0.,dot(R,L)),160.);c+=vec3(1.,.95,.8)*sp*2.6*(1.-n);
   // sahil köpüyü
   float f=smoothstep(.90,.985,r+.045*(ns(p*3.2+t*.4)-.5))*(.55+.45*sin(t*1.4-r*34.+ns(p*2.)*5.));c=mix(c,vec3(.96,1.,1.),clamp(f,0.,1.)*.75);
   c=mix(c,vec3(.78,.9,.98)-.1*step(.62,h0),s.w*smoothstep(.35,.75,r+.08*sin(u.x*9.+u.y*7.)));c*=mix(vec3(1.),vec3(.28,.36,.62),rk>.5?n*.55:n);gl_FragColor=vec4(c,mix(.97,.82,smoothstep(.8,1.,r)));
  #include <colorspace_fragment>
  }`}));W.water.rotation.x=-Math.PI/2;W.water.position.set(POND.x,-.13,POND.z);scene.add(W.water);
 // günəşdə uçan toz dənələri (ultra)
 {const n=260,g=new T.BufferGeometry(),a=new Float32Array(n*3);for(let i=0;i<n;i++)a.set([sr()*30-15,sr()*7+.3,sr()*26-15],i*3);g.setAttribute('position',new T.BufferAttribute(a,3));W.mote=new T.Points(g,new T.ShaderMaterial({transparent:true,depthWrite:false,blending:T.AdditiveBlending,uniforms:{t:m.time,c:{value:new T.Vector3()},k:{value:0}},vertexShader:'uniform float t;uniform vec3 c;varying float a;void main(){vec3 q=position+vec3(sin(t*.3+position.z)*.8+t*.25,sin(t*.5+position.x*3.)*.3,cos(t*.23+position.x)*.6);q.x=mod(q.x-c.x+15.,30.)-15.+c.x;q.z=mod(q.z-c.z+15.,26.)-15.+c.z;a=.5+.5*sin(t*1.3+position.x*9.);vec4 v=viewMatrix*vec4(q,1.);gl_Position=projectionMatrix*v;gl_PointSize=min(9.,projectionMatrix[1][1]*42./-v.z);}',fragmentShader:'uniform float k;varying float a;void main(){float d=length(gl_PointCoord-.5);gl_FragColor=vec4(1.,.93,.7,smoothstep(.5,.05,d)*a*k);}'}));W.mote.frustumCulled=false;W.mote.visible=false;scene.add(W.mote)}
 // ---------- səma
 const skyMat=new T.ShaderMaterial({side:T.BackSide,depthWrite:false,fog:false,uniforms:{n:{value:0},r:{value:0},t:m.time},vertexShader:'varying vec3 d;void main(){d=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader:`varying vec3 d;uniform float n,r,t;float h(vec3 p){return fract(sin(dot(p,vec3(12.9,78.2,37.7)))*43758.5);}
  void main(){float y=max(0.,d.y);vec3 day=mix(vec3(.80,.94,1.),vec3(.22,.60,.98),pow(y,.55));vec3 sd=normalize(vec3(.45,.5,-.62));float s=max(0.,dot(normalize(d),sd));day+=vec3(1.,.85,.5)*(pow(s,350.)*2.+pow(s,14.)*.32);
  day=mix(day,vec3(.62,.70,.78),r*.75);vec3 ni=mix(vec3(.17,.20,.45),vec3(.03,.04,.17),pow(y,.5));vec3 q=floor(normalize(d)*95.);float st=step(.9965,h(q))*(.6+.4*sin(t*2.+h(q.yzx)*30.));ni+=st;
  float mo=dot(normalize(d),normalize(vec3(-.3,.42,-.75)));ni+=vec3(1.,.96,.8)*smoothstep(.9965,.9972,mo)+vec3(.4,.45,.7)*pow(max(0.,mo),60.)*.5;vec3 col=mix(day,ni,n);if(d.y<-.02)col=mix(col,vec3(.42,.62,.3),.0);gl_FragColor=vec4(col,1.);
  #include <colorspace_fragment>
  }`});W.sky=new T.Mesh(new T.SphereGeometry(330,32,18),skyMat);scene.add(W.sky);
 // səmadan yumşaq ətraf işığı
 {const e=new T.Scene(),g=new T.Mesh(new T.SphereGeometry(50,24,14),new T.ShaderMaterial({side:T.BackSide,vertexShader:'varying vec3 d;void main(){d=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec3 d;void main(){vec3 c=mix(vec3(.75,.9,1.),vec3(.25,.55,.95),max(0.,d.y));c=mix(c,vec3(.35,.5,.18),smoothstep(.02,-.15,d.y));c+=vec3(4.,3.4,2.4)*pow(max(0.,dot(normalize(d),normalize(vec3(.4,.7,.5)))),90.);gl_FragColor=vec4(c,1.);}'}));e.add(g);const p=new T.PMREMGenerator(R);scene.environment=p.fromScene(e,.03).texture;p.dispose()}
 W.cloudMat=new T.MeshStandardMaterial({vertexColors:true,roughness:1,emissive:'#ffffff',emissiveIntensity:.32,fog:false,envMapIntensity:0});
 W.clouds=[];const cg=m.cloudGeo();for(let i=0;i<20;i++){const e=new T.Mesh(cg,W.cloudMat);e.position.set(rnd(-150,130),32+sr()*20,-40-sr()*110+(i%3?0:150));e.scale.setScalar(2+sr()*2.8);e.userData.v=.4+sr()*.6;scene.add(e);W.clouds.push(e)}
 const rb=[];W.bowG=new T.Group();['#ff4d4d','#ff9f2e','#ffe14d','#4cd964','#3fa9ff','#8e5bff'].forEach((col,i)=>{const e=new T.Mesh(new T.TorusGeometry(72-i*1.9,.98,6,60,Math.PI),new T.MeshBasicMaterial({color:col,transparent:true,opacity:0,fog:false,depthWrite:false}));e.position.set(0,-6,-110);W.bowG.add(e);rb.push(e.material)});scene.add(W.bowG);
 const rg=new T.BufferGeometry(),ra=new Float32Array(q.rain*6);for(let i=0;i<q.rain;i++){const x=rnd(-22,22),y=rnd(0,18),zz=rnd(-24,14);ra.set([x,y,zz,x+.05,y+.55,zz],i*6)}rg.setAttribute('position',new T.BufferAttribute(ra,3));W.rain=new T.LineSegments(rg,new T.LineBasicMaterial({color:'#d8efff',transparent:true,opacity:0}));W.rain.frustumCulled=false;W.rain.visible=false;scene.add(W.rain);
 W.flies=['#ff7ab8','#ffb52e','#6cc7ff','#b57bff','#fff27a','#ff9d5c'].map(col=>{const e=m.butterfly(col);e.p=rnd(9);e.c=[rnd(-14,14),rnd(-12,4)];scene.add(e);return e});
 // ---------- evin içi (uzaqda ayrıca otaq)
 const IN=new T.Group();IN.position.set(HOMEIN.x,0,HOMEIN.z);{const e=AS.mesh('room');IN.add(e)}IN.visible=false;scene.add(IN);W.room=IN;const oi=(x,zz,r)=>obsIn.push({x:HOMEIN.x+x,z:HOMEIN.z+zz,r});oi(-6,-3.2,1.7);oi(-6,-1.4,1.5);oi(4.4,-1.8,1.9);oi(-2.4,-4.6,1.1);oi(0,-4.6,1.1);oi(3.2,-4.9,1.1);oi(-6.3,2.3,1);
 // ---------- işıq
 W.sun=new T.DirectionalLight('#fff0cf',3);W.sun.castShadow=true;W.sun.shadow.mapSize.set(q.shadow,q.shadow);const sc2=W.sun.shadow.camera;sc2.left=-25;sc2.bottom=-20;sc2.right=25;sc2.top=27;sc2.near=5;sc2.far=90;W.sun.shadow.bias=-.0009;W.sun.shadow.normalBias=.07;W.sun.shadow.radius=3;scene.add(W.sun,W.sun.target);
 W.hemi=new T.HemisphereLight('#cfeaff','#8fbf63',1);scene.add(W.hemi);scene.fog=new T.Fog('#cdeefc',70,260);
 W.night=W.rainy=W.bow=0;const cA=new T.Color(),D=(l,a,b,t)=>l.copy(cA.set(a)).lerp(cA.set(b),t);
 W.tick=(dt,P,inside)=>{const n=W.night,r=inside?0:W.rainy;m.time.value+=dt;m.wind.value=1+r*1.4;W.blades.rotation.z-=dt*(.7+r);{const g=W.go??-9,y=W.yaw||0;wrap.uP.value.set(P.x+Math.sin(y)*g,P.z+Math.cos(y)*g)};
  skyMat.uniforms.n.value=n;skyMat.uniforms.r.value=r;W.water.material.uniforms.n.value=n;W.sky.position.set(P.x,0,P.z);W.mote.visible=m.fine.value>0&&!inside&&n<.6&&r<.3;W.mote.material.uniforms.c.value.set(P.x,0,P.z);W.mote.material.uniforms.k.value=.5*(1-n)*(1-r);W.bowG.position.set(P.x*.7,0,P.z*.8);
  W.sun.intensity=(3.3-1.7*r-.6*m.sea.value.x)*(1-n)+1.35*n;D(W.sun.color,'#ffe6b0','#8fa8ff',n);W.hemi.intensity=(.3+.1*r)*(1-n)+1.5*n+(inside?.35:0);D(W.hemi.color,'#d6ecff','#8494e6',n);D(W.hemi.groundColor,inside?'#f0c48e':'#8fbf63','#2c3a63',n);scene.environmentIntensity=.62*(1-n)*(1-r*.4)+.1;
  D(scene.fog.color,'#cdeefc','#2b3270',n);if(r)scene.fog.color.lerp(cA.set('#a9bccb'),r*.7*(1-n));W.winMat.opacity=n*.8;for(const e of W.wins)e.visible=n>.03;W.cloudMat.emissiveIntensity=.32*(1-n)*(1-r*.7);
  W.sun.target.position.set(P.x,0,P.z-3);W.sun.position.set(P.x+19*(inside?.3:1),29,P.z+9);
  for(const e of W.clouds){e.position.x+=e.userData.v*dt;if(e.position.x>165)e.position.x=-165}W.rainbow=rb;rb.forEach(x=>x.opacity=W.bow*.55);
  W.sv??=[0,0,1,0];{const q=[[0,0,1,0],[0,0,0,0],[0,1,0,0],[1,0,0,1]][W.season||0],v=m.sea.value,e=W.snap?1:1-Math.exp(-dt*.9);W.snap=0;v.set(v.x+(q[0]-v.x)*e,v.y+(q[1]-v.y)*e,v.z+(q[2]-v.z)*e,v.w+(q[3]-v.w)*e);const cs=Math.max(.01,1-v.x*1.25);for(const e of W.crops){e.visible=cs>.05;e.scale.y=cs}}W.rain.visible=r>.02;if(r>.02){W.rain.material.opacity=r*.6;W.rain.position.set(P.x,0,P.z);const a=ra;for(let i=1;i<a.length;i+=6){a[i]-=dt*17;if(a[i]<0)a[i]+=18;a[i+3]=a[i]+.55}rg.attributes.position.needsUpdate=true}
  for(const e of W.flies){e.visible=n<.5&&r<.3&&!inside&&m.sea.value.x<.3;const t=e.p+=dt;if(Math.abs(e.c[0]-P.x)>20||Math.abs(e.c[1]-P.z)>18){e.c=[P.x+rnd(-15,15),P.z+rnd(-15,3)];}const x=e.c[0]+Math.sin(t*.5)*4+Math.sin(t*1.3),zz=e.c[1]+Math.cos(t*.37)*4;e.rotation.y=Math.atan2(x-e.position.x,zz-e.position.z);e.position.set(x,1.3+Math.sin(t*2)*.4,zz);const f=Math.sin(t*16)*.9;e.w[0].rotation.z=-f;e.w[1].rotation.z=f}};
 return W}
