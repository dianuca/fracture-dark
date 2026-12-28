// The house itself: loads the rooms, gives them their light, and moves what moves.
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { scene, cam, lit, L, DOORS, hideInMirror, hideInProbe } from './engine.js';
const u = v => ({ value: v }), clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), ss = (a, b, x) => (x = clamp((x - a) / (b - a)), x * x * (3 - 2 * x)), damp = (a, b, k, dt) => b + (a - b) * Math.exp(-k * dt);
export async function build(progress) {
  const gl = new GLTFLoader(), tl = new THREE.TextureLoader(); let got = {}; const total = { house: 6.5e6, ext: 6.6e5 }, load = (n, l, f) => new Promise((ok, no) => l.load(`./assets/${f}`, ok, e => { got[n] = e.loaded / (e.total || total[n]); progress?.(Math.min(1, (got.house || 0) * .8 + (got.ext || 0) * .1)); }, no));
  const cib = window.createImageBitmap; window.createImageBitmap = undefined;      // pictures inside the models load as plain images, which every host allows
  const [house, ext, la, lb, meta] = await Promise.all([load('house', gl, 'house.glb'), load('ext', gl, 'ext.glb'), load('a', tl, 'light-shell.webp'), load('b', tl, 'light-things.webp'), fetch('./assets/light.json').then(r => r.json())]);
  window.createImageBitmap = cib;
  for (const t of [la, lb]) { t.flipY = false; t.generateMipmaps = false; t.minFilter = THREE.LinearFilter; t.colorSpace = THREE.NoColorSpace; }
  const sc = { shell: new THREE.Vector3(...meta.shell), things: new THREE.Vector3(...meta.things) }, M = {}, mats = {}, parts = {};
  const use = (o, lm, s) => o.traverse(m => { if (!m.isMesh) return; const src = m.material; mats[src.name] ||= src; for (const k of ['map', 'normalMap', 'roughnessMap']) if (src[k]) src[k].anisotropy = 8; const key = src.name + (lm ? lm.uuid : ''); if (!M[key]) { const c = M[key] = new THREE.MeshStandardMaterial({ name: src.name, color: src.color, map: src.map, normalMap: src.normalMap, roughnessMap: src.roughnessMap, roughness: src.roughness, metalness: src.roughnessMap ? 0 : src.metalness, side: ['linen', 'wool'].includes(src.name) ? THREE.DoubleSide : THREE.FrontSide }); if (c.normalMap) c.normalScale.setScalar(.9); lit(c, lm, s); } if (lm) m.geometry.setAttribute('lmuv', m.geometry.attributes.uv1); m.material = M[key]; });
  for (const o of [...house.scene.children]) parts[o.name] = o;
  use(parts.shell, la, sc.shell); for (const k of ['things', 'chairA', 'chairB', 'chairC']) use(parts[k], lb, sc.things); use(parts.end, null);
  for (const k of ['shell', 'things', 'chairA', 'chairB', 'chairC', 'end']) scene.add(parts[k]);
  const exts = []; ext.scene.traverse(m => { if (m.isMesh) m.material = mats[m.material.name] || m.material; }); for (let i = 0; i < 5; i++) { const e = ext.scene.children[0].clone(true); use(e, null); e.position.z = -9.6 - i * 4.8; scene.add(e); exts.push(e); }
  /* Light under the two doors: the gap itself, and the line where it meets the floor */
  const gap = new THREE.Group(); for (const [x, c, i] of [[-.415, [1, .60, .28], 'x'], [.415, [.72, .86, 1], 'y']]) { const m = new THREE.Mesh(new THREE.PlaneGeometry(.622, .020), new THREE.ShaderMaterial({ uniforms: { b: L.uDoor, t: L.uTime }, vertexShader: 'varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: `varying vec2 u;uniform vec2 b;uniform float t;void main(){float s=1.-.8*smoothstep(.09,.0,abs(u.x-.5-.22*sin(t*.13+${x > 0 ? '2.' : '0.'})));gl_FragColor=vec4(vec3(${c})*b.${i}*s*7.*smoothstep(1.1,.2,u.y),1.);}` })); m.position.set(x, .011, .012); gap.add(m); } scene.add(gap);
  /* Lamps */
  const bulb = (o, c, k) => { const m = new THREE.ShaderMaterial({ uniforms: { v: L.uL, c: u(c) }, vertexShader: 'varying float f;void main(){vec4 p=modelViewMatrix*vec4(position,1.);f=abs(dot(normalize(normalMatrix*normal),normalize(-p.xyz)));gl_Position=projectionMatrix*p;}', fragmentShader: `varying float f;uniform vec3 v,c;void main(){gl_FragColor=vec4(c*v.${k}*(4.+16.*f*f)+vec3(.012,.011,.009),1.);}` }); o.traverse(q => { if (q.isMesh) q.material = m; }); scene.add(o); };
  bulb(parts.bulbh, new THREE.Color(1, .72, .42), 'z'); bulb(parts.bulbk, new THREE.Color(1, .66, .34), 'y');
  /* Night outside the window: a wet street, one window still lit, rain running down the glass */
  const pane = parts.pane; pane.traverse(m => { if (m.isMesh) m.material = new THREE.ShaderMaterial({ side: THREE.DoubleSide, uniforms: { t: L.uTime, l: L.uL }, vertexShader: 'varying vec3 p;void main(){p=(modelMatrix*vec4(position,1.)).xyz;gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);}', fragmentShader: `varying vec3 p;uniform float t;uniform vec3 l;
    vec3 h3(vec2 q){return fract(sin(vec3(dot(q,vec2(127.1,311.7)),dot(q,vec2(269.5,183.3)),dot(q,vec2(419.2,371.9))))*43758.55);}
    float sw(float a,float b,float x){return smoothstep(a,b,x);}
    vec2 runs(vec2 q,float T){vec2 U=q;q.y+=T*.16;vec2 a=vec2(9.,1.2),g=a*2.,id=floor(q*g);q.y+=h3(vec2(id.x,3.)).x;id=floor(q*g);vec3 n=h3(id+11.);vec2 s=fract(q*g)-vec2(.5,0.);float x=n.x-.5,y=U.y*20.,w=sin(y+sin(y));x+=w*(.5-abs(x))*(n.z-.5);x*=.7;float ti=fract(T*.13+n.z);y=(sw(0.,.85,ti)*sw(1.,.85,ti)-.5)*.9+.5;vec2 c=vec2(x,y);float d=length((s-c)*a.yx),m=sw(.38,.0,d),r=sqrt(sw(1.,y,s.y)),cd=abs(s.x-x),tr=sw(.23*r,.15*r*r,cd),tf=sw(-.02,.02,s.y-y);tr*=tf*r*r;y=fract(U.y*13.)+(s.y-.5);float dd=length(s-vec2(x,y)),dr=sw(.3,0.,dd)*max(0.,(sin(U.y*(1.-U.y)*120.)-s.y))*tr;return vec2(m+dr*r*step(.35,n.y),tr);}
    float still(vec2 q,float T){q*=34.;vec2 id=floor(q);q=fract(q)-.5;vec3 n=h3(id);vec2 c=(n.xy-.5)*.7;float d=length(q-c),f=fract(T*.05+n.z);return sw(.3,.0,d)*fract(n.z*10.)*sw(0.,.03,f)*sw(1.,.03,f);}
    float dp(vec2 q){return sw(.3,1.,still(q,t)+runs(q*1.1,t).x+runs(q*1.9+4.,t).x);}
    float bk(vec2 q,vec2 c,float r){return sw(r,r*.72,length(q-c));}
    vec3 out_(vec2 q,float b){vec3 c=mix(vec3(.030,.042,.062),vec3(.010,.015,.026),sw(-.3,.9,q.y));float roof=.12+.10*step(.0,sin(q.x*3.1+1.))+.16*step(.45,sin(q.x*1.7+2.4));c=mix(c,vec3(.006,.008,.012),sw(roof+.02+b*.08,roof-.02-b*.08,q.y));
      vec2 w=(q-vec2(.44,-.02))/vec2(.062,.085);c+=vec3(1.,.58,.24)*.55*sw(1.+b*3.,1.-b*3.,abs(w.x))*sw(1.+b*3.,1.-b*3.,abs(w.y));c+=vec3(.55,.72,1.)*(1.1*bk(q,vec2(-.52,.42),.05+b*.35)+.10*exp(-length(q-vec2(-.52,.42))*4.5));c+=vec3(1.,.62,.3)*.35*bk(q,vec2(-.10,-.26),.03+b*.3)+vec3(.8,.2,.12)*.22*bk(q,vec2(.12,-.34),.02+b*.25);return c;}
    void main(){vec2 q=vec2(-(p.z+3.25),p.y-1.62);vec3 v=normalize(p-cameraPosition);vec2 far=q+vec2(-v.z,v.y)/max(.2,-v.x)*2.2;far*=.36;vec2 e=vec2(.0016,0.);vec2 g=q*.9;float d=dp(g);vec2 n=vec2(dp(g+e.xy)-d,dp(g+e.yx)-d);float tr=max(runs(g*1.1,t).y,runs(g*1.9+4.,t).y);vec3 c=mix(out_(far,.16),out_(far-n*.9,.02),clamp(d*1.4+tr*.5,0.,1.));c+=vec3(.5,.66,1.)*max(0.,n.x+n.y)*.22;gl_FragColor=vec4(c*(.9+.25*l.x)*1.25,1.);}` }); }); scene.add(pane);
  /* Glass: only its edges and its highlights */
  parts.glass.traverse(m => { if (m.isMesh) m.material = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, uniforms: { l: L.uL, t: L.uTime }, vertexShader: 'varying vec3 n,p;void main(){p=(modelMatrix*vec4(position,1.)).xyz;n=normalize(mat3(modelMatrix)*normal);gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);}', fragmentShader: `varying vec3 n,p;uniform vec3 l;void main(){vec3 v=normalize(p-cameraPosition),N=normalize(n);if(dot(N,v)>0.)N=-N;float f=pow(1.-abs(dot(N,v)),2.6);vec3 r=reflect(v,N);float w=smoothstep(.90,.985,dot(r,normalize(vec3(-5.2,1.7,-3.25)-p)));float k=smoothstep(.95,.995,dot(r,normalize(vec3(-3.18,1.66,-3.24)-p)));gl_FragColor=vec4(vec3(.45,.6,.9)*(f*.10+w*.55)*l.x+vec3(1.,.66,.36)*(f*.20+k*3.)*l.y,1.);}` }); }); scene.add(parts.glass);
  /* Dust */
  const dn = 900, dg = new THREE.BufferGeometry(), dp = new Float32Array(dn * 3); for (let i = 0; i < dn * 3; i++) dp[i] = Math.random(); dg.setAttribute('position', new THREE.BufferAttribute(dp, 3)); const dust = new THREE.Points(dg, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { ...L, h: u(600) }, vertexShader: `uniform float uTime,h;uniform vec3 uL,uCM,uCL,uCH;${DOORS}varying vec3 c;varying float a;void main(){vec3 b=vec3(3.4,2.5,4.2),q=position*b+vec3(sin(uTime*.11+position.y*40.),uTime*.018+sin(uTime*.2+position.x*50.)*.3,cos(uTime*.09+position.x*30.))*.16;vec3 o=cameraPosition;q=mod(q-o+b*.5,b)-b*.5+o;vec3 e=vec3(0.);
    if(q.x<-1.02){vec3 M=vec3(-9.2,3.75,-2.3);vec3 w=M+(q-M)*((-5.28-M.x)/(q.x-M.x));vec2 z=abs(vec2(w.z+3.25,w.y-1.61));e+=uCM*uL.x*step(z.x,.64)*step(z.y,.57)*1.5;vec3 k=q-vec3(-3.18,1.64,-3.24);e+=uCL*uL.y*.35/(dot(k,k)+.1)*step(k.y,0.);}else if(q.x>-.84&&q.x<.84){vec3 k=q-vec3(0.,2.22,-.55);e+=uCH*uL.z*.3/(dot(k,k)+.1)*step(k.y,.0);e+=doorLight(q)*2.;}
    c=e;vec4 p=viewMatrix*vec4(q,1.);a=smoothstep(.15,.5,-p.z);gl_Position=projectionMatrix*p;gl_PointSize=min(h*.0042/max(.2,-p.z)*(.5+position.z),h*.016);}`, fragmentShader: 'varying vec3 c;varying float a;void main(){float d=length(gl_PointCoord-.5)*2.;gl_FragColor=vec4(c*a*.55*smoothstep(1.,.2,d),1.);}' })); dust.frustumCulled = false; scene.add(dust); hideInMirror.push(dust, parts.glass); hideInProbe.push(dust, parts.glass); dust.material.uniforms.h.value = innerHeight * 1.4;
  scene.traverse(o => { if (o.isMesh) { o.frustumCulled = o.name !== 'dust'; o.matrixAutoUpdate = true; } });
  const W = { walk: 0, memory: 0, end: 8, flick: 1, was: false, t: 0, dark: 0, onswap: null };
  W.update = (dt, s, holding) => {
    W.t += dt; const t = W.t; L.uTime.value = t;
    W.walk = damp(W.walk, holding && s < 1.45 ? 1 : 0, holding ? .32 : .5, dt);
    W.memory = damp(W.memory, holding && s > 1.6 && s < 3.4 ? 1 : 0, holding ? .85 : .7, dt);
    /* the longer you stand here, the further it is */
    const far = 8 + ss(.1, 1, s) * 1.6 + ease(W.walk) * 11 + ss(2, 3.4, s) * 11; W.end += (far - W.end) * (1 - Math.exp(-1.1 * dt)); L.uEnd.value = -W.end; parts.end.position.z = -W.end; gap.position.z = -W.end; exts.forEach((e, i) => e.visible = W.end > 9.6 + i * 4.8 - .1);
    const n = Math.sin(t * 41) * Math.sin(t * 17.3) * Math.sin(t * 2.1), fl = n > .55 ? .35 : 1; W.flick = damp(W.flick, fl, 30, dt);
    /* remembering: the lamp struggles, everything goes out for a moment, and the other chair is somewhere else */
    const m = W.memory, on = m > .30; if (on !== W.was) { W.was = on; W.dark = 1; W.onswap?.(on); } W.dark = Math.max(0, W.dark - dt * 3.4); const out = 1 - ss(.0, .5, W.dark);
    parts.chairA.visible = !on; parts.chairC.visible = on;
    L.uL.value.set(1.75 * (1 - .72 * ss(.3, .9, m)) * (on || m < .02 ? 1 : 1 - ss(.1, .3, m) * .55) * out, on ? 2.6 * ss(.28, .75, m) * out * (.94 + .06 * Math.sin(t * 9) * Math.sin(t * 3.7)) : 0, (1 - .75 * ss(1.4, 2.1, s) * (1 - ss(2.9, 3.6, s)) - .82 * ss(3.2, 4, s)) * W.flick);
    const breath = .5 + .5 * Math.sin(t * .5), late = ss(3.1, 4, s); L.uDoor.value.set(1.6 * (.75 + .35 * breath) * (1 + late * 1.6), 1.6 * (.75 + .35 * (1 - breath)) * (1 + late * 1.6));
  };
  const ease = x => ss(0, 1, x); W.ready = () => {}; return W;
}
