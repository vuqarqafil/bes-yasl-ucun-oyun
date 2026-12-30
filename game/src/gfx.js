// 14.0: qrafika səviyyələri. Ultra: HDR + 4x MSAA, künc kölgəsi (AO), parıltı, uzaq fon yumşalması, bulud kölgələri, gölün güzgü əksi
import * as T from 'three';
import * as m from './models.js';
const VS='varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}';
const POS=`uniform sampler2D tD;uniform vec2 px;uniform vec4 pj;uniform vec2 nf;varying vec2 v;
float vz(float d){return nf.x*nf.y/((nf.y-nf.x)*d-nf.y);}
vec3 vp(vec2 u){float z=vz(texture2D(tD,u).x);return vec3((u*2.-1.)*pj.xy*-z,z);}`;
const mk=(fragmentShader,uniforms,o={})=>new T.ShaderMaterial({vertexShader:VS,fragmentShader,uniforms,depthTest:false,depthWrite:false,toneMapped:false,...o});
export const LV=[['auto','Avto'],['1','Sürətli'],['2','Gözəl'],['3','Ultra']];
export function initGfx({R,scene,cam,W,strong,get,force,mem}){
 const quad=new T.Mesh(new T.PlaneGeometry(2,2)),qc=new T.OrthographicCamera(-1,1,1,-1,0,1),qs=new T.Scene();quad.frustumCulled=false;qs.add(quad);qs.matrixWorldAutoUpdate=false;
 const pass=(mt,to)=>{quad.material=mt;R.setRenderTarget(to);R.render(qs,qc)};
 const D={value:null},pj={value:new T.Vector4()},nf={value:new T.Vector2()},px={value:new T.Vector2()},C={value:null};
 // künc kölgəsi: yarım ölçüdə, dərinlikdən
 const ao=mk(POS+`uniform float sc;void main(){float d0=texture2D(tD,v).x;if(d0>=1.){gl_FragColor=vec4(1.);return;}
  vec3 P=vp(v),a=vp(v+vec2(px.x,0.))-P,b=P-vp(v-vec2(px.x,0.)),c=vp(v+vec2(0.,px.y))-P,e=P-vp(v-vec2(0.,px.y));vec3 N=normalize(cross(abs(a.z)<abs(b.z)?a:b,abs(c.z)<abs(e.z)?c:e));
  float R=.95,r2=R*R,s=0.,k=min(.16,sc*R/-P.z),an=fract(52.9829189*fract(dot(floor(gl_FragCoord.xy),vec2(.06711056,.00583715))))*6.283;
  for(int i=0;i<12;i++){float q=(float(i)+.5)/12.,t=an+float(i)*2.4;vec3 V=vp(v+vec2(cos(t)*px.x/px.y,sin(t))*k*sqrt(q)*q)-P;float vv=dot(V,V),f=max(0.,r2-vv);s+=f*f*f*max(0.,(dot(V,N)-.02-.0012*-P.z)/(vv+.01));}
  gl_FragColor=vec4(max(0.,1.-s*1.9/(r2*r2*r2*12.)*R));}`,{tD:D,px:{value:new T.Vector2()},pj,nf,sc:{value:1}});
 const bl=mk(POS+`uniform sampler2D tA;uniform vec2 dr;void main(){float z=vz(texture2D(tD,v).x),s=texture2D(tA,v).r*.24,w=.24;for(int i=-3;i<=3;i++){if(i==0)continue;vec2 u=v+dr*float(i);float q=vz(texture2D(tD,u).x),k=exp(-float(i*i)*.14)*.24*max(0.,1.-abs(q-z)*3.);s+=texture2D(tA,u).r*k;w+=k;}gl_FragColor=vec4(s/w);}`,{tD:D,tA:{value:null},dr:{value:new T.Vector2()},px,pj,nf});
 // parıltı zənciri
 const dn=mk(`uniform sampler2D t;uniform vec2 p;uniform float f;varying vec2 v;vec3 s(vec2 o){vec3 c=min(texture2D(t,v+o*p).rgb,vec3(24.));return f>0.?c/(1.+max(c.r,max(c.g,c.b))*.35):c;}
  void main(){vec3 c=s(vec2(0.))*.25+(s(vec2(-1.,-1.))+s(vec2(1.,-1.))+s(vec2(-1.,1.))+s(vec2(1.,1.)))*.1+(s(vec2(-2.,0.))+s(vec2(2.,0.))+s(vec2(0.,-2.))+s(vec2(0.,2.)))*.0875;gl_FragColor=vec4(c,1.);}`,{t:{value:null},p:{value:new T.Vector2()},f:{value:0}});
 const up=mk(`uniform sampler2D t;uniform vec2 p;varying vec2 v;void main(){vec3 c=vec3(0.);for(int x=-1;x<=1;x++)for(int y=-1;y<=1;y++)c+=texture2D(t,v+vec2(x,y)*p).rgb*(x==0?2.:1.)*(y==0?2.:1.);gl_FragColor=vec4(c/16.,.55);}`,{t:{value:null},p:{value:new T.Vector2()}},{transparent:true,blending:T.NormalBlending});
 // son mərhələ
 const fin=mk(POS+`uniform sampler2D tC,tA,tB,tF;uniform mat4 iv;uniform float t,ex,day,cl,fz,dof,nt;uniform vec3 cp;
  float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5);}float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1.,0.)),f.x),mix(h(i+vec2(0.,1.)),h(i+vec2(1.,1.)),f.x),f.y);}
  vec3 neu(vec3 c){c*=ex;float x=min(c.r,min(c.g,c.b)),o=x<.08?x-6.25*x*x:.04;c-=o;float p=max(c.r,max(c.g,c.b));if(p<.76)return c;float d=.24,n=1.-d*d/(p+d-.76);c*=n/p;return mix(c,vec3(n),1.-1./(.15*(p-n)+1.));}
  void main(){float d=texture2D(tD,v).x;vec3 c=texture2D(tC,v).rgb;
   // yüngül itiləmə
   vec3 a=texture2D(tC,v+vec2(px.x,0.)).rgb,b=texture2D(tC,v-vec2(px.x,0.)).rgb,e=texture2D(tC,v+vec2(0.,px.y)).rgb,g=texture2D(tC,v-vec2(0.,px.y)).rgb,mn=min(c,min(min(a,b),min(e,g))),mx=max(c,max(max(a,b),max(e,g)));vec3 s=clamp(c+(c*4.-a-b-e-g)*.16,mn,mx);
   float z=-vz(d),far=dof*smoothstep(fz*1.7,fz*4.2,z)*step(d,.99999);c=mix(s,texture2D(tF,v).rgb,far*.85);
   if(d<1.){float o=texture2D(tA,v).r;c*=mix(vec3(1.),mix(vec3(.30,.26,.34),vec3(1.),o),.86);
    vec3 w=(iv*vec4(vec3((v*2.-1.)*pj.xy*z,-z),1.)).xyz;float n=ns(w.xz*.045+t*vec2(.035,.012))*.65+ns(w.xz*.11+t*vec2(.05,.02))*.35;c*=mix(vec3(1.),vec3(.70,.76,.88),smoothstep(.52,.72,n)*cl);}
   vec3 q=texture2D(tB,v).rgb;c=mix(c,q,.07+.05*nt)+max(vec3(0.),q-.85)*(.35+.5*nt);
   c=neu(max(c,0.));float l=dot(c,vec3(.3,.59,.11));c=mix(vec3(l),c,1.09);c=mix(c,c*c*(3.-2.*c),.16);c*=mix(vec3(1.),vec3(1.025,1.,.965),day);
   vec2 r=v-.5;c*=1.-dot(r,r)*.34;c=clamp(c,0.,1.);c=mix(c*12.92,1.055*pow(c,vec3(.41667))-.055,step(.0031308,c));gl_FragColor=vec4(c+(h(gl_FragCoord.xy+fract(t)*61.)-.5)/255.,1.);}`,
  {tD:D,tC:C,tA:{value:null},tB:{value:null},tF:{value:null},px,pj,nf,iv:{value:new T.Matrix4()},t:m.time,ex:{value:.93},day:{value:1},cl:{value:0},fz:{value:15},dof:{value:1},nt:{value:0},cp:{value:new T.Vector3()}});
 let rt=null,a1,a2,ch=[],bw=0,bh=0;const H=(w,h,o={})=>new T.WebGLRenderTarget(Math.max(1,w|0),Math.max(1,h|0),{type:T.HalfFloatType,depthBuffer:false,minFilter:T.LinearFilter,magFilter:T.LinearFilter,...o});
 function free(){if(!rt)return;rt.depthTexture.dispose();[rt,a1,a2,...ch].forEach(e=>e.dispose());rt=null;ch=[];bw=0}
 const vs=new T.Vector2();function alloc(){R.getDrawingBufferSize(vs);if(rt&&vs.x===bw&&vs.y===bh)return;free();bw=vs.x;bh=vs.y;rt=H(bw,bh,{depthBuffer:true,samples:G.ms,depthTexture:new T.DepthTexture(bw,bh,T.UnsignedIntType)});const A={type:T.UnsignedByteType,format:T.RedFormat};a1=H(bw/2,bh/2,A);a2=H(bw/2,bh/2,A);for(let i=1;i<=6;i++)ch.push(H(bw/2**i,bh/2**i))}
 // gölün güzgü əksi
 const mc=new T.PerspectiveCamera(),mt=H(768,768,{depthBuffer:true}),pl=new T.Plane(),q4=new T.Vector4(),v3=new T.Vector3(),mM=new T.Matrix4();const wu=W.water.material.uniforms;wu.rf={value:mt.texture};wu.rm={value:mM};wu.rk={value:0};
 function mirror(){const w=W.water.position,g=G.on&&G.rf&&!W.room.visible&&Math.hypot(W.sky.position.x-w.x,W.sky.position.z-w.z)<26;wu.rk.value=g?1:0;if(!g)return;const y=w.y;
  // kameranı su səthinə görə çevir
  mc.projectionMatrix.copy(cam.projectionMatrix);mc.matrixAutoUpdate=false;const S=new T.Matrix4().set(1,0,0,0, 0,-1,0,2*y, 0,0,1,0, 0,0,0,1);mc.matrixWorld.multiplyMatrices(S,cam.matrixWorld).multiply(new T.Matrix4().makeScale(1,-1,1));mc.matrixWorldInverse.copy(mc.matrixWorld).invert();mc.projectionMatrix.elements[5]*=1;mM.multiplyMatrices(mc.projectionMatrix,mc.matrixWorldInverse);
  mc.projectionMatrixInverse.copy(mc.projectionMatrix).invert();pl.set(v3.set(0,1,0),-y+.02);const hid=[W.water,...W.fields,...W.clouds].filter(o=>o.visible);hid.forEach(o=>o.visible=false);const cw=m.cut.value.w,su=R.shadowMap.autoUpdate;m.cut.value.w=0;R.shadowMap.autoUpdate=false;const wa=mc.matrixWorldAutoUpdate;mc.matrixWorldAutoUpdate=false;R.clippingPlanes=[pl];R.setRenderTarget(mt);R.clear();R.render(scene,mc);R.setRenderTarget(null);R.clippingPlanes=[];R.shadowMap.autoUpdate=su;m.cut.value.w=cw;hid.forEach(o=>o.visible=true)}
 const G={on:false,lv:2,ms:4,rf:1,dpr:1,
  tier(){const s=force||get()||'auto';return s==='auto'?(mem()||{}).l||3:+s},auto:()=>!force&&(get()||'auto')==='auto',
  apply(){const l=G.lv=G.tier(),p=innerWidth*innerHeight,dv=devicePixelRatio||1;G.on=l===3;G.rf=1;G.ms=strong?4:2;G.dpr=l===3?Math.max(1,Math.min(dv,3,Math.sqrt((strong?3.3e6:1.5e6)/p))):l===2?Math.min(dv,strong?2.2:1.75):Math.min(dv,1.2);R.setPixelRatio(G.dpr);
   const s=[0,1024,strong?3072:2048,4096][l],sh=W.sun.shadow;if(sh.mapSize.x!==s){sh.mapSize.set(s,s);if(sh.map){sh.map.dispose();sh.map=null}}sh.radius=l===3?4.2:3;if(!R.shadowMap.enabled){R.shadowMap.enabled=true;W.sun.castShadow=true;scene.traverse(o=>o.material&&(o.material.needsUpdate=true))}
   if(G.auto()&&mem()){const q=mem();if(q.d<G.dpr){G.dpr=q.d;R.setPixelRatio(q.d)}if(l===3){G.rf=q.r;G.ms=q.m}}W.grass.count=[0,2600,strong?14000:7000,W.grass.instanceMatrix.count][l];W.fields.slice(1).forEach(f=>f.count=[0,110,strong?800:380,f.instanceMatrix.count][l]);m.fine.value=l===3?1:0;W.mote.visible=false;if(!G.on)free();document.body.classList.toggle('ultra',G.on);G.n=0},
  // kadr sürəti az olanda addım-addım yüngülləşir
  keep(){if(G.auto())mem({l:G.lv,d:G.dpr,r:G.rf,m:G.ms})},
  slow(f){if(f>=(G.lv===3?33:40)){G.bad=0;return}if((G.bad=(G.bad||0)+1)<2)return;G.n++;setTimeout(G.keep,0);if(G.lv===3){if(f<14&&G.auto()){G.lv=2;G.on=false;free();G.dpr=Math.min(G.dpr,1.5);R.setPixelRatio(G.dpr);W.grass.count=7000;document.body.classList.remove('ultra');m.fine.value=0;W.sun.shadow.radius=3}else if(G.dpr>1.6){G.dpr=Math.max(1.5,G.dpr*.85);R.setPixelRatio(G.dpr)}else if(G.rf){G.rf=0;W.grass.count=14000}else if(G.ms===4){G.ms=2;free()}else if(G.auto()){G.lv=2;G.on=false;free();document.body.classList.remove('ultra');m.fine.value=0;W.sun.shadow.radius=3}else if(G.dpr>1.1){G.dpr=Math.max(1,G.dpr*.85);R.setPixelRatio(G.dpr)}return}
   if(G.dpr>.8){G.dpr=Math.max(.8,G.dpr*.85);R.setPixelRatio(G.dpr);W.grass.count=Math.max(1500,Math.floor(W.grass.count*.8))}else if(f<26&&R.shadowMap.enabled){R.shadowMap.enabled=false;W.sun.castShadow=false;scene.traverse(o=>o.material&&(o.material.needsUpdate=true))}},
  render(c=cam,o={}){const sc=o.scene||scene;if(!G.on){wu.rk.value=0;R.setRenderTarget(null);R.render(sc,c);return}alloc();if(c===cam&&!o.scene)mirror();R.setRenderTarget(rt);R.render(sc,c);D.value=rt.depthTexture;C.value=rt.texture;px.value.set(1/bw,1/bh);nf.value.set(c.near,c.far);const e=c.projectionMatrix.elements;pj.value.set(1/e[0],1/e[5],0,0);
   ao.uniforms.px.value.set(2/bw,2/bh);ao.uniforms.sc.value=e[5]*.5;pass(ao,a1);bl.uniforms.tA.value=a1.texture;bl.uniforms.dr.value.set(2/bw,0);pass(bl,a2);bl.uniforms.tA.value=a2.texture;bl.uniforms.dr.value.set(0,2/bh);pass(bl,a1);
   let s=rt.texture,w=bw,h=bh;ch.forEach((t,i)=>{dn.uniforms.t.value=s;dn.uniforms.p.value.set(1/w,1/h);dn.uniforms.f.value=i?0:1;pass(dn,t);s=t.texture;w=t.width;h=t.height});const ac=R.autoClear;R.autoClear=false;for(let i=ch.length-1;i>1;i--){up.uniforms.t.value=ch[i].texture;up.uniforms.p.value.set(1/ch[i].width,1/ch[i].height);pass(up,ch[i-1])}R.autoClear=ac;
   const u=fin.uniforms;u.tA.value=a1.texture;u.tB.value=ch[1].texture;u.tF.value=ch[0].texture;u.iv.value.copy(c.matrixWorld);u.ex.value=R.toneMappingExposure;const nn=o.night??W.night;u.nt.value=nn;u.day.value=1-nn;u.cl.value=(o.in||W.room.visible)?0:(1-W.night)*(1-W.rainy)*.75;u.fz.value=o.focus||16;u.dof.value=o.dof??1;pass(fin,null)},
  info:()=>({lv:G.lv,on:G.on,dpr:+G.dpr.toFixed(2),ms:G.ms,rf:G.rf,bw,bh,shadow:W.sun.shadow.mapSize.x,grass:W.grass.count})};
 return G}
