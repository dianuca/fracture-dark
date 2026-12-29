// Picture making: baked light in three separate groups, a mirror for the floors, air you can see light in, and a film finish.
import * as THREE from 'three';
export const cam = new THREE.PerspectiveCamera(42, 1, .05, 80), scene = new THREE.Scene();
export const FX = { fade: 1, focus: 4, blur: 1, grain: 1, air: 1, exp: 1, mem: 0, cut: 0, plain: false };
const V3 = (x, y, z) => new THREE.Vector3(x, y, z), u = v => ({ value: v });
/* Everything that shines. x moon, y table lamp, z hall lamp; `end` is how far away the two doors are, `doors` how bright each one is. */
export const L = { uL: u(V3(1, 0, 1)), uCM: u(new THREE.Color(.50, .68, 1)), uCL: u(new THREE.Color(1, .60, .27)), uCH: u(new THREE.Color(1, .66, .34)), uEnd: u(-8), uDoor: u(new THREE.Vector2(1, 1)), uTime: u(0), uL2: u(V3(1, 0, 0)), uCM2: u(new THREE.Color(.50, .68, 1)), uOpen: u(new THREE.Vector2(0, 0)), uPh: u(0), uFill: u(0), uL3: u(V3(1, 0, 0)), uL4: u(V3(1, 0, 0)), uCM4: u(new THREE.Color(.50, .68, 1)), uWet: u(1), uPuls: u(1), uDawn: u(V3(.80, .90, 1)), uOut: u(0), uSafe: u(0), uExpo: u(0) };
export const DOORS = `uniform float uEnd;uniform vec2 uDoor,uOpen;uniform vec3 uDawn;
vec3 wide(vec3 p,float cx,vec3 c,float o){vec3 q=vec3(clamp(p.x,cx-.3,cx+.3),clamp(p.y,.1,1.95),uEnd-.25)-p;float d=dot(q,q);return c*o*.75*smoothstep(-.2,.25,p.z-uEnd)/(d+.55);}
vec3 slit(vec3 p,float cx,vec3 c){float d=max(p.z-uEnd,.0)+.02,a=atan((p.x-cx+.31)/d)-atan((p.x-cx-.31)/d);float h=exp(-p.y*p.y/(.0025+d*d*.02));return c*a*(h*.06/(d+.03)+.030/(1.+d*d*.5)*exp(-p.y*.7));}
vec3 doorLight(vec3 p){return p.x<-.95||p.x>.95?vec3(0.):wide(p,-.415,vec3(1.,.60,.28),uOpen.x)+wide(p,.415,uDawn,uOpen.y)+slit(p,-.415,vec3(1.,.62,.30)*uDoor.x)+slit(p,.415,vec3(.72,.86,1.)*uDoor.y);}`;
const cube = () => new THREE.WebGLCubeRenderTarget(128, { type: THREE.HalfFloatType, generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter });
const PH = cube(), PK = cube(), PC = cube(), none = new THREE.CubeTexture(Array.from({ length: 6 }, () => { const c = document.createElement('canvas'); c.width = c.height = 1; return c; })); none.needsUpdate = true;
const blank = new THREE.DataTexture(new Uint8Array([0, 0, 0, 255]), 1, 1); blank.needsUpdate = true;
const P = { uPH: u(none), uPK: u(none), uPC: u(none), uRef: u(blank), uRes: u(new THREE.Vector2(1, 1)), uSpec: u(1), uKa: u(V3(-5.2, 0, -5.5)), uKb: u(V3(-1, 2.62, -1.1)), uKc: u(V3(-3, 1.35, -3.3)), uCa: u(V3(1.02, 0, -7.45)), uCb: u(V3(4.5, 2.6, -3.9)), uCc: u(V3(2.8, 1.3, -5.6)) };
const HC = V3(0, 1.45, -3.4), KC = V3(-3.0, 1.35, -3.3), CC = V3(2.8, 1.3, -5.6);
/* Turns a plain textured material into one lit by the baked maps. lm: texture (or null), floor: also mirrors. */
export function lit(m, lm, scale, extra = '', more = '', uni = {}, vert = '') {
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, L, P, uni, { tLM: u(lm), uSc: u(scale || V3(0, 0, 0)) });
    s.vertexShader = s.vertexShader.replace('#include <common>', `#include <common>\n${lm ? 'attribute vec2 uv1;' : ''}varying vec2 vLm;varying vec3 vP;`).replace('attribute vec2 uv1;', lm ? 'attribute vec2 lmuv;' : '').replace('#include <begin_vertex>', `#include <begin_vertex>\nvP=(modelMatrix*vec4(transformed,1.)).xyz;vLm=${lm ? 'lmuv' : 'vec2(0.)'};`);
    if (vert) s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nuniform float uTime;').replace('#include <project_vertex>', `#include <project_vertex>\n${vert}mvPosition=viewMatrix*vec4(vP,1.);gl_Position=projectionMatrix*mvPosition;`);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>\nvarying vec2 vLm;varying vec3 vP;uniform sampler2D tLM,uRef;uniform vec2 uRes;uniform vec3 uSc,uL,uL2,uL3,uL4,uCM,uCM2,uCM4,uCL,uCH,uKa,uKb,uKc,uCa,uCb,uCc;uniform float uWet,uPuls;uniform samplerCube uPH,uPK,uPC;uniform float uTime,uSpec,uPh,uFill;uniform sampler2D uOpenT;${uni.uForm ? 'uniform float uForm;' : ''}${DOORS}
      float st_(vec3 d){vec3 g=d*7.,i=floor(g),q=fract(g)-.5;vec3 h=fract(sin(vec3(dot(i,vec3(127.1,311.7,74.7)),dot(i,vec3(269.5,183.3,246.1)),dot(i,vec3(113.5,271.9,124.6))))*43758.55);return step(.72,h.x)*smoothstep(.17,.05,length(q-(h-.5)*.4));}
      vec3 boxed(vec3 p,vec3 r,vec3 a,vec3 b,vec3 c){vec3 t=max((b-p)/r,(a-p)/r);return p+r*min(min(t.x,t.y),t.z)-c;}`)
      .replace('#include <color_fragment>', `#include <color_fragment>\n${extra}`)
      .replace('#include <lights_fragment_maps>', `vec3 lm_=${lm ? 'texture2D(tLM,vLm).rgb' : 'vec3(0.)'};bool rt_=vP.x>.95,bd_=rt_&&vP.z<-7.55,ch_=rt_&&!bd_,wi_=vP.x<-.95&&vP.z<-5.72;lm_*=lm_*uSc*(bd_?uL4:ch_?uL2:wi_?uL3:uL);vec3 E_=lm_.x*(bd_?uCM4:ch_||wi_?uCM2:uCM)+lm_.y*uCL+lm_.z*uCH;vec3 wn_=inverseTransformDirection(normal,viewMatrix),gn_=normalize(cross(dFdx(vP),dFdy(vP)));
        E_+=doorLight(vP)*(gn_.y>.7?1.:.55);if(ch_){vec3 z_=vP-vec3(4.22,.60,-6.20);float l2_=dot(z_,z_);if(uL2.y>.01&&l2_>.09){vec3 d_=z_/sqrt(l2_);float a_=uTime*.05;d_.xz=mat2(cos(a_),-sin(a_),sin(a_),cos(a_))*d_.xz;E_+=vec3(1.,.72,.42)*uL2.y*st_(d_)*.34*smoothstep(-.05,.25,d_.y);}vec3 o_=vP-vec3(3.10,.76,-4.40);E_+=vec3(1.,.78,.52)*uPh*.045/(dot(o_,o_)+.05);}
        if(ch_)E_+=vec3(.012,.017,.027)*uL2.x*(.55+.45*wn_.y);else if(bd_){E_+=vec3(.012,.017,.027)*(.55+.45*wn_.y);}else if(wi_)E_+=vec3(.012,.016,.024)*(.6+.4*wn_.y)+vec3(1.,.68,.38)*.020*max(0.,-wn_.x)*(1.+uL3.y);else if(vP.x>-.95){float q_=max(0.,vP.z-uEnd);E_+=vec3(.105,.098,.092)*uFill*exp(-q_*.55)*(.35+.65*max(0.,wn_.z))*(.55+.45*smoothstep(2.6,.6,vP.y));}
        ${more}irradiance+=E_*PI;
        #if defined(RE_IndirectSpecular)
        {vec3 vd_=normalize(vP-cameraPosition),r_=reflect(vd_,normalize(mix(gn_,wn_,.75)));float q_=material.roughness;
        if(bd_&&gn_.y>.9&&vP.y<.004){vec2 g_=vP.xz*1.7;float w_=sin(g_.x*1.3+sin(g_.y*1.1))*sin(g_.y*1.7+1.)+.5*sin(g_.x*3.1+g_.y*2.3);w_=smoothstep(-.25,.35,w_)*uWet;q_=mix(q_,.03,w_);material.roughness=mix(material.roughness,.12,w_);material.diffuseColor*=1.-.45*w_;
          for(float i=0.;i<3.;i++){vec2 c_=floor(vP.xz*3.+i*.37),h_=fract(sin(vec2(dot(c_+i,vec2(127.1,311.7)),dot(c_+i,vec2(269.5,183.3))))*43758.5);float a_=fract(uTime*.9*uPuls+h_.x+h_.y*7.),d_=length((fract(vP.xz*3.+i*.37)-.3-.4*h_)/3.);wn_.xz+=normalize(vP.xz-0.001)*.0+(fract(vP.xz*3.+i*.37)-.3-.4*h_)*exp(-pow((d_-a_*.13)*90.,2.))*(1.-a_)*2.2*w_*uPuls;}}
        if(gn_.y>.9&&vP.y<.004){vec2 q2_=vec2(1.-gl_FragCoord.x/uRes.x,gl_FragCoord.y/uRes.y)+(wn_.xz-gn_.xz)*.05;float l_=q_*7.;vec3 a_=textureLod(uRef,q2_,l_*.75).rgb*.4+textureLod(uRef,q2_+vec2(0.,.012*q_),l_).rgb*.3+textureLod(uRef,q2_-vec2(0.,.012*q_),l_).rgb*.3;radiance+=a_*uSpec*1.6;}
        else if(rt_){vec3 d_=boxed(vP,r_,uCa,uCb,uCc);radiance+=textureLod(uPC,d_,q_*6.5).rgb*uSpec*min(1.,.25+dot(E_,vec3(1.5)));}
        else{bool k_=vP.x<-.95;vec3 d_=k_?boxed(vP,r_,uKa,uKb,uKc):boxed(vP,r_,vec3(-.88,0.,uEnd),vec3(.88,2.74,2.2),vec3(0.,1.45,-3.4));radiance+=(k_?textureLod(uPK,d_,q_*6.5):textureLod(uPH,d_,q_*6.5)).rgb*uSpec*min(1.,.25+dot(E_,vec3(1.5)));}}
        #endif`);
  }; m.customProgramCacheKey = () => (lm ? 'L' : 'n') + extra + more + vert; return m;
}
/* The same, for places with their own three lights: uA, uB and uC colour the three groups, and `env` says what shiny things see. */
export function lamped(m, lm, scale, uni, env, extra = '', more = '', vert = '') {
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, uni, { tLM: u(lm), uSc: u(scale), uTime: L.uTime });
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec2 lmuv;uniform float uTime;varying vec2 vLm;varying vec3 vP;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvP=(modelMatrix*vec4(transformed,1.)).xyz;vLm=lmuv;').replace('#include <project_vertex>', `#include <project_vertex>\n${vert ? vert + 'mvPosition=viewMatrix*vec4(vP,1.);gl_Position=projectionMatrix*mvPosition;' : ''}`);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>\nvarying vec2 vLm;varying vec3 vP;uniform sampler2D tLM;uniform vec3 uSc,uA,uB,uC;\n${env}`).replace('#include <color_fragment>', `#include <color_fragment>\n${extra}`)
      .replace('#include <lights_fragment_maps>', `vec3 lm_=texture2D(tLM,vLm).rgb;lm_*=lm_*uSc;vec3 E_=lm_.x*uA+lm_.y*uB+lm_.z*uC;vec3 wn_=inverseTransformDirection(normal,viewMatrix);${more}irradiance+=E_*PI;
        #if defined(RE_IndirectSpecular)
        radiance+=env_(vP,reflect(normalize(vP-cameraPosition),wn_),material.roughness)*min(1.,.10+dot(E_,vec3(1.8)));
        #endif`);
  }; m.customProgramCacheKey = () => 'lamped' + env + extra + more + vert; return m;
}
let R, W = 2, H = 2, room = 3.2e6, main, mir, hA, hB, hC, hD, airT, airB, dfA, dfB, blurM, airM, post, cc = [];
const quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2)), qs = new THREE.Scene(), qc = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1); quad.frustumCulled = false; qs.add(quad);
const VS = 'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}';
export function init(el) {
  R = new THREE.WebGLRenderer({ canvas: el, antialias: false, powerPreference: 'high-performance' }); R.autoClear = true; R.setClearColor(0);
  blurM = new THREE.ShaderMaterial({ depthTest: false, uniforms: { t: u(null), d: u(new THREE.Vector2()), k: u(0) }, vertexShader: VS, fragmentShader: `varying vec2 u;uniform sampler2D t;uniform vec2 d;uniform float k;void main(){vec3 c=vec3(0.);float w=0.;for(float i=-6.;i<=6.;i++){float g=exp(-i*i/14.);vec3 s=min(texture2D(t,u+d*i).rgb,vec3(8.));if(k>.5)s*=smoothstep(.35,1.4,max(s.r,max(s.g,s.b)));c+=s*g;w+=g;}gl_FragColor=vec4(c/w,1.);}` });
  /* Air: walks along each line of sight and asks, at every step, whether the moon, a lamp or the doors reach that point. */
  airM = new THREE.ShaderMaterial({ depthTest: false, uniforms: { ...L, d: u(null), iv: u(new THREE.Matrix4()), cp: u(V3(0, 0, 0)) }, vertexShader: VS, fragmentShader: `varying vec2 u;uniform sampler2D d;uniform mat4 iv;uniform vec3 cp,uL,uL2,uL3,uL4,uCM,uCM2,uCM4,uCL,uCH;uniform float uPh,uOut,uSafe,uExpo;
    float beam(vec3 p,vec3 M,float px,vec2 c,vec2 h){float t=(px-M.x)/(p.x-M.x);vec3 w=M+(p-M)*t;vec2 b=abs(vec2(w.z,w.y)-c);return smoothstep(.0,.04,h.x-b.x)*smoothstep(.0,.04,h.y-b.y);}uniform float uTime;${DOORS}
    float hs(vec2 p){return fract(52.9829189*fract(dot(p,vec2(.06711056,.00583715))));}
    float vn(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);vec4 a=vec4(0.,1.,57.,58.)+i.x+i.y*57.+i.z*113.;vec4 h=fract(sin(a)*43758.55),k=fract(sin(a+113.)*43758.55);vec4 m=mix(h,k,f.z);vec2 n=mix(m.xz,m.yw,f.x);return mix(n.x,n.y,f.y);}
    void main(){vec4 q=iv*vec4(vec3(u,texture2D(d,u).x)*2.-1.,1.);vec3 e=q.xyz/q.w,r=e-cp;float len=min(length(r),16.);r=normalize(r);vec3 c=vec3(0.);float st=len/20.;
    for(float i=0.;i<20.;i++){vec3 p=cp+r*st*(i+hs(gl_FragCoord.xy));vec3 a=vec3(0.);
      if(uOut>.5&&p.z<uEnd-.02){c+=a;continue;}
      if(p.x>1.02&&p.z>-3.86){vec3 z=p-vec3(2.30,1.90,-.78);a+=vec3(1.,.05,.015)*uSafe*.014/(dot(z,z)+.10);vec3 k=p-vec3(3.10,1.42,-.86);float r_=length(k.xz)/max(.02,-k.y);a+=vec3(1.,.9,.75)*uExpo*.10*smoothstep(.34,.24,r_)*step(k.y,0.)/(k.y*k.y*6.+.12);}
      else if(p.x<-1.02&&p.z<-5.8){a+=uCM2*uL3.x*beam(p,vec3(-9.6,3.5,-9.3),-5.28,vec2(-7.75,1.45),vec2(1.14,.77))*.026*(p.x>-5.28?1.:0.);}
      else if(p.x>1.02&&p.z<-7.55){a+=uCM4*uL4.x*beam(p,vec3(9.4,4.1,-8.),5.13,vec2(-9.5,1.475),vec2(.74,.61))*.040*(p.x<5.13?1.:0.);vec3 z=p-vec3(1.94,.72,-11.08);a+=uCL*uL4.y*.010/(dot(z,z)+.03);}
      else if(p.x<-1.02){vec3 M=vec3(-9.2,3.75,-2.3);float t=(-5.28-M.x)/(p.x-M.x);vec3 w=M+(p-M)*t;vec2 b=abs(vec2(w.z+3.25,w.y-1.84));float in_=smoothstep(.0,.03,.64-b.x)*smoothstep(.0,.03,min(w.y-1.04,2.19-w.y))*smoothstep(.03,.06,b.x)*(p.x>-5.28?1.:0.);a+=uCM*uL.x*in_*.040;
        vec3 z=p-vec3(-3.18,1.64,-3.24);float l=length(z);a+=uCL*uL.y*.016/(l*l+.05)*smoothstep(.0,.35,-z.y/l+.12);}
      else if(p.x>1.02){vec3 M=vec3(8.7,3.7,-6.6);float t=(4.63-M.x)/(p.x-M.x);vec3 w=M+(p-M)*t;vec2 b=abs(vec2(w.z+5.35,w.y-1.47));float in_=smoothstep(.0,.03,.57-b.x)*smoothstep(.0,.03,.49-b.y)*smoothstep(.03,.06,b.x)*smoothstep(.02,.05,b.y)*(p.x<4.63?1.:0.);a+=uCM2*uL2.x*in_*.040;
        vec3 z=p-vec3(4.22,.60,-6.20);float l=length(z);a+=uCL*uL2.y*.010/(l*l+.03);vec3 o=p-vec3(3.10,.76,-4.40);a+=vec3(1.,.78,.52)*uPh*.004/(dot(o,o)+.02);}
      else{vec3 z=p-vec3(0.,2.22,-.55);float l=length(z);a+=uCH*uL.z*.022/(l*l+.06)*smoothstep(-.05,.35,-z.y/l);}
      a+=doorLight(p)*.22;c+=a*(.45+1.1*vn(p*2.6+vec3(0.,-uTime*.05,uTime*.07)));}
    gl_FragColor=vec4(c*st*.42,1.);}` });
  post = new THREE.ShaderMaterial({ depthTest: false, uniforms: { t: u(null), df: u(null), dep: u(null), b: u(null), b2: u(null), air: u(null), px: u(new THREE.Vector2()), nf: u(new THREE.Vector4()), fade: u(1), time: L.uTime, gr: u(1), ex: u(1), ar: u(1), mem: u(0) }, vertexShader: VS, fragmentShader: `varying vec2 u;uniform sampler2D t,df,dep,b,b2,air;uniform vec2 px;uniform vec4 nf;uniform float fade,time,gr,ex,ar,mem;
    float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
    void main(){vec2 p=u-.5;float r2=dot(p,p);vec2 q=u+p*r2*.018;vec3 c=texture2D(t,q).rgb;vec2 o=p*r2*.006;c.r=mix(c.r,texture2D(t,q+o).r,.8);c.b=mix(c.b,texture2D(t,q-o).b,.8);
    float z=texture2D(dep,q).x;z=nf.x*nf.y/(nf.y-(nf.y-nf.x)*z);float k=clamp(abs(z-nf.z)/max(z,.3)*.85-.20,0.,1.)*nf.w;c=mix(c,texture2D(df,q).rgb,k);
    c+=texture2D(air,q).rgb;c+=texture2D(b,q).rgb*.30+texture2D(b2,q).rgb*vec3(.42,.30,.22);c*=ex*(1.-.62*smoothstep(.10,.60,r2*(ar>1.?1.:.8)));
    float l=dot(c,vec3(.2126,.7152,.0722));c=mix(vec3(l),c,.80+.22*mem);c*=mix(vec3(1.),vec3(1.10,1.0,.90),mem);c=max(c,0.);c=(c*(2.35*c+.03))/(c*(2.2*c+.55)+.10);c=mix(c,c*vec3(.93,1.0,1.05)+vec3(.000,.0025,.0045),(1.-smoothstep(0.,.35,l))*(1.-mem*.8));
    c=pow(max(c,0.),vec3(1./2.2));float g=(h(gl_FragCoord.xy+fract(time*7.3)*113.)+h(gl_FragCoord.xy*.7+fract(time*3.1)*71.)-1.);c+=g*.030*gr*(1.-.6*min(1.,l))*(1.-.35*mem);gl_FragColor=vec4(mix(c,vec3(0.),fade),1.);}` });
  for (const [t, c] of [[PH, HC], [PK, KC], [PC, CC]]) { const k = new THREE.CubeCamera(.05, 40, t); k.position.copy(c); k.updateMatrixWorld(true); k.coordinateSystem = R.coordinateSystem; k.updateCoordinateSystem(); k.updateMatrixWorld(true); cc.push(k); }
  resize(); addEventListener('resize', resize); return R;
}
export function resize() {
  const w = Math.max(2, innerWidth), h = Math.max(2, innerHeight), pr = Math.min(devicePixelRatio || 1, 2, Math.sqrt(room / (w * h))); R.setPixelRatio(pr); R.setSize(w, h, false); W = Math.max(2, w * pr | 0); H = Math.max(2, h * pr | 0); cam.aspect = w / h;
  main?.depthTexture?.dispose(); [main, mir, hA, hB, hC, hD, airT, airB, dfA, dfB].forEach(t => t?.dispose()); const o = { type: THREE.HalfFloatType, depthBuffer: false }, T = (d, x = {}) => new THREE.WebGLRenderTarget(Math.max(2, W / d | 0), Math.max(2, H / d | 0), { ...o, ...x });
  main = T(1, { samples: 4, depthBuffer: true }); main.depthTexture = new THREE.DepthTexture(W, H); main.depthTexture.type = THREE.UnsignedIntType; mir = T(2, { depthBuffer: true, generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter }); hA = T(4); hB = T(4); hC = T(16); hD = T(16); airT = T(3); airB = T(3); dfA = T(2); dfB = T(2);
}
const pass = (m, t) => { quad.material = m; R.setRenderTarget(t); R.render(qs, qc); }, soft = (src, a, b, d, k = 0) => { const s = blurM.uniforms; s.k.value = k; s.t.value = src; s.d.value.set(d / a.width, 0); pass(blurM, b); s.k.value = 0; s.t.value = b.texture; s.d.value.set(0, d / a.height); pass(blurM, a); };
const mc = new THREE.PerspectiveCamera(), FLIP = new THREE.Matrix4().makeScale(-1, 1, 1), DOWN = new THREE.Matrix4().makeScale(1, -1, 1); mc.matrixAutoUpdate = mc.matrixWorldAutoUpdate = false;
export const hideInMirror = [], hideInProbe = [];
function mirror() {
  mc.matrixWorld.copy(DOWN).multiply(cam.matrixWorld).multiply(FLIP); mc.matrixWorldInverse.copy(mc.matrixWorld).invert(); const e = mc.projectionMatrix.copy(cam.projectionMatrix).elements, p = new THREE.Plane(V3(0, 1, 0), -.012).applyMatrix4(mc.matrixWorldInverse), k = new THREE.Vector4(p.normal.x, p.normal.y, p.normal.z, p.constant), q = new THREE.Vector4((Math.sign(k.x) + e[8]) / e[0], (Math.sign(k.y) + e[9]) / e[5], -1, (1 + e[10]) / e[14]); k.multiplyScalar(2 / k.dot(q)); e[2] = k.x; e[6] = k.y; e[10] = k.z + 1 - .001; e[14] = k.w; mc.projectionMatrixInverse.copy(mc.projectionMatrix).invert();
  const was = hideInMirror.map(o => o.visible); hideInMirror.forEach(o => o.visible = false); P.uRef.value = blank; R.setRenderTarget(mir); R.render(scene, mc); hideInMirror.forEach((o, i) => o.visible = was[i]); P.uRef.value = mir.texture; P.uRes.value.set(W, H);
}
/* The glass in the hall. `before` and `after` let the reflection show a different house from the one you are standing in. */
export const GLASS = { t: u(blank), r: P.uRes }; let gt = null;
export function lookingGlass(x, before, after) {
  if (!gt || gt.width !== (W * .6 | 0)) { gt?.dispose(); gt = new THREE.WebGLRenderTarget(Math.max(2, W * .6 | 0), Math.max(2, H * .6 | 0), { type: THREE.HalfFloatType, samples: 4 }); }
  mc.matrixWorld.makeTranslation(2 * x, 0, 0).multiply(new THREE.Matrix4().makeScale(-1, 1, 1)).multiply(cam.matrixWorld).multiply(FLIP); mc.matrixWorldInverse.copy(mc.matrixWorld).invert(); const e = mc.projectionMatrix.copy(cam.projectionMatrix).elements, p = new THREE.Plane(V3(-1, 0, 0), x - .03).applyMatrix4(mc.matrixWorldInverse), k = new THREE.Vector4(p.normal.x, p.normal.y, p.normal.z, p.constant), q = new THREE.Vector4((Math.sign(k.x) + e[8]) / e[0], (Math.sign(k.y) + e[9]) / e[5], -1, (1 + e[10]) / e[14]); k.multiplyScalar(2 / k.dot(q)); e[2] = k.x; e[6] = k.y; e[10] = k.z + 1 - .001; e[14] = k.w; mc.projectionMatrixInverse.copy(mc.projectionMatrix).invert();
  before(); const f = P.uRef.value; P.uRef.value = blank; R.setRenderTarget(gt); R.render(scene, mc); P.uRef.value = f; after(); GLASS.t.value = gt.texture;
}
let side = '';
export function rooms(left, right) { const k = left + right; if (k === side) return; side = k; const L_ = left ? [[-5.2, 0, -9.45], [-1, 2.7, -6], [-3, 1.4, -7.7]] : [[-5.2, 0, -5.5], [-1, 2.62, -1.1], [-3, 1.35, -3.3]], R_ = right ? [[1.02, 0, -11.35], [5, 2.7, -7.65], [2.4, 1.5, -9.0]] : [[1.02, 0, -7.45], [4.5, 2.6, -3.9], [2.8, 1.3, -5.6]]; ['uKa', 'uKb', 'uKc'].forEach((n, i) => P[n].value.set(...L_[i])); ['uCa', 'uCb', 'uCc'].forEach((n, i) => P[n].value.set(...R_[i])); cc[1].position.copy(P.uKc.value); cc[2].position.copy(P.uCc.value); cc[1].updateMatrixWorld(true); cc[2].updateMatrixWorld(true); }
export const extra = [];                                         // anything that wants to draw before the picture is taken
let face = 0;
export function probe(all) {                                     // what shiny things see; one side of one box per frame
  const was = hideInProbe.map(o => o.visible); hideInProbe.forEach(o => o.visible = false); const a = P.uPH.value, b = P.uPK.value, d = P.uPC.value; P.uPH.value = P.uPK.value = P.uPC.value = none; P.uRef.value = blank; P.uSpec.value = 0;
  const one = f => { const k = f / 6 | 0, i = f % 6, t = [PH, PK, PC][k]; t.texture.generateMipmaps = i === 5; R.setRenderTarget(t, i); R.render(scene, cc[k].children[i]); }; if (all) for (let f = 0; f < 18; f++) one(f); else { one(face); face = (face + 1) % 18; }
  R.setRenderTarget(null); P.uPH.value = all ? PH.texture : a; P.uPK.value = all ? PK.texture : b; P.uPC.value = all ? PC.texture : d; P.uSpec.value = 1; hideInProbe.forEach((o, i) => o.visible = was[i]);
}
export function render() {
  cam.updateProjectionMatrix(); cam.updateMatrixWorld(true); if (!FX.plain) { probe(); mirror(); } extra.forEach(f => f()); R.setRenderTarget(main); R.render(scene, cam);
  const a = airM.uniforms; a.d.value = main.depthTexture; a.iv.value.copy(cam.projectionMatrix).multiply(cam.matrixWorldInverse).invert(); a.cp.value.copy(cam.position); pass(airM, airT); soft(airT.texture, airT, airB, .8);
  soft(main.texture, hA, hB, 1, 1); soft(hA.texture, hC, hD, 1); soft(main.texture, dfA, dfB, .75);
  const q = post.uniforms; q.t.value = main.texture; q.df.value = dfA.texture; q.dep.value = main.depthTexture; q.b.value = hA.texture; q.b2.value = hC.texture; q.air.value = airT.texture; q.px.value.set(1 / W, 1 / H); q.nf.value.set(cam.near, cam.far, FX.focus, FX.blur); q.fade.value = Math.max(FX.fade, FX.cut); q.gr.value = FX.grain; q.ex.value = FX.exp; q.ar.value = cam.aspect; q.mem.value = FX.mem; pass(post, null);
}
export function measure(f) { const g = R.getContext(), px = new Uint8Array(4), sync = () => g.readPixels(0, 0, 1, 1, g.RGBA, g.UNSIGNED_BYTE, px); let w = 0; for (const k of f) { k(); render(); sync(); const t = performance.now(); render(); render(); sync(); w = Math.max(w, (performance.now() - t) / 2); } room = Math.max(6.5e5, Math.min(4.6e6, W * H * 11.5 / Math.max(1, w))); resize(); return [w, W, H]; }
let sl = 0, n = 0, dr = 0; export function adapt(ms) { if (ms > 250) return; n++; if (ms > 27) sl++; if (n < 200) return; if (sl > 110 && dr < 2) { dr++; room = W * H * .7; resize(); } n = sl = 0; }
export const info = () => R.info;
