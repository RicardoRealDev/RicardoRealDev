import * as T from 'three';
import {TTFLoader} from 'three/addons/loaders/TTFLoader.js';
import {FontLoader} from 'three/addons/loaders/FontLoader.js';
import {TextGeometry} from 'three/addons/geometries/TextGeometry.js';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';
import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';
import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';
import {OutputPass} from 'three/addons/postprocessing/OutputPass.js';
const q=new URLSearchParams(location.search),W=+q.get('w')||1280,H=Math.round(W*.62/2)*2,SS=+q.get('ss')||1.5;

const TECH=[ // nome, cor, coluna, linha, letra
['JavaScript','#FFD52E',0,0,0],['React','#2BD4F0',1,0,1],['Next.js','#F2F2EA',2,0,5],['Supabase','#3DF0A0',3,0,7],['IA (LLMs)','#B07BFF',4,0,8],['Python','#FF9130',5,0,10],
['TypeScript','#3F86FF',0,1,2],['Three.js','#FF7FC0',1,1,3],['Tailwind','#E8B98A',2,1,4],['MongoDB','#FF5443',3,1,6],['Flask','#C6F03E',4,1,9]];
// ordem de entrada, com ritmo que acelera
const ORDER=[6,0,1,7,8,2,9,3,4,10,5];const START=[];{let t=.3,g=.8;for(const k of ORDER){START[k]=t;t+=g;g=Math.max(.32,g*.84)}}
const PROJ=[ // competência, projeto, tecnologias
['Aplicações web','Quórum Digital',['React','TypeScript','Tailwind','Supabase']],
['Aplicações web','SIGAR',['React','TypeScript','Tailwind','Supabase']],
['Aplicações web','FlashClip',['JavaScript','Three.js','Supabase']],
['IA aplicada','Almoxá',['IA (LLMs)','React','TypeScript','Tailwind','Supabase']],
['IA aplicada','Garimpo de figures',['IA (LLMs)','React','TypeScript']],
['IA aplicada','Corretor de provas',['IA (LLMs)','Python']],
['Automação e dados','Bot de DM',['Next.js','React','TypeScript','Supabase']],
['Automação e dados','FOPAG Importer',['Python','Flask']],
['Automação e dados','Catálogo Aprenda+',['Python','MongoDB']]];
const FPS=30,FULL=Math.max(...START)+1.15,SHOW=FULL+1.6,PER=1.5,END=SHOW+PER*PROJ.length,EJECT=END+.95,DUR=Math.ceil((EJECT+1.85)*FPS)/FPS;
const TXT='#F1F5EC';
// quanto cada tecnologia está em uso no instante t (0 a 1), com transição entre projetos
function usage(name,t){let v=0;PROJ.forEach((p,i)=>{if(p[2].includes(name)){const a=SHOW+i*PER,prev=i>0&&PROJ[i-1][2].includes(name),next=i<PROJ.length-1&&PROJ[i+1][2].includes(name);
 v=Math.max(v,(prev?(t>=a?1:0):ss(a,a+.22,t))*(next?(t<a+PER?1:0):1-ss(a+PER-.05,a+PER+.2,t)))}});return v}
const PY0=-.72,cx=(c,r)=>-5+c*2+(r?1:0),ry=r=>r?-2.24:-1.2;
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ss=(a,b,x)=>{x=clamp((x-a)/(b-a));return x*x*(3-2*x)},mix=(a,b,k)=>a+(b-a)*k;
const rnd=s=>{const x=Math.sin(s*127.1+311.7)*43758.5453;return x-Math.floor(x)};

