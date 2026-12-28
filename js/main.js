// One slow walk through the house. Scroll moves the camera, holding does something to the room.
import * as E from './engine.js';
import { build, S } from './house.js';
import * as A from './sound.js';
const $ = id => document.getElementById(id), clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), touch = matchMedia('(pointer:coarse)').matches, O = { still: matchMedia('(prefers-reduced-motion:reduce)').matches };
try { O.still = localStorage.neitherStill ? localStorage.neitherStill === '1' : O.still; } catch {}
const LAST = S.end, HOLD = 'Hold to remember.';
/*   name, what is said, what can be done, and the tired voice that goes quiet while you hold */
const T = [null,
  ['The hall', 'From outside, it always looks empty.', HOLD, 'You should have chosen by now.'],
  ['The mirror', 'This is what they see.', HOLD, 'Don\u2019t let them look too long.'],
  ['The table', 'I still set the table for who we used to be.', HOLD, 'You were happier then.'],
  ['The key', 'It opens the door on the right. I have had it since spring.', HOLD, 'What if you lose what you have?'],
  ['The hall, again', 'It gets longer every time I wait.', 'Hold to walk to the doors.', 'Not yet. Not like this.'],
  ['The window', 'Everyone is home. I can see all of them.', HOLD, 'They are fine without you.'],
  ['The small room', 'It was simpler here. Then I grew up all at once.', HOLD, 'You can\u2019t go back.'],
  ['The picture', 'I had already stood there once.', HOLD, 'And you still don\u2019t know.'],
  ['The bed', 'It rains in here. I still sleep on my side.', HOLD, 'People leave. You know that.'],
  ['The doors', 'On the left, everything I know. On the right, everything I don\u2019t.', '', 'I was only ever scared.'], null];
const ENDS = { left: ['I went back.', 'It was warm, and it was over.'], right: ['I looked.', 'I couldn\u2019t see anything yet. I didn\u2019t close it.'], none: ['I stayed a while.', 'It was quiet. For once, that was enough.'] };
/*        s      camera                look at               focus */
const KEY = [[0, [.02, 1.52, 1.75], [0, 1.30, -6], 5.5], [1, [.03, 1.50, .35], [0, 1.22, -8], 5], [1.5, [-.12, 1.50, -1.15], [.35, 1.40, -4.6], 3], [2, [-.28, 1.50, -2.31], [.843, 1.47, -2.45], 2.1], [2.34, [-.20, 1.50, -2.55], [.15, 1.38, -4.8], 2.6], [2.64, [-.04, 1.49, -2.92], [-3.0, 1.18, -3.6], 2.6],
  [3, [-1.22, 1.46, -3.12], [-3.55, .98, -3.34], 2.1], [3.5, [-1.85, 1.30, -3.02], [-3.2, .82, -3.34], 1.5], [4, [-2.42, 1.17, -3.05], [-3.02, .74, -3.37], .78], [4.38, [-1.5, 1.42, -3.15], [-3.0, 1.0, -3.4], 2], [4.62, [-.5, 1.50, -3.3], [-.25, 1.35, -5.2], 3], [5, [.0, 1.48, -4.0], [0, 1.18, -14], 7],
  [5.42, [.10, 1.50, -6.0], [-.9, 1.36, -8.2], 2.6], [5.68, [-.48, 1.48, -7.08], [-4.0, 1.28, -7.5], 3], [6, [-2.05, 1.46, -7.28], [-5.2, 1.36, -7.80], 4], [6.3, [-1.62, 1.47, -7.24], [-1.95, 1.36, -9.1], 2], [6.52, [-.52, 1.49, -6.95], [.75, 1.36, -7.55], 2], [6.74, [.42, 1.48, -5.62], [2.9, 1.10, -5.72], 2.6],
  [7, [1.36, 1.42, -5.32], [3.55, .72, -5.78], 2.3], [7.5, [2.35, 1.20, -5.12], [3.30, .82, -4.55], 1.1], [8, [2.985, .98, -4.92], [3.135, .815, -4.20], .74], [8.28, [2.35, 1.22, -5.06], [2.15, 1.18, -3.9], 1.2], [8.48, [1.36, 1.44, -5.32], [-.2, 1.34, -5.3], 1.6], [8.66, [.10, 1.49, -6.5], [-.05, 1.36, -8.8], 3], [8.82, [.36, 1.49, -8.12], [2.0, 1.22, -9.2], 2.4],
  [9, [1.40, 1.50, -8.50], [3.35, .66, -10.35], 2.6], [9.36, [.92, 1.49, -8.44], [1.55, 1.30, -10.4], 2.2], [9.62, [.16, 1.46, -7.9], [-.05, 1.22, -10.2], 2.4], [10, [0, 1.40, -6.95], [0, 1.02, -10.2], 3.2], [11, [0, 1.36, -7.35], [0, 1.04, -10.2], 2.8]];
