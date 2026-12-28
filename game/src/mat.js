import * as T from 'three';
export const time={value:0},wind={value:1},cut={value:new T.Vector4(0,0,-1,0)};
// bütün modellər bir materialı paylaşır (təpə rəngləri) — planşetdə az çəkiliş çağırışı üçün
// fəsillər: x qar, y payız, z yaz çiçəyi, w buz
export const sea={value:new T.Vector4(0,0,1,0)};
// ümumi rəng tonu: isti və doyğun
T.ShaderChunk.tonemapping_fragment+=`
 {float gl0=dot(gl_FragColor.rgb,vec3(.3,.59,.11));gl_FragColor.rgb=max(vec3(0.),mix(vec3(gl0),gl_FragColor.rgb,1.03))*vec3(1.03,1.0,.96);}`;
export function mat(o={},sway=0,kind=''){const m=new T.MeshStandardMaterial({vertexColors:true,roughness:.78,metalness:0,...o});
 m.onBeforeCompile=s=>{s.uniforms.uT=time;s.uniforms.uW=wind;s.uniforms.uC=cut;s.uniforms.uS=sea;
  if(sway)s.vertexShader='uniform float uT,uW;uniform vec4 uS;varying vec3 oP;varying float vH;\n'+s.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
   oP=position;
   vec4 ip=vec4(0.,0.,0.,1.);
   #ifdef USE_INSTANCING
   ip=instanceMatrix*ip;
   #endif
   float sw=sin(uT*1.7+ip.x*.35+ip.z*.27)+.5*sin(uT*3.9+ip.x*.9);
   float hh=max(0.,position.y);transformed.x+=sw*uW*hh*${sway.toFixed(3)};transformed.z+=sw*uW*hh*${(sway*.5).toFixed(3)};
   ${kind==='tree'?`vH=fract(sin(dot(floor(ip.xz*3.),vec2(12.9,78.2)))*43758.5);`:''}`);
  s.fragmentShader='uniform vec4 uC,uS;'+(sway?'varying vec3 oP;varying float vH;':'')+'\n'+s.fragmentShader.replace('#include <normal_fragment_maps>',kind?`#include <normal_fragment_maps>
 ${kind==='tree'||kind==='bush'?`float gr=smoothstep(.0,.05,diffuseColor.g-diffuseColor.r),lu=dot(diffuseColor.rgb,vec3(.3,.6,.1));
 ${kind==='tree'?`vec3 au=vH<.34?vec3(1.9,.62,.10):vH<.68?vec3(1.9,1.05,.14):vec3(1.6,.26,.12);diffuseColor.rgb=mix(diffuseColor.rgb,au*lu*1.5,uS.y*gr);if(vH<.3)diffuseColor.rgb=mix(diffuseColor.rgb,vec3(2.2,.82,1.25)*(lu*1.0+.13),uS.z*gr*.92);`:''}diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.5,.55,.5)*(lu+.25),uS.x*gr*.55);`:''}float sn=uS.x*smoothstep(.3,.72,dot(normal,normalize((viewMatrix*vec4(0.,1.,0.,0.)).xyz))${kind==='tree'||kind==='bush'||kind==='pine'?'+.22':''});diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.9,.95,1.),sn);`:'#include <normal_fragment_maps>').replace('#include <clipping_planes_fragment>',`#include <clipping_planes_fragment>
   if(uC.w>0.&&vViewPosition.z<uC.z-${sway?'1.1':'2.6'}){vec2 cq=-vViewPosition.xy/vViewPosition.z-uC.xy/uC.z;float cf=smoothstep(uC.w*.55,uC.w,length(cq));
    if(cf<fract(52.9829189*fract(dot(floor(gl_FragCoord.xy),vec2(.06711056,.00583715))))*.96+.03)discard;}`).replace('#include <normal_fragment_begin>',o.alphaTest?'#include <normal_fragment_begin>\nnormal=normalize(vNormal);':'#include <normal_fragment_begin>').replace('#include <opaque_fragment>',`float rim=pow(1.-saturate(dot(normal,normalize(vViewPosition))),3.);
   outgoingLight+=rim*${o.map?'.16':'.28'}*(diffuseColor.rgb+.12);
   #include <opaque_fragment>`)};
 m.customProgramCacheKey=()=>'c'+sway+kind+(o.alphaTest?'a':'')+(o.map?'m':'');return m}