const R=new T.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});R.setSize(W,H);R.setPixelRatio(SS);
R.shadowMap.enabled=true;R.shadowMap.type=T.PCFShadowMap;R.toneMapping=T.NeutralToneMapping;R.toneMappingExposure=1.0;document.body.append(R.domElement);
const S=new T.Scene();S.background=new T.Color('#050d0b');
const pm=new T.PMREMGenerator(R);S.environment=pm.fromScene(new RoomEnvironment(),.04).texture;S.environmentIntensity=.32;
const cam=new T.PerspectiveCamera(30,W/H,.1,60);
const key=new T.SpotLight('#fff0d8',420,40,.5,.6,2);key.position.set(-6.5,8,11);key.target.position.set(0,-.3,0);key.castShadow=true;key.shadow.mapSize.set(4096,4096);key.shadow.radius=5;key.shadow.bias=-.0004;key.shadow.normalBias=.02;key.shadow.camera.near=5;key.shadow.camera.far=30;S.add(key,key.target);
const rim=new T.DirectionalLight('#8fd8ff',.5);rim.position.set(8,-3,5);S.add(rim);

const font=new FontLoader().parse(new TTFLoader().parse(await(await fetch('cond.ttf')).arrayBuffer()));await document.fonts.load('40px Semi');
const M=(o)=>new T.MeshPhysicalMaterial(o),add=(g,m,x=0,y=0,z=0,p=S,sh=1)=>{const o=new T.Mesh(g,m);o.position.set(x,y,z);o.castShadow=!!sh;o.receiveShadow=true;p.add(o);return o};
function rr(w,h,r){const s=new T.Shape(),x=-w/2,y=-h/2;s.moveTo(x+r,y);s.lineTo(x+w-r,y);s.absarc(x+w-r,y+r,r,-Math.PI/2,0);s.lineTo(x+w,y+h-r);s.absarc(x+w-r,y+h-r,r,0,Math.PI/2);s.lineTo(x+r,y+h);s.absarc(x+r,y+h-r,r,Math.PI/2,Math.PI);s.lineTo(x,y+r);s.absarc(x+r,y+r,r,Math.PI,1.5*Math.PI);return s}
// fundo e placa
add(new T.PlaneGeometry(40,24),M({color:'#0a1f1a',roughness:.9}),0,0,-1.1);
const PW=12.5,PH=7.4;
const cv=document.createElement('canvas');cv.width=4096;cv.height=Math.round(4096*PH/PW);const c2=cv.getContext('2d'),u=4096/PW,X=x=>(x+PW/2)*u,Y=y=>(PH/2-(y-PY0))*u;
c2.fillStyle='#17493f';c2.fillRect(0,0,cv.width,cv.height);
c2.strokeStyle='#0e332c';c2.lineWidth=.035*u;c2.beginPath();c2.moveTo(X(-5.95),Y(-.62));c2.lineTo(X(5.95),Y(-.62));c2.stroke();
c2.fillStyle='#F1F5EC';c2.font=`${33*u/100}px Semi`;c2.textBaseline='middle';c2.textAlign='center';
for(const[n,c,k,r]of TECH){c2.fillText(n,X(cx(k,r)),Y(ry(r)-.5));c2.strokeStyle=c;c2.lineWidth=.045*u;c2.beginPath();c2.arc(X(cx(k,r)),Y(ry(r)),.285*u,0,7);c2.stroke()}
const tx=new T.CanvasTexture(cv);tx.colorSpace=T.SRGBColorSpace;tx.anisotropy=16;tx.repeat.set(1/PW,1/PH);tx.offset.set(.5,.5);
const plateM=M({map:tx,roughness:.52,metalness:.15,clearcoat:.25,clearcoatRoughness:.5});
add(new T.ExtrudeGeometry(rr(PW,PH,.28),{depth:.3,bevelEnabled:true,bevelSize:.05,bevelThickness:.05,bevelSegments:4,curveSegments:16}),[plateM,M({color:'#123a32',roughness:.4,metalness:.4})],0,PY0,-.35);
const steel=M({color:'#c9cfcb',metalness:1,roughness:.38}),black=M({color:'#050706',roughness:.6}),dark=M({color:'#20302b',metalness:.8,roughness:.35});
for(const x of[-5.93,5.93])for(const y of[-4.08,2.64]){const s=add(new T.CylinderGeometry(.13,.14,.08,32),steel,x,y,.03);s.rotation.x=Math.PI/2;const b=add(new T.BoxGeometry(.2,.035,.03),black,x,y,.07);b.rotation.z=x*y*.21}
function jack(x,y){const n=add(new T.CylinderGeometry(.2,.21,.1,6),steel,x,y,.05);n.rotation.set(Math.PI/2,rnd(x*3+y)*3,0);const t=add(new T.TorusGeometry(.135,.035,12,32),steel,x,y,.1);const h=add(new T.CircleGeometry(.12,32),black,x,y,.106,S,0)}
// letras
const word='RICARDO REAL',letters=[];let wx=0;let EM=1;const res=font.data.resolution;let scale=EM/res,adv=ch=>font.data.glyphs[ch].ha*scale;
const total=[...word].reduce((a,ch)=>a+(ch==' '?.34:adv(ch)+.055),0);EM=11.55/total;scale=EM/res;const G=.055*EM,SP=.34*EM;wx=-11.55/2;console.log('EM',EM);
const WARM=new T.Color('#FFE3AE');
for(const ch of word){if(ch==' '){wx+=SP;continue}
 const g=new TextGeometry(ch,{font,size:EM,depth:.34,curveSegments:14,bevelEnabled:true,bevelSize:.022,bevelThickness:.03,bevelSegments:3});
 g.computeBoundingBox();const bb=g.boundingBox,mid=wx+(bb.min.x+bb.max.x)/2;
 const face=M({color:'#5f7067',roughness:.45,clearcoat:.3,clearcoatRoughness:.4,emissive:'#000'}),side=M({color:'#0f2823',roughness:.35,metalness:.7,emissive:'#000'});
 const m=add(g,[face,side],wx,.98,.02);
 // halo no painel
 const hc=document.createElement('canvas');hc.width=hc.height=512;const h2=hc.getContext('2d');h2.filter='blur(34px)';h2.fillStyle='#fff';
 const f=512/4;h2.save();h2.translate(256,256);h2.scale(f,f);h2.fillRect(-(bb.max.x-bb.min.x)/2,-(bb.max.y)/2,bb.max.x-bb.min.x,bb.max.y);h2.restore();
 const halo=add(new T.PlaneGeometry(4,4),new T.MeshBasicMaterial({map:new T.CanvasTexture(hc),transparent:true,blending:T.AdditiveBlending,depthWrite:false,opacity:0}),mid,0.98+bb.max.y/2,.012,S,0);halo.receiveShadow=false;
 const L=new T.PointLight('#fff',0,4.2,1.7);L.position.set(mid,1.5,1.0);S.add(L);
 letters.push({m,face,side,halo,L,x:mid});jack(mid,.42);wx+=adv(ch)+G}
