// Phong lab mo phong lai thu xe tang trinh sat: giao dien + hien thi (three.js). Vat ly o labsim.ts.
import * as THREE from "three";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";
import { GLTFLoader } from "three/addons/loaders/GLTFLoader.js";
import { RoomEnvironment } from "three/addons/environments/RoomEnvironment.js";
import { ConvexGeometry } from "three/addons/geometries/ConvexGeometry.js";
import type RAPIER from "@dimforge/rapier3d-compat";
import { motorVolt, Sim, type Opt } from "./labsim";

const QS = new URLSearchParams(location.search);
// moi lua chon giam xoc = mot phien ban xe: v1.3 nhap (tay don + lo xo) / v1.2.0 phat hanh (banh co dinh tren thanh thep)
const MODEL: Record<string, string> = {
  on: QS.get("path") ?? "products/xe-tang-trinh-sat/work/xe.forma",
  off: "products/xe-tang-trinh-sat/releases/v1.3.0/cad/xe_tang_trinh_sat_lap_rap.glb",
};
const glbCache = new Map<string, ArrayBuffer>();
const $ = <T extends HTMLElement>(id: string) => document.getElementById(id) as T;

// ---------- three ----------
const canvas = $<HTMLCanvasElement>("c");
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true });
renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
renderer.shadowMap.enabled = true;
const scene = new THREE.Scene();
scene.background = new THREE.Color(0x1a1d22);
scene.environment = new THREE.PMREMGenerator(renderer).fromScene(new RoomEnvironment(), 0.04).texture;
scene.environmentIntensity = 0.5;
const sun = new THREE.DirectionalLight(0xffffff, 2.2);
sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048);
Object.assign(sun.shadow.camera, { left: -0.6, right: 0.6, top: 0.6, bottom: -0.6, near: 0.1, far: 8 });
scene.add(sun, sun.target, new THREE.HemisphereLight(0xffffff, 0x334455, 0.5));
const camera = new THREE.PerspectiveCamera(50, 1, 0.005, 50);
camera.position.set(-0.4, 0.25, 0.1);
const orbit = new OrbitControls(camera, canvas);
orbit.enableDamping = true; orbit.enabled = false; orbit.enablePan = false;
orbit.minDistance = 0.15; orbit.maxDistance = 2; orbit.maxPolarAngle = Math.PI * 0.48;   // tu do: xoay quanh xe, khong chui xuong dat
const prevCar = new THREE.Vector3();
let chase = true;
function resize() { renderer.setSize(innerWidth, innerHeight, false); camera.aspect = innerWidth / innerHeight; camera.updateProjectionMatrix(); }
addEventListener("resize", resize); resize();

const MAT: Record<string, THREE.Material> = {
  ground: new THREE.MeshStandardMaterial({ color: 0x3a4048, roughness: 0.95 }),
  obs: new THREE.MeshStandardMaterial({ color: 0x8a7350, roughness: 0.85 }),
  rock: new THREE.MeshStandardMaterial({ color: 0x777a80, roughness: 0.9 }),
};
function addMesh(m: THREE.Mesh) { m.receiveShadow = m.castShadow = true; scene.add(m); }
const hooks = {
  box(c: THREE.Vector3, h: THREE.Vector3, q: THREE.Quaternion, kind: string) {
    const m = new THREE.Mesh(new THREE.BoxGeometry(h.x * 2, h.y * 2, h.z * 2), MAT[kind]); m.position.copy(c); m.quaternion.copy(q); addMesh(m);
    if (kind === "ground") { const g = new THREE.GridHelper(8, 80, 0x556070, 0x2c333d); g.position.set(1, 0.0005, -1.4); scene.add(g); }
  },
  hull(pts: THREE.Vector3[], kind: string) { const m = new THREE.Mesh(new ConvexGeometry(pts), MAT[kind]); addMesh(m); return m; },
  label(t: string, x: number, y: number, z: number) {
    const c = document.createElement("canvas"); c.width = 512; c.height = 96;
    const g = c.getContext("2d")!; g.fillStyle = "#fff"; g.font = "bold 56px system-ui"; g.textAlign = "center"; g.fillText(t, 256, 70);
    const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: new THREE.CanvasTexture(c), depthTest: false }));
    s.position.set(x, y + 0.05, z); s.scale.set(0.2, 0.0375, 1); scene.add(s);
  },
};

