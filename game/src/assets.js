// Blender-də hazırlanmış modellər: həndəsə bir faylda, fakturalar webp
import * as T from 'three';
import {mat} from './mat.js';
let M={},buf;const tex={},G={},MT={};
export async function load(prog){
 const[j,b]=await Promise.all([fetch('art/a.json').then(r=>r.json()),fetch('art/a.bin').then(r=>r.arrayBuffer())]);M=j;buf=b;
 const L=[...new Set(Object.entries(M).filter(([,m])=>!m.p).map(([n])=>n).concat(Object.values(M).filter(m=>m.p).map(m=>m.p),['leaf','pine','grass','wheat','lav','corn']))];let k=0;
 await Promise.all([0,1,2,3,4,5].map(async()=>{while(L.length){const n=L.pop();try{const r=await fetch('art/'+n+'.webp');if(!r.ok)throw 0;const im=await createImageBitmap(await r.blob(),{premultiplyAlpha:'none',colorSpaceConversion:'none'}),t=new T.Texture(im);t.flipY=false;t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;t.generateMipmaps=true;t.minFilter=T.LinearMipmapLinearFilter;t.needsUpdate=true;tex[n]=t}catch(e){console.error('art '+n)}prog&&prog(++k)}}))}
export const has=n=>!!M[n],texOf=n=>tex[n];
export function geo(n){if(G[n])return G[n];const m=M[n],g=new T.BufferGeometry(),v=m.v;let o=m.o;const al=q=>o+=q+(4-q%4)%4,P=new Uint16Array(buf,o,v*3);al(v*6);const U=new Uint16Array(buf,o,v*2);al(v*4);const I=new Uint16Array(buf,o,m.i);al(m.i*2);const N=new Int8Array(buf,o,v*4);al(v*4);
 const p=new Float32Array(v*3);for(let i=0;i<v*3;i++){const k=i%3;p[i]=m.mn[k]+(m.mx[k]-m.mn[k])*P[i]/65535}g.setAttribute('position',new T.BufferAttribute(p,3));const u=new Float32Array(v*2);for(let i=0;i<v*2;i++)u[i]=U[i]/65535;g.setAttribute('uv',new T.BufferAttribute(u,2));const q=new Float32Array(v*3);for(let i=0;i<v;i++)for(let k=0;k<3;k++)q[i*3+k]=N[i*4+k]/127;g.setAttribute('normal',new T.BufferAttribute(q,3));g.setIndex(new T.BufferAttribute(I.slice(),1));
 if(m.b){g.setAttribute('skinIndex',new T.BufferAttribute(new Uint8Array(buf,o,v*4).slice(),4));al(v*4);g.setAttribute('skinWeight',new T.BufferAttribute(new Uint8Array(buf,o,v*4).slice(),4,true))}g.computeBoundingSphere();return G[n]=g}
export const matOf=n=>MT[n]??=mat({map:tex[M[n].p||n],vertexColors:false,roughness:.72},0,'');
const WT={};export const worldMat=p=>WT[p]??=mat({map:tex[p],vertexColors:false,roughness:.75},0,'w');export const pageOf=n=>M[n].p;
export function mesh(n,cast=true){const e=new T.Mesh(geo(n),matOf(n));e.castShadow=cast;e.receiveShadow=true;return e}
// sümüklü model: sümüklər adi obyekt kimi fırladılır (köhnə hərəkət kodu işləyir)
export function skin(n,root,bones){const m=M[n],bs=bones||m.b.map(([,,p])=>{const b=new T.Bone();b.position.set(...p);return b});if(!bones)m.b.forEach(([,q,p],i)=>{if(q===null)root.add(bs[i]);else{const o=m.b[q][2];bs[i].position.set(p[0]-o[0],p[1]-o[1],p[2]-o[2]);bs[q].add(bs[i])}});
 const e=new T.SkinnedMesh(geo(n),matOf(n));e.castShadow=e.receiveShadow=true;const inv=m.b.map(([,,p])=>new T.Matrix4().makeTranslation(-p[0],-p[1],-p[2]));e.bind(new T.Skeleton(bs,inv),new T.Matrix4());const s=e.geometry.boundingSphere;e.boundingSphere=new T.Sphere(s.center.clone(),s.radius*1.35);e.boundingBox=new T.Box3().setFromBufferAttribute(e.geometry.attributes.position);const N={};m.b.forEach((b,i)=>N[b[0]]=bs[i]);return{e,bs,N}}
export const meta=n=>M[n];