for(const t of TECH)jack(cx(t[2],t[3]),ry(t[3]));
// anel e nome que acendem quando a tecnologia está em uso
const tags=TECH.map(([n,c,k,r])=>{const ring=new T.Mesh(new T.TorusGeometry(.285,.03,12,48),new T.MeshBasicMaterial({color:new T.Color(c).multiplyScalar(1.5),transparent:true,opacity:0}));ring.position.set(cx(k,r),ry(r),.02);S.add(ring);
 const a=document.createElement('canvas');a.width=512;a.height=160;const g=a.getContext('2d');g.fillStyle='#fff';g.textAlign='center';g.textBaseline='middle';g.font='101px Semi';g.fillText(n,256,80);const tt=new T.CanvasTexture(a);tt.anisotropy=16;
 const lab=new T.Mesh(new T.PlaneGeometry(512*.33/101,160*.33/101),new T.MeshBasicMaterial({map:tt,color:new T.Color(c).lerp(new T.Color('#fff'),.35).multiplyScalar(1.35),transparent:true,opacity:0,depthWrite:false}));lab.position.set(cx(k,r),ry(r)-.5,.012);S.add(lab);return{ring,lab}});
// visor
const VY=-3.68;add(new T.ExtrudeGeometry(rr(10.9,.98,.12),{depth:.1,bevelSize:.025,bevelThickness:.025}),dark,0,VY,-.02);
const vc=document.createElement('canvas');vc.width=2140;vc.height=160;const v2=vc.getContext('2d');const vt=new T.CanvasTexture(vc);vt.colorSpace=T.SRGBColorSpace;vt.anisotropy=16;
const vm=new T.Mesh(new T.PlaneGeometry(10.7,.8),new T.MeshBasicMaterial({map:vt,toneMapped:false}));vm.position.set(0,VY,.11);S.add(vm);
function screen(t){v2.globalAlpha=1;v2.fillStyle='#04110d';v2.fillRect(0,0,2140,160);v2.textBaseline='middle';v2.font='100px Semi';
 const put=(s,x,c,al,a=1,dy=0)=>{v2.globalAlpha=a;v2.fillStyle=c;v2.textAlign=al;v2.fillText(s,x,84+dy)};
 const off=ss(EJECT,EJECT+.25,t);if(off>=1||t<START[ORDER[0]]+.9){}
 else if(t<SHOW){const on=ORDER.filter(k=>t>START[k]+1.12);if(t<FULL-.05&&on.length){const k=on[on.length-1];put(TECH[k][0],50,TECH[k][1],'left');put(`${on.length} de 11`,2090,'#9DBDB1','right')}
  else if(t>=FULL-.05){put('11 tecnologias',50,'#FFE3AE','left');put('9 projetos',2090,'#FFE3AE','right')}}
 else if(t<END){const i=Math.floor((t-SHOW)/PER),x=t-SHOW-i*PER,e=ss(0,.2,x),newC=i===0||PROJ[i-1][0]!==PROJ[i][0];
  put(PROJ[i][0],50,'#FFE3AE','left',newC?e:1,newC?(1-e)*50:0);put(PROJ[i][1],2090,TXT,'right',e,(1-e)*50);
  for(let j=0;j<9;j++){v2.globalAlpha=j<=i?1:.25;v2.fillStyle='#FFE3AE';v2.beginPath();v2.arc(1070+(j-4)*26-60,84,7,0,7);v2.fill()}}
 else put('Detalhes de cada projeto logo abaixo',1070,'#FFE3AE','center',1-off);
 v2.globalAlpha=1;vt.needsUpdate=true}