const spline = (() => { const n = KEY.length, get = (i, k) => k < 3 ? KEY[i][1][k] : k < 6 ? KEY[i][2][k - 3] : KEY[i][3], tan = []; for (let i = 0; i < n; i++) { tan[i] = []; for (let k = 0; k < 7; k++) { if (!i || i === n - 1) { tan[i][k] = 0; continue; } const a = (get(i, k) - get(i - 1, k)) / (KEY[i][0] - KEY[i - 1][0]), b = (get(i + 1, k) - get(i, k)) / (KEY[i + 1][0] - KEY[i][0]); tan[i][k] = a * b <= 0 ? 0 : 2 * a * b / (a + b); } }
  return s => { let i = 0; while (i < n - 2 && s > KEY[i + 1][0]) i++; const h = KEY[i + 1][0] - KEY[i][0], t = clamp((s - KEY[i][0]) / h), a = t * t * (3 - 2 * t), b = t * (1 - t) * (1 - t), c = -t * t * (1 - t); return Array.from({ length: 7 }, (_, k) => get(i, k) + (get(i + 1, k) - get(i, k)) * a + (b * tan[i][k] + c * tan[i + 1][k]) * h); }; })();
let hand = 0, W, s = 0, goal = 0, rest = 0, vel = 0, idle = 0, rolled = 0, stop = -1, holding = false, holdT, down = null, ready = false, paused = false, last = 0, beat = 1 / 60, ptr = [0, 0], look = [0, 0], step_ = 0, way = 0, bow = 0, lean_ = [0, 0];
/* A held frame of the title until everything has arrived */
const say = k => { stop = k; const c = $('copy'); c.classList.add('off'); $('intro').classList.toggle('off', k !== 0); $('end').classList.add('off'); $('end').inert = true; $('b-start').classList.toggle('off', k !== 0); $('pick').classList.toggle('off', k !== S.doors); $('pick').inert = k !== S.doors; document.body.classList.toggle('atdoors', k === S.doors); clearTimeout(say.t); clearTimeout(say.v);
  if (T[k]) say.t = setTimeout(() => { ['name', 'line', 'act', 'voice'].forEach((id, i) => $(id).textContent = T[k][i]); $('voice').classList.remove('on'); c.classList.remove('off'); say.v = setTimeout(() => $('voice').classList.add('on'), 2600); }, 450);
  if (k === LAST) { const e = ENDS[W?.chosen || 'none']; $('e1').textContent = e[0]; $('e2').textContent = e[1]; say.t = setTimeout(() => { $('end').classList.remove('off'); $('end').inert = false; }, W?.chosen ? 900 : 3200); }
  document.querySelectorAll('#rail button').forEach((b, i) => b.setAttribute('aria-current', i === k)); };