// ---------- vat ly ----------
await Sim.init();
const opt: Opt = { duoi: QS.get("duoi") ?? "on", vbat: +(QS.get("vbat") ?? 7.8), driver: QS.get("driver") ?? "l298", susp: QS.get("susp") ?? "on", pin: QS.get("pin") ?? "top", lane: +(QS.get("lane") ?? 0) };
for (const id of ["driver", "susp", "pin", "duoi"] as const) $<HTMLSelectElement>(id).value = opt[id]!;
const sim = new Sim(opt, hooks);
let snapCam = true;
function rebuild() {
  sim.buildVehicle(); snapCam = true;
  const v = sim.veh!;
  $("mass").textContent = `${(v.mass * 1000).toFixed(0)} g`;
  $("cg").textContent = `${(v.cgH * 1000).toFixed(0)} mm`;
  $("tip").textContent = `ngang ${v.tipSide.toFixed(0)}°`;
}
rebuild();

// ---------- mo hinh hien thi ----------
interface VisPart { node: THREE.Object3D; body: string; M0: THREE.Matrix4 }
const vis: VisPart[] = [];
function bodyOf(name: string): string {
  let m: RegExpMatchArray | null;
  if (/^(pw0|ns1|tn1)$/.test(name)) return "sR";
  if (/^(tw0|ns2|tn2)$/.test(name)) return "sL";
  if (name === "pw4") return "iR";
  if (name === "tw4") return "iL";
  if ((m = name.match(/^pw([123])$/))) return `wR${m[1]}`;
  if ((m = name.match(/^tw([123])$/))) return `wL${m[1]}`;
  if ((m = name.match(/^(?:tda|rda|na)([123])$/))) return `aR${m[1]}`;
  if ((m = name.match(/^(?:tdb|rdb|nb)([123])$/))) return `aL${m[1]}`;
  return "chassis";
}
async function loadModel() {
  const path = MODEL[opt.susp];
  $("loading").style.display = ""; $("loading").textContent = "Đang nạp mô hình xe…";
  let buf = glbCache.get(path);
  if (!buf) {
    const res = await fetch(`/api/model?path=${encodeURIComponent(path)}`);
    if (!res.ok) throw new Error(`Không nạp được ${path}`);
    buf = await res.arrayBuffer(); glbCache.set(path, buf);
  }
  // xoa mo hinh cu
  for (const p of [...vis, ...springs]) p.node.removeFromParent();
  for (const c of Object.values(chain)) { for (const l of c.links) l.node.removeFromParent(); c.links = []; c.s = 0; c.prev = null; }
  vis.length = 0; springs.length = 0;
  const root = (await new GLTFLoader().parseAsync(buf.slice(0), "")).scene;
  root.updateMatrixWorld(true);
  const bb = new THREE.Box3().setFromObject(root.getObjectByName("k") ?? root);
  const s = 0.155 / (bb.max.x - bb.min.x);   // than dai 155 mm
  const fix = new THREE.Matrix4().makeScale(s, s, s);
  for (const n of [...root.children]) {
    const M0 = fix.clone().multiply(n.matrixWorld);
    n.removeFromParent(); n.matrixAutoUpdate = false;
    n.traverse((o) => { if ((o as THREE.Mesh).isMesh) { o.castShadow = true; o.receiveShadow = true; } });
    scene.add(n);
    vis.push({ node: n, body: bodyOf(n.name), M0 });
  }
  setupExtras();
  $("loading").style.display = "none";
}
const _q = new THREE.Quaternion(), _v = new THREE.Vector3(), ONE = new THREE.Vector3(1, 1, 1);
function bodyMat(b: RAPIER.RigidBody) { const t = b.translation(), r = b.rotation(); return new THREE.Matrix4().compose(_v.set(t.x, t.y, t.z), _q.set(r.x, r.y, r.z, r.w), ONE); }
function relAngleZ(a: RAPIER.RigidBody, b: RAPIER.RigidBody) {
  const qa = a.rotation(), qb = b.rotation();
  const rel = new THREE.Quaternion(qa.x, qa.y, qa.z, qa.w).invert().multiply(new THREE.Quaternion(qb.x, qb.y, qb.z, qb.w));
  return 2 * Math.atan2(rel.z, rel.w);
}
// ---- xich chay: moi mat noi suy giua vi tri nghi cua minh va mat ke tiep theo quang duong xich ----
interface Link { node: THREE.Object3D; p: THREE.Vector3; q: THREE.Quaternion; s: THREE.Vector3 }
const chain: Record<string, { links: Link[]; dir: number; s: number; prev: number | null }> = { R: { links: [], dir: 1, s: 0, prev: null }, L: { links: [], dir: 1, s: 0, prev: null } };
let lastVeh: unknown = null;
// xich hinh chay cung toc do mat tiep dat cua banh sao trong mo phong (r 23.2 mm) -> mat xich duoi dung yen so voi dat
const PITCH = 0.01004, R_PITCH = 0.0232;
// ---- lo xo: co theo goc tay don (can 16 mm), dau co dinh o khoi chan x = P - 16.6 ----
const springs: { node: THREE.Object3D; M0: THREE.Matrix4; arm: string; xs: number }[] = [];
function setupExtras() {
  for (const side of ["R", "L"] as const) {
    const re = side === "R" ? /^pm(\d+)$/ : /^tm(\d+)$/;
    const ls = vis.filter((p) => re.test(p.node.name)).sort((a, b) => +a.node.name.match(/\d+/)![0] - +b.node.name.match(/\d+/)![0]);
    const c = chain[side];
    c.links = ls.map((p) => { const L = { node: p.node, p: new THREE.Vector3(), q: new THREE.Quaternion(), s: new THREE.Vector3() }; p.M0.decompose(L.p, L.q, L.s); return L; });
    if (c.links.length > 2) {
      let i0 = 0; c.links.forEach((l, i) => { if (l.p.y < c.links[i0].p.y) i0 = i; });
      const nx = c.links[(i0 + 1) % c.links.length].p.x - c.links[i0].p.x;
      c.dir = nx > 0 ? 1 : -1;     // chi so tang theo +x o doan duoi?
    }
    for (const p of ls) vis.splice(vis.indexOf(p), 1);
  }
  for (const p of [...vis]) {
    const m = p.node.name.match(/^lx([ab])([123])$/);
    if (!m) continue;
    const P = [27.5, 57, 86.5][+m[2] - 1];
    springs.push({ node: p.node, M0: p.M0, arm: `a${m[1] === "a" ? "R" : "L"}${m[2]}`, xs: (P - 16.6) * 0.001 });
    vis.splice(vis.indexOf(p), 1);
  }
}
function syncVis() {
  const v = sim.veh; if (!v) return;
  for (const p of vis) if (/_d$/.test(p.node.name)) p.node.visible = opt.duoi === "on";
  const cache = new Map<string, THREE.Matrix4>();
  const Tof = (body: string) => {
    let T = cache.get(body);
    if (!T) { T = bodyMat(body === "chassis" ? v.chassis : v.bodies.get(body)!).multiply(v.rest.get(body)!.clone().invert()); cache.set(body, T); }
    return T;
  };
  for (const p of vis) p.node.matrix.copy(Tof(p.body)).multiply(p.M0);
  const Tc = Tof("chassis");
  if (lastVeh !== v) { lastVeh = v; for (const c of Object.values(chain)) c.prev = null; }
  for (const side of ["R", "L"] as const) {
    const c = chain[side], n = c.links.length; if (!n) continue;
    const sp = v.bodies.get(`s${side}`); if (!sp) continue;
    const ang = relAngleZ(v.chassis, sp);
    if (c.prev !== null) { let d = ang - c.prev; if (d > Math.PI) d -= 2 * Math.PI; if (d < -Math.PI) d += 2 * Math.PI; c.s += (-d * R_PITCH) / PITCH; }
    c.prev = ang;
    const sh = c.s * c.dir, base = Math.floor(sh), f = sh - base;
    for (let i = 0; i < n; i++) {
      const a = c.links[(((i - base) % n) + n) % n], b = c.links[(((i - base - 1) % n) + n) % n];
      _v.copy(a.p).lerp(b.p, f); _q.copy(a.q).slerp(b.q, f);
      c.links[i].node.matrix.copy(Tc).multiply(new THREE.Matrix4().compose(_v, _q, a.s));
    }
  }
  for (const sp of springs) {
    const arm = v.bodies.get(sp.arm); if (!arm) continue;
    const th = relAngleZ(v.chassis, arm), L0 = 0.0132, k = Math.max(0.3, (L0 - 0.016 * Math.sin(th)) / L0);
    const S = new THREE.Matrix4().makeTranslation(sp.xs, 0, 0).multiply(new THREE.Matrix4().makeScale(k, 1, 1)).multiply(new THREE.Matrix4().makeTranslation(-sp.xs, 0, 0));
    sp.node.matrix.copy(Tc).multiply(S).multiply(sp.M0);
  }
}
// ---------- dieu khien ----------
const keys = new Set<string>(QS.get("auto") ? QS.get("auto")!.split(",") : []);
addEventListener("keydown", (e) => {
  const k = e.key.toLowerCase(); keys.add(k);
  if (k === "r") rebuild();
  if (k === "c") toggleCam();
  if (/^[1-9]$/.test(k)) { opt.lane = +k - 1; rebuild(); }
});
addEventListener("keyup", (e) => keys.delete(e.key.toLowerCase()));
addEventListener("blur", () => keys.clear());
document.querySelectorAll<HTMLButtonElement>("#touch button").forEach((b) => {
  const k = ({ lf: "w", lb: "s", rf: "arrowup", rb: "arrowdown" } as Record<string, string>)[b.dataset.k!];
  b.addEventListener("pointerdown", () => keys.add(k)); b.addEventListener("pointerup", () => keys.delete(k)); b.addEventListener("pointerleave", () => keys.delete(k));
});
document.querySelectorAll<HTMLButtonElement>("[data-lane]").forEach((b) => b.addEventListener("click", () => { opt.lane = +b.dataset.lane!; rebuild(); b.blur(); }));
$("reset").addEventListener("click", () => rebuild());
$("cam").addEventListener("click", () => toggleCam());
for (const id of ["driver", "susp", "pin", "duoi"] as const) $<HTMLSelectElement>(id).addEventListener("change", async (e) => {
  opt[id] = (e.target as HTMLSelectElement).value; (e.target as HTMLElement).blur();
  if (id === "susp") { try { await loadModel(); } catch (err) { $("loading").textContent = String(err); } }
  rebuild();
});
function showVolt() {
  const m = motorVolt(opt.driver, opt.vbat!);
  $("vbv").textContent = opt.vbat!.toFixed(1); $("vmv").textContent = `${m.v0.toFixed(1)} V không tải, ~${m.vst.toFixed(1)} V khi kẹt`;
}
showVolt();
$<HTMLInputElement>("vbat").value = String(opt.vbat);
$<HTMLInputElement>("vbat").addEventListener("input", (e) => { opt.vbat = +(e.target as HTMLInputElement).value; showVolt(); });
$<HTMLSelectElement>("driver").addEventListener("change", showVolt);
$<HTMLInputElement>("mu").addEventListener("input", (e) => { const mu = +(e.target as HTMLInputElement).value; $("muv").textContent = mu.toFixed(2); sim.setMu(mu); });
function toggleCam() { chase = !chase; orbit.enabled = !chase; if (!chase) orbit.target.copy(sim.state().pos); }
function input() {
  // lai kieu xe tang: moi ben mot motor. W/S = xich trai, ↑/↓ = xich phai (Q/A, P/L cung duoc)
  const L = (keys.has("w") || keys.has("q") ? 1 : 0) - (keys.has("s") || keys.has("a") ? 1 : 0);
  const R = (keys.has("arrowup") || keys.has("p") ? 1 : 0) - (keys.has("arrowdown") || keys.has("l") ? 1 : 0);
  const slow = keys.has("shift") ? 0.4 : 1;
  return [L * slow, R * slow];
}