// medidor de carga na 12ª posição
const vx=5.12,vy=-2.42;const dial=document.createElement('canvas');dial.width=1024;dial.height=512;const d2=dial.getContext('2d');d2.fillStyle='#f3e6c4';d2.fillRect(0,0,1024,512);
d2.lineWidth=16;d2.strokeStyle='#23312c';d2.beginPath();d2.arc(512,600,430,Math.PI*1.22,Math.PI*1.63);d2.stroke();d2.strokeStyle='#d8432f';d2.lineWidth=34;d2.beginPath();d2.arc(512,600,424,Math.PI*1.63,Math.PI*1.78);d2.stroke();
d2.strokeStyle='#23312c';d2.lineWidth=12;for(let i=0;i<=11;i++){const a=Math.PI*(1.22+.56*i/11);d2.beginPath();d2.moveTo(512+430*Math.cos(a),600+430*Math.sin(a));d2.lineTo(512+470*Math.cos(a),600+470*Math.sin(a));d2.stroke()}
const dt=new T.CanvasTexture(dial);dt.colorSpace=T.SRGBColorSpace;
add(new T.ExtrudeGeometry(rr(1.3,.76,.09),{depth:.08,bevelSize:.02,bevelThickness:.02}),dark,vx,vy,-.02);
const dm=M({map:dt,emissiveMap:dt,emissive:'#ffd58a',emissiveIntensity:.05,roughness:.6});add(new T.PlaneGeometry(1.16,.62),dm,vx,vy,.085,S,0);
const needle=new T.Group();needle.position.set(vx,vy-.4,.12);S.add(needle);add(new T.BoxGeometry(.02,.6,.01),M({color:'#a8200f',roughness:.4}),0,.34,0,needle);
add(new T.CylinderGeometry(.07,.07,.05,24),dark,vx,vy-.29,.11).rotation.x=Math.PI/2;