const go = k => { way = 0; goal = rest = clamp(k, 0, LAST); idle = 0; wake(); }, wake = () => { if (!paused) { A.start(); A.wake(); } };
addEventListener('wheel', e => { e.preventDefault(); if (paused || !ready) return; wake(); const n = performance.now(), raw = e.deltaY * (e.deltaMode === 1 ? 34 : e.deltaMode === 2 ? 600 : 1), click = Math.abs(raw) >= 90 && n - rolled > 60; if (n - rolled > 200) rest = Math.round(goal); rolled = n; if (!raw) return; way = Math.sign(raw); idle = 0; goal = clamp(goal + (click ? way * .42 : clamp(raw, -70, 70) / 700), Math.max(0, rest - 1), Math.min(LAST, rest + 1)); }, { passive: false });
addEventListener('keydown', e => { if (paused || !ready || e.target.closest?.('dialog')) return; const d = { ArrowDown: 1, ArrowRight: 1, PageDown: 1, ArrowUp: -1, ArrowLeft: -1, PageUp: -1 }[e.code]; if (d) { e.preventDefault(); go(Math.round(goal) + d); } else if (e.code === 'Space' && document.activeElement?.tagName !== 'BUTTON') { e.preventDefault(); if (!e.repeat) { wake(); holding = true; } } else if (e.code === 'Escape') { e.preventDefault(); $('leave').showModal(); halt(true); } });
addEventListener('keyup', e => { if (e.code === 'Space') holding = false; });
const cv = $('c'); cv.addEventListener('pointerdown', e => { if (!ready || paused) return; wake(); down = { id: e.pointerId, x: e.clientX, y: e.clientY, g: goal, touch: e.pointerType !== 'mouse' }; rest = Math.round(goal); cv.setPointerCapture?.(e.pointerId); clearTimeout(holdT); holdT = setTimeout(() => { if (down && !down.scroll) holding = true; }, down.touch ? 170 : 60); });
addEventListener('pointermove', e => { ptr = [e.clientX / innerWidth * 2 - 1, 1 - e.clientY / innerHeight * 2]; if (down?.touch && e.pointerId === down.id && !holding) { const dy = down.y - e.clientY; if (Math.abs(dy) > 10) { clearTimeout(holdT); down.scroll = true; } if (down.scroll) { way = Math.sign(dy); idle = 0; goal = clamp(down.g + dy / innerHeight * 1.5, Math.max(0, rest - 1), Math.min(LAST, rest + 1)); } } });
const lift = () => { clearTimeout(holdT); down = null; holding = false; if (ready) wake(); }; addEventListener('pointerup', lift); addEventListener('pointercancel', lift); addEventListener('blur', () => holding = false); cv.addEventListener('contextmenu', e => e.preventDefault());
cv.addEventListener('webglcontextlost', e => { e.preventDefault(); paused = true; A.hush(); }); cv.addEventListener('webglcontextrestored', () => location.reload());
const halt = v => { paused = v; holding = false; if (v) A.hush(); else { wake(); last = 0; } };
document.addEventListener('visibilitychange', () => document.hidden ? A.hush() : !paused && ready && A.wake());
$('b-set').onclick = () => { $('set').showModal(); halt(true); }; $('b-leave').onclick = () => { $('leave').showModal(); halt(true); }; $('set').addEventListener('close', () => halt(false)); $('leave').addEventListener('close', () => { if ($('leave').returnValue === 'out') { $('leave').returnValue = ''; $('gone').hidden = false; $('b-back').focus(); } else halt(false); }); $('b-back').onclick = () => { $('gone').hidden = true; halt(false); };
$('o-sound').onchange = e => A.sound(e.target.checked); $('o-still').checked = O.still; $('o-still').onchange = e => { O.still = e.target.checked; try { localStorage.neitherStill = O.still ? '1' : '0'; } catch {} }; $('b-start').onclick = () => go(1); $('b-again').onclick = () => { E.FX.fade = 1; s = goal = rest = 0; vel = 0; bow = 0; W.reset(); say(0); wake(); }; if (touch) $('b-start').textContent = 'Swipe up';
function pose() {
  const p = spline(s), t = W.t, c = E.cam, a = c.aspect, hold = W.walk * W.walk * (3 - 2 * W.walk), m = O.still ? .15 : 1; let [x, y, z, lx, ly, lz, f] = p;
  if (hold > .001) { const d = hold * 3.0; z -= d; lz -= d; step_ += holding ? 1 / 60 * 5.2 : 0; y += Math.sin(step_) * .014 * hold * m; x += Math.sin(step_ * .5) * .012 * hold * m; f += hold * 4; }
  if (a < 1.1) { const k = clamp(1 - Math.abs(s - S.table) * 2.4) * clamp((1.1 - a) * 2); x += 1.42 * k; z -= .10 * k; f += 1.4 * k; }      // a tall screen needs to stand further back to see both chairs
  /* at the doors: a step toward the one being opened; or, for neither, down to the floor, where somebody is already sitting */
  { const l = W.left, q = W.right, e = Math.max(l, q), g = (q - l); lean_[0] += (g - lean_[0]) * .05; x += lean_[0] * .20; lx += lean_[0] * .34; z -= e * .32; const n = Math.max(0, Math.min(1, (s - S.doors - .05) / .9)) * (W.chosen ? 0 : 1), b = n * n * (3 - 2 * n); bow += (b - bow) * .05; const E_ = W.end; x += (.03 - x) * bow; y += (.92 - y) * bow; z += (-E_ + 2.75 - z) * bow; lx += (.0 - lx) * bow; ly += (.20 - ly) * bow; lz += (-E_ + .2 - lz) * bow; f += (2.4 - f) * bow; }
  look[0] += (ptr[0] - look[0]) * .03; look[1] += (ptr[1] - look[1]) * .03; const r = Math.hypot(lx - x, lz - z);
  x += m * (Math.sin(t * .31) * .010 + Math.sin(t * .83) * .003); y += m * (Math.sin(t * .43) * .008 + Math.sin(t * 1.07) * .002);
  const ax = (touch ? 0 : look[0] * .05 * m) + m * Math.sin(t * .23) * .006, dx = lx - x, dz = lz - z; c.position.set(x, y, z); c.lookAt(x + dx * Math.cos(ax) - dz * Math.sin(ax), ly + (touch ? 0 : look[1] * .035 * r * m), z + dx * Math.sin(ax) + dz * Math.cos(ax)); c.rotateZ(m * Math.sin(t * .19) * .003);
  const near = Math.max(0, 1 - Math.abs(s - S.key) * 1.6, 1 - Math.abs(s - S.picture) * 2.4), v = 44 - 8 * near; c.fov = a < 1.5 ? Math.min(72, 2 * Math.atan(Math.tan(v * Math.PI / 360) * Math.pow(1.5 / a, .62)) * 180 / Math.PI) : v; E.FX.focus = f; E.FX.blur = (.55 + .45 * near) * (1 - .85 * clamp(1.4 - Math.abs(s - S.window) * 2.2)) * (1 - .7 * clamp(1.2 - Math.abs(s - S.mirror) * 2.4)); E.FX.mem += (W.mem - E.FX.mem) * .1;
}
function step(dt, draw = true) {
  idle += dt; const base = Math.round(goal), lean = goal - rest, near = clamp(!holding && Math.abs(lean) > .05 && Math.abs(lean) <= .5 && Math.sign(lean) === way ? rest + way : base, 0, LAST);
  if (idle > .12) goal += (near - goal) * (1 - Math.exp(-Math.min(2.4, (idle - .12) * 8) * dt)); if (Math.abs(near - goal) < .001) { goal = near; if (idle > .5) { rest = near; way = 0; } }
  { const w = 2 / (O.still ? .4 : 1.05), x = w * dt, q = 1 / (1 + x + .48 * x * x + .235 * x * x * x), d = s - goal, tv = (vel + w * d) * dt; vel = (vel - w * tv) * q; s = goal + (d + tv) * q; }
  const k = Math.round(s); if (k !== stop && Math.abs(s - k) < .16) say(k); else if (stop >= 0 && Math.abs(s - stop) > .24) { stop = -1; clearTimeout(say.t); clearTimeout(say.v); for (const i of ['copy', 'intro', 'end', 'b-start', 'pick', 'msg']) $(i).classList.add('off'); }
  W.side = hand || (ptr[0] < 0 ? -1 : 1); W.update(dt, s, holding || !!hand); $('act').style.opacity = holding ? 0 : ''; $('voice').style.opacity = holding ? 0 : ''; E.FX.fade += (0 - E.FX.fade) * (1 - Math.exp(-dt * .8)); pose(); A.run(s, W, Math.max(Math.abs(vel) * 1.6, holding && Math.abs(s - S.again) < .35 ? .8 : 0)); if (draw) E.render();
}
function loop(n) { requestAnimationFrame(loop); if (paused || !ready || window.__still) { last = 0; return; } const raw = last ? n - last : 16.7; last = n; beat += (clamp(raw / 1000, 1 / 144, .05) - beat) * .12; step(raw > 50 ? .05 : beat); E.adapt(raw); }
(async () => {
  const fail = m => { $('note').textContent = m; $('b-start').hidden = $('bar').hidden = true; document.body.classList.add('ready'); };
  try { E.init(cv); } catch (e) { console.error(e); return fail('This piece needs WebGL 2, and this browser could not start it. Try a current browser with hardware acceleration on.'); }
  try { W = await build(p => $('load').style.transform = `scaleX(${p})`); } catch (e) { console.error(e); return fail('The house could not be loaded. Check the connection and reload the page.'); }
  W.onphone = () => { A.buzz(); const m = $('msg'); m.classList.remove('off'); clearTimeout(m.t); m.t = setTimeout(() => m.classList.add('off'), 9500); };
  W.onchoose = k => { A.creak(.5, k === 'left' ? -.4 : .4); hand = 0; setTimeout(() => { if (stop === S.doors) go(S.end); }, 1500); };
  for (const [id, v] of [['b-l', -1], ['b-r', 1]]) $(id).onclick = () => { wake(); hand = hand === v ? 0 : v; A.creak(.35, v * .4); }; $('b-n').onclick = () => { hand = 0; go(S.end); };
  const names = ['Neither', ...T.slice(1, -1).map(t => t[0]), 'The end']; $('rail').innerHTML = names.map((n, i) => `<button aria-label="${n}"></button>`).join(''); [...$('rail').children].forEach((b, i) => b.onclick = () => go(i));
  const at = (q, h, n = 1) => { s = goal = q; for (let i = 0; i < n; i++) { W.update(.05, q, h); pose(); } }; W.update(.016, 0, false); pose(); E.probe(true); E.probe(true);
  /* show the graphics card everything once, so nothing has to be prepared in the middle of a scene */
  const all = []; E.scene.traverse(o => { all.push([o, o.visible, o.frustumCulled]); o.visible = true; o.frustumCulled = false; }); W.end = 34; at(S.mirror, true, 2); all.forEach(a => a[0].visible = true); E.render(); all.forEach(([o, v, f]) => { o.visible = v; o.frustumCulled = f; });
  W.reset(); W.fit = E.measure([() => at(S.table, true, 60), () => at(S.small, true, 60), () => at(S.mirror, true, 60), () => at(S.bed, true, 60)]); W.reset(); for (let i = 0; i < 40; i++) at(0, false); W.reset(); s = goal = rest = 0; E.FX.mem = 0; bow = 0; E.probe(true);
  ready = true; document.body.classList.add('ready'); say(0); requestAnimationFrame(loop);
})();
window.neither = { step, E, A, S, go: k => { s = goal = rest = k; vel = 0; idle = 9; way = 0; }, set hold(v) { holding = v; }, set ptr(v) { ptr = v; }, get s() { return s; }, get W() { return W; }, get stop() { return stop; } };