// ---------- HUD ----------
function hud() {
  const s = sim.state();
  $("spd").textContent = `${(s.speed * 100).toFixed(1)} cm/s`;
  $("pitch").textContent = `${s.pitch.toFixed(1)}°`;
  $("roll").textContent = `${s.roll.toFixed(1)}°`;
  $("tl").textContent = `${(sim.thrL * 100).toFixed(0)}%`; $("tr").textContent = `${(sim.thrR * 100).toFixed(0)}%`;
  $("bl").style.width = `${Math.abs(sim.thrL) * 100}%`; $("br").style.width = `${Math.abs(sim.thrR) * 100}%`;
  const w = $("warn");
  if (s.upY < 0) { w.style.display = "block"; w.textContent = "✖ ĐÃ LẬT — bấm R"; }
  else if (Math.abs(s.pitch) > 40 || Math.abs(s.roll) > 35) { w.style.display = "block"; w.textContent = "⚠ SẮP LẬT"; }
  else w.style.display = "none";
}

// ---------- vong lap ----------
try { await loadModel(); } catch (e) { $("loading").textContent = String(e); }
$("loading").style.display = "none";
let acc = 0, last = performance.now();
const camPos = new THREE.Vector3(), camTgt = new THREE.Vector3();
renderer.setAnimationLoop(() => {
  const now = performance.now(), dt = Math.min(0.05, (now - last) / 1000); last = now;
  const [tl, tr] = input();
  acc += dt; let n = 0;
  while (acc >= sim.world.timestep && n < 12) { sim.control(tl, tr, sim.world.timestep); sim.step(); acc -= sim.world.timestep; n++; }
  syncVis(); sim.syncRocks();
  const s = sim.state(), t = s.pos;
  sun.position.set(t.x + 1.5, t.y + 3, t.z + 1); sun.target.position.copy(t);
  if (chase) {
    const yaw = s.fwd.clone(); yaw.y = 0; yaw.normalize();
    camTgt.copy(t).add(new THREE.Vector3(0, 0.04, 0)).addScaledVector(yaw, 0.06);
    camPos.copy(t).addScaledVector(yaw, -0.36).add(new THREE.Vector3(0, 0.18, 0)).addScaledVector(new THREE.Vector3(-yaw.z, 0, yaw.x), 0.14);
    if (snapCam) { camera.position.copy(camPos); snapCam = false; } else camera.position.lerp(camPos, 0.1);
    camera.lookAt(camTgt);
  } else {
    // camera tu do bam theo xe: keo chuot xoay quanh xe, cuon de zoom
    const d = t.clone().sub(prevCar);
    camera.position.add(d); orbit.target.copy(t).add(new THREE.Vector3(0, 0.03, 0));
    orbit.update();
  }
  prevCar.copy(t);
  hud();
  renderer.render(scene, camera);
});