const sx=-5.12,sy=-2.42;add(new T.ExtrudeGeometry(rr(.62,.98,.09),{depth:.08,bevelSize:.02,bevelThickness:.02}),dark,sx,sy,-.02);
add(new T.CylinderGeometry(.17,.19,.1,6),steel,sx,sy,.12).rotation.x=Math.PI/2;
const lever=new T.Group();lever.position.set(sx,sy,.13);S.add(lever);add(new T.CylinderGeometry(.085,.05,.5,24),steel,0,.25,0,lever);const knobM=M({color:'#d8432f',roughness:.3,clearcoat:.8,emissive:'#ff5a3c',emissiveIntensity:0});add(new T.SphereGeometry(.13,24,16),knobM,0,.52,0,lever);
// cabos: corda por integração de Verlet, com pontas guiadas
const N=30,SUB=10;
const cables=TECH.map(([n,col,k,r,li],i)=>{
 const A=new T.Vector3(cx(k,r),ry(r),0),B=new T.Vector3(letters[li].x,.42,0);
 const mat=M({color:col,roughness:.38,clearcoat:.5,clearcoatRoughness:.3,emissive:col,emissiveIntensity:0});
 const U={P:{value:-1},K:{value:0}},cab=M({color:col,roughness:.38,clearcoat:.5,clearcoatRoughness:.3,emissive:col,emissiveIntensity:.05});cab.defines={...cab.defines,USE_UV:''};
 cab.onBeforeCompile=sh=>{sh.uniforms.uP=U.P;sh.uniforms.uK=U.K;sh.fragmentShader='uniform float uP,uK;\n'+sh.fragmentShader.replace('#include <emissivemap_fragment>',`#include <emissivemap_fragment>
 float pz=0.;for(int i=0;i<3;i++){float d=vUv.x-(fract(uP+float(i)/3.)*1.3-.15);pz+=exp(-d*d*(d>0.?900.:110.));}
 totalEmissiveRadiance+=uK*pz*mix(emissive,vec3(1.),.35)*1.5;`)};
 const plug=()=>{const g=new T.Group();S.add(g);const a=add(new T.CylinderGeometry(.115,.135,.34,24),mat,0,0,.27,g);a.rotation.x=Math.PI/2;
  const b=add(new T.CylinderGeometry(.075,.115,.16,24),mat,0,0,.52,g);b.rotation.x=Math.PI/2;const t=add(new T.CylinderGeometry(.055,.045,.42,16),steel,0,0,-.08,g);t.rotation.x=Math.PI/2;return g};
 const len=A.distanceTo(B)*1.0+.42;
 return{i,A,B,mat,cab,U,col:new T.Color(col),pa:plug(),pb:plug(),t0:START[i],len,letter:letters[li],p:null,o:null,mesh:null,va:null,vb:null}});
const sparks=cables.map((c,i)=>[...Array(14)].map((_,j)=>{const m=new T.Mesh(new T.SphereGeometry(.042,8,6),new T.MeshBasicMaterial({color:c.col.clone().lerp(new T.Color('#fff'),.45).multiplyScalar(4)}));m.visible=false;S.add(m);const a=rnd(i*31+j)*6.283,v=1.2+rnd(i*17+j*3)*2.2;m.userData={v:new T.Vector3(Math.cos(a)*v,Math.sin(a)*v+.8,1+rnd(i+j*7)*2),life:.3+rnd(i*5+j)*.35};return m}));
function plugPos(target,i,which,t,t0){ // de fora do quadro até o encaixe
 const side=(rnd(i*7+which)-.5)*3,off=new T.Vector3(target.x+side,-5.4-which*.5,4.4),hov=new T.Vector3(target.x,target.y,1.25);
 const a=ss(0,.62,t-t0),b=clamp((t-t0-.62)/.16);const e=b*b*b;
 const mid=new T.Vector3(target.x+side*.5,target.y-.6,3.4);
 const p=off.clone().multiplyScalar((1-a)**2).add(mid.multiplyScalar(2*a*(1-a))).add(hov.clone().multiplyScalar(a*a));
 p.z=mix(p.z,0,e);const rec=t-t0-.78;if(rec>0&&rec<.3)p.z+=.05*Math.exp(-rec*14)*Math.abs(Math.sin(rec*30));return p}
const LAG=.34,HIT=.78+LAG;
function stepCable(c,t,dt){
 const ej=EJECT+c.letter.x*.035+.25;let a,b;
 if(t<ej){a=plugPos(c.A,c.i,0,t,c.t0);b=plugPos(c.B,c.i,1,t,c.t0+LAG)}
 else{const g=-15;if(!c.va){c.va=new T.Vector3((rnd(c.i)-.5)*1.6,1.6,6.5);c.vb=new T.Vector3((rnd(c.i+9)-.5)*1.6,2.4+rnd(c.i+4),6);c.ea=c.A.clone();c.eb=c.B.clone()}
  c.va.y+=g*dt;c.vb.y+=g*dt;c.ea.addScaledVector(c.va,dt);c.eb.addScaledVector(c.vb,dt);a=c.ea;b=c.eb}
 const L=c.len/(N-1);
 if(!c.p){c.p=[...Array(N)].map((_,k)=>a.clone().lerp(b,k/(N-1)).add(new T.Vector3(0,-Math.sin(k/(N-1)*3.14)*1.2,.6)));c.o=c.p.map(v=>v.clone())}
 for(let k=0;k<N;k++){const v=c.p[k],o=c.o[k],vx=(v.x-o.x)*.985,vy=(v.y-o.y)*.985,vz=(v.z-o.z)*.985;o.copy(v);v.x+=vx+(t<ej?({0:-2,1:-2,6:3,7:7,8:4,9:3,10:-3}[c.i]||0):0)*dt*dt;v.y+=vy-(t<ej?7:13)*dt*dt;v.z+=vz}
 const z0=.6;
 for(let it=0;it<26;it++){
  c.p[0].set(a.x,a.y,a.z+z0);c.p[1].set(a.x,a.y,a.z+z0+L);c.p[N-1].set(b.x,b.y,b.z+z0);c.p[N-2].set(b.x,b.y,b.z+z0+L);
  for(let k=0;k<N-1;k++)con(c.p[k],c.p[k+1],L,1);
  for(let k=0;k<N-2;k++)con(c.p[k],c.p[k+2],L*2,.16);
  for(let k=0;k<N-4;k++)con(c.p[k],c.p[k+4],L*4,.05);
  for(const v of c.p)if(v.z<.5&&t<ej)v.z=.5}
 c.a=a;c.b=b}
function con(p,r,L,k){const dx=r.x-p.x,dy=r.y-p.y,dz=r.z-p.z,d=Math.hypot(dx,dy,dz)||1e-6,f=(d-L)/d*.5*k;p.x+=dx*f;p.y+=dy*f;p.z+=dz*f;r.x-=dx*f;r.y-=dy*f;r.z-=dz*f}

const comp=new EffectComposer(R,new T.WebGLRenderTarget(W*SS,H*SS,{type:T.HalfFloatType,samples:4}));comp.setPixelRatio(SS);comp.setSize(W,H);comp.addPass(new RenderPass(S,cam));const bloom=new UnrealBloomPass(new T.Vector2(W,H),.2,.55,1.0);comp.addPass(bloom);comp.addPass(new OutputPass());
let simT=0,ndl=0,nv=0;
function camera(t){const k=ss(.0,FULL+.3,t)*(1-ss(EJECT+.1,DUR,t));
 // começa rente ao painel, à esquerda, e termina de frente
 const a=mix(-.40,0,k)+.012*Math.sin(t*Math.PI*2/6)*k,e=mix(-.17,0,k)+.010*Math.cos(t*Math.PI*2/7)*k,surge=ss(FULL,FULL+.5,t)*(1-ss(EJECT-.2,EJECT+.6,t));
 const d=mix(16.9,15.15,k)-.28*surge,tx=mix(-.55,0,k),ty=mix(-.85,PY0,k);
 cam.position.set(tx+Math.sin(a)*d,ty+Math.sin(e)*d,Math.cos(a)*Math.cos(e)*d);cam.up.set(mix(-.035,0,k),1,0);cam.lookAt(tx,ty,.1)}
window.renderAt=async t=>{
 const dt=1/(FPS*SUB);while(simT<t-1e-6){for(const c of cables)if(simT>=c.t0-.02)stepCable(c,simT,dt);
  const lit=cables.filter(c=>simT>c.t0+HIT&&simT<EJECT+c.letter.x*.035+.25).length/11;nv+=((lit-ndl)*160-nv*11)*dt;ndl+=nv*dt;simT+=dt}
 const surge=t-FULL,show=ss(SHOW-.1,SHOW+.25,t)*(1-ss(END-.05,END+.35,t));screen(t);
 for(const c of cables){const on=c.p&&t>=c.t0;c.pa.visible=c.pb.visible=!!on;if(c.mesh){S.remove(c.mesh);c.mesh.geometry.dispose();c.mesh=null}
  const use=usage(TECH[c.i][0],t),dim=mix(1,use,show),tg=tags[c.i];tg.ring.material.opacity=use;tg.lab.material.opacity=use;tg.ring.visible=tg.lab.visible=use>.01;
  const hit=t-c.t0-HIT,off=t-(EJECT+c.letter.x*.035+.25);
  if(on){c.pa.position.copy(c.a);c.pb.position.copy(c.b);if(off>0){c.pa.rotation.x=-off*3;c.pb.rotation.x=-off*2.4}else{c.pa.rotation.x=c.pb.rotation.x=0}
   const cr=new T.CatmullRomCurve3(c.p,false,'centripetal');c.mesh=add(new T.TubeGeometry(cr,120,.066,14),c.cab);
   c.mat.emissiveIntensity=hit>0&&off<0?(.16+.5*Math.exp(-hit*5))*mix(.0,1+show*.8,dim):.02}
  c.cab.color.copy(c.col).multiplyScalar(mix(.3,1,dim));c.mat.color.copy(c.cab.color);
  // intensidade da letra: acende com duas piscadas curtas, estabiliza
  let I=0;if(hit>0){I=hit<.05?.9:hit<.1?.25:hit<.2?.8:hit<.25?.45:1;I*=1+.7*Math.exp(-Math.max(0,hit-.25)*6)}
  if(off>0)I*=off<.06?.3:off<.1?.7:Math.exp(-(off-.1)*9);
  const wave=surge-.12-(c.letter.x+5.6)*.055,w=ss(0,.35,wave)*(1-use*show);const col=c.col.clone().lerp(WARM,w);I*=1+1.1*Math.exp(-((wave-.12)**2)*60)*(surge>0?1:0);
  I*=mix(.2,1.05,dim);
  if(surge>.9)I*=1+.045*Math.sin(t*5-c.letter.x*1.1);
  const l=c.letter;l.face.emissive.copy(col);l.face.emissiveIntensity=I*.95;l.face.color.set('#5f7067').lerp(col,clamp(I)*.35);l.side.emissive.copy(col);l.side.emissiveIntensity=I*.10;
  l.halo.material.color.copy(col);l.halo.material.opacity=I*.2;l.L.color.copy(col);l.L.intensity=I*.55;
  c.U.P.value=(t-c.t0-HIT)*.62;c.U.K.value=hit>0&&off<0?ss(0,.25,hit)*mix(0,1+.5*show,dim)*(1+.8*Math.exp(-((surge-.3)**2)*14)):0;
  sparks[c.i].forEach(m=>{const{v,life}=m.userData;m.visible=hit>0&&hit<life;if(m.visible){m.position.copy(c.B).addScaledVector(v,hit);m.position.y-=5*hit*hit;m.position.z+=.35;m.scale.setScalar(1-hit/life)}})}
 {const k=ss(FULL-.18,FULL+.02,t)*(1-ss(EJECT-.12,EJECT+.06,t));lever.rotation.x=mix(1.05+.9,1.05-.55,k);knobM.emissiveIntensity=k*.9}
 needle.rotation.z=mix(.86,-.80,clamp(ndl,-.03,1.05));dm.emissiveIntensity=.05+.5*clamp(ndl);
 key.intensity=mix(1,.62,show)*mix(250,150,ss(FULL-1,FULL+.4,t)*(1-ss(EJECT+.2,DUR-.2,t)));
 camera(t);comp.render();return true};
window.grab=()=>R.domElement.toDataURL('image/jpeg',.97);
window.INFO={W,H,DUR,FPS,FULL,SHOW,END,EJECT};window.ready=true;
