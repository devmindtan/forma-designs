// Phong lab mo phong robot nhen: giao dien + hien thi (three.js). Vat ly + bo dieu khien o nhensim.ts.
import * as THREE from "three";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";
import { GLTFLoader } from "three/addons/loaders/GLTFLoader.js";
import { RoomEnvironment } from "three/addons/environments/RoomEnvironment.js";
import type RAPIER from "@dimforge/rapier3d-compat";
import { Sim, G, DUNG, F, LANE_NAME, OPT, fk } from "./nhensim";

const QS = new URLSearchParams(location.search);
const MODEL = QS.get("path") ?? "products/robot-nhen/src/robot_nhen.forma";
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
Object.assign(sun.shadow.camera, { left: -0.5, right: 0.5, top: 0.5, bottom: -0.5, near: 0.1, far: 8 });
scene.add(sun, sun.target, new THREE.HemisphereLight(0xffffff, 0x334455, 0.5));
const camera = new THREE.PerspectiveCamera(50, 1, 0.005, 50);
camera.position.set(-0.35, 0.25, 0.25);
const orbit = new OrbitControls(camera, canvas);
orbit.enableDamping = true; orbit.enabled = false; orbit.enablePan = false;
orbit.minDistance = 0.12; orbit.maxDistance = 2; orbit.maxPolarAngle = Math.PI * 0.48;
let chase = true;
function resize() { renderer.setSize(innerWidth, innerHeight, false); camera.aspect = innerWidth / innerHeight; camera.updateProjectionMatrix(); }
addEventListener("resize", resize); resize();

const MAT: Record<string, THREE.Material> = {
  ground: new THREE.MeshStandardMaterial({ color: 0x3a4048, roughness: 0.95 }),
  obs: new THREE.MeshStandardMaterial({ color: 0x8a7350, roughness: 0.85 }),
  table: new THREE.MeshStandardMaterial({ color: 0x5a6f8a, roughness: 0.8 }),
};
let terrainObjs: THREE.Object3D[] = [];
const hooks = {
  box(c: THREE.Vector3, h: THREE.Vector3, q: THREE.Quaternion, kind: string) {
    const m = new THREE.Mesh(new THREE.BoxGeometry(h.x * 2, h.y * 2, h.z * 2), MAT[kind]); m.position.copy(c); m.quaternion.copy(q);
    m.receiveShadow = m.castShadow = true; scene.add(m); terrainObjs.push(m);
    if (kind === "ground") { const g = new THREE.GridHelper(6, 120, 0x556070, 0x2c333d); g.position.set(1.5, 0.0005, -1); scene.add(g); terrainObjs.push(g); }
    return m;
  },
  label(t: string, x: number, y: number, z: number) {
    const c = document.createElement("canvas"); c.width = 512; c.height = 96;
    const g = c.getContext("2d")!; g.fillStyle = "#fff"; g.font = "bold 56px system-ui"; g.textAlign = "center"; g.fillText(t, 256, 70);
    const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: new THREE.CanvasTexture(c), depthTest: false }));
    s.position.set(x, y + 0.05, z); s.scale.set(0.16, 0.03, 1); scene.add(s); terrainObjs.push(s);
  },
};

// ---------- vat ly ----------
await Sim.init();
let lane = +(QS.get("lane") ?? 0);
let sim: Sim;
function rebuild() {
  for (const o of terrainObjs) o.removeFromParent(); terrainObjs = [];
  const bal = sim ? sim.balance : true;
  sim = new Sim(lane, hooks, "nghi"); sim.balance = bal;
  $("lane").textContent = LANE_NAME[lane]; $("bal").textContent = sim.balance ? "BẬT" : "TẮT"; $("climb").textContent = sim.climb ? "BẬT" : "TẮT";
}
rebuild();

// ---------- mo hinh hien thi: GLB lap rap (tu the dung) gan vao tung than cung ----------
// Moi than cung o tu the 0 co huong don vi, dat tai diem khop. Vi tri cua no o tu the DUNG (trong khung GLB = khung than) = xoay quanh cac khop.
type BodyKey = "body" | `${"coxa" | "thigh" | "shin"}${number}`;
interface VisPart { node: THREE.Object3D; key: BodyKey; M0: THREE.Matrix4 }
const vis: VisPart[] = [];
function keyOf(name: string): BodyKey {
  const m = name.match(/_(\d)$/); const i = m ? +m[1] - 1 : -1;
  if (/^(ga_hong|servo_dui)_\d$/.test(name)) return `coxa${i}`;
  if (/^(dui|servo_goi)_\d$/.test(name)) return `thigh${i}`;
  if (/^(cang_chan|dem_chan)_\d$/.test(name)) return `shin${i}`;
  return "body";                                     // than, vom, mat, servo_xoay, mach, pin...
}
const D2R = Math.PI / 180;
function rotAbout(p: THREE.Vector3, axis: THREE.Vector3, deg: number) {
  return new THREE.Matrix4().makeTranslation(p.x, p.y, p.z).multiply(new THREE.Matrix4().makeRotationAxis(axis, deg * D2R)).multiply(new THREE.Matrix4().makeTranslation(-p.x, -p.y, -p.z));
}
/** tu the cua than cung (khung than) khi chan o goc (yaw, a, b) */
function restOf(key: BodyKey): THREE.Matrix4 {
  if (key === "body") return new THREE.Matrix4();
  const i = +key.slice(-1), kind = key.slice(0, -1), phi = G.PHI[i] * D2R, c = Math.cos(phi), s = Math.sin(phi);
  const L = (x: number, z: number) => F(x * c, x * s, z);
  const up = new THREE.Vector3(0, 1, 0), yA = F(-s, c, 0).normalize();
  const pc = L(G.RC, G.ZB), pf = L(G.XF, G.ZF), pk = L(G.XF + G.L1, G.ZF);
  let M = rotAbout(L(G.RC, 0), up, DUNG.yaw), P = pc;
  if (kind !== "coxa") { M = M.multiply(rotAbout(pf, yA, DUNG.a)); P = pf; }
  if (kind === "shin") { M = M.multiply(rotAbout(pk, yA, DUNG.b)); P = pk; }
  return M.multiply(new THREE.Matrix4().makeTranslation(P.x, P.y, P.z));
}
async function loadModel() {
  $("loading").style.display = ""; $("loading").textContent = "Đang nạp mô hình robot…";
  const res = await fetch(`/api/model?path=${encodeURIComponent(MODEL)}`);
  if (!res.ok) throw new Error(`Không nạp được ${MODEL}`);
  const root = (await new GLTFLoader().parseAsync(await res.arrayBuffer(), "")).scene;
  root.updateMatrixWorld(true);
  const S = new THREE.Matrix4().makeScale(0.001, 0.001, 0.001);   // GLB: mm, Y len
  for (const n of [...root.children]) {
    const key = keyOf(n.name);
    const M0 = restOf(key).invert().multiply(S.clone().multiply(n.matrixWorld));
    n.removeFromParent(); n.matrixAutoUpdate = false;
    n.traverse((o) => { if ((o as THREE.Mesh).isMesh) { o.castShadow = true; o.receiveShadow = true; } });
    scene.add(n); vis.push({ node: n, key, M0 });
  }
  $("loading").style.display = "none";
}
const _q = new THREE.Quaternion(), _v = new THREE.Vector3(), ONE = new THREE.Vector3(1, 1, 1);
function bodyMat(b: RAPIER.RigidBody) { const t = b.translation(), r = b.rotation(); return new THREE.Matrix4().compose(_v.set(t.x, t.y, t.z), _q.set(r.x, r.y, r.z, r.w), ONE); }
function bodyOf(key: BodyKey) {
  if (key === "body") return sim.body;
  const i = +key.slice(-1), leg = sim.legs[i];
  return key.startsWith("coxa") ? leg.coxa : key.startsWith("thigh") ? leg.thigh : leg.shin;
}
function syncVis() { for (const p of vis) p.node.matrix.copy(bodyMat(bodyOf(p.key))).multiply(p.M0); }

// ---------- dieu khien ----------
const keys = new Set<string>();
addEventListener("keydown", (e) => {
  const k = e.key.toLowerCase(); keys.add(k);
  if (k === " ") { sim.mode = sim.mode === "dung" ? "nghi" : "dung"; e.preventDefault(); }
  if (k === "b") { sim.balance = !sim.balance; $("bal").textContent = sim.balance ? "BẬT" : "TẮT"; }
  if (k === "r") rebuild();
  if (k === "c") toggleCam();
  if (/^[1-5]$/.test(k)) { lane = +k - 1; rebuild(); }
  if (k === "v") { sim.climb = !sim.climb; $("climb").textContent = sim.climb ? "BẬT" : "TẮT"; }
});
addEventListener("keyup", (e) => keys.delete(e.key.toLowerCase()));
addEventListener("blur", () => keys.clear());
document.querySelectorAll<HTMLButtonElement>("#touch button").forEach((b) => {
  const k = b.dataset.k!;
  b.addEventListener("pointerdown", () => keys.add(k)); b.addEventListener("pointerup", () => keys.delete(k)); b.addEventListener("pointerleave", () => keys.delete(k));
});
document.querySelectorAll<HTMLButtonElement>("[data-lane]").forEach((b) => b.addEventListener("click", () => { lane = +b.dataset.lane!; rebuild(); b.blur(); }));
$("reset").addEventListener("click", () => rebuild());
$("cam").addEventListener("click", () => toggleCam());
$("dung").addEventListener("click", (e) => { sim.mode = sim.mode === "dung" ? "nghi" : "dung"; (e.target as HTMLElement).blur(); });
$("cb").addEventListener("click", (e) => { sim.balance = !sim.balance; $("bal").textContent = sim.balance ? "BẬT" : "TẮT"; (e.target as HTMLElement).blur(); });
$("cl").addEventListener("click", (e) => { sim.climb = !sim.climb; $("climb").textContent = sim.climb ? "BẬT" : "TẮT"; (e.target as HTMLElement).blur(); });
// thanh chinh che do leo: doi truc tiep OPT, co hieu luc ngay (chuyen muot qua bo loc cb/hf)
// mau da thu trong test: cau thang = gam cao, nhac cao; doc = gam thuong (chan con du tru bu nghieng), buoc ngan
const PRESET = { thang: { ca: -15, cl: 10, cS: 30, cT: 0.6, auto: false }, doc: { ca: -30, cl: 0, cS: 30, cT: 0.55, auto: false } };
const SHOW: Record<string, (v: number) => string> = {
  ca: (v) => `+${(fk(DUNG).z - fk({ yaw: 0, a: v, b: OPT.ck }).z).toFixed(0)} mm so với đi thường`, cl: (v) => `+${v} mm`, cS: (v) => `${v} mm`, cT: (v) => `${v.toFixed(2)} s`,
};
function leoUI() {
  for (const k of ["ca", "cl", "cS", "cT"] as const) { ($("r-" + k) as HTMLInputElement).value = String(OPT[k]); $("v-" + k).textContent = SHOW[k](OPT[k]); }
  ($("r-auto") as HTMLInputElement).checked = OPT.auto;
}
for (const k of ["ca", "cl", "cS", "cT"] as const) $("r-" + k).addEventListener("input", (e) => { OPT[k] = +(e.target as HTMLInputElement).value; leoUI(); });
$("r-auto").addEventListener("change", (e) => { OPT.auto = (e.target as HTMLInputElement).checked; (e.target as HTMLElement).blur(); });
for (const k of ["thang", "doc"] as const) $("p-" + k).addEventListener("click", (e) => { Object.assign(OPT, PRESET[k]); leoUI(); (e.target as HTMLElement).blur(); });
leoUI();
function toggleCam() { chase = !chase; orbit.enabled = !chase; if (!chase) orbit.target.copy(sim.state().pos); }

// ---------- vong lap ----------
try { await loadModel(); } catch (err) { $("loading").textContent = String(err); }
let acc = 0, last = performance.now();
const camOff = new THREE.Vector3(-0.35, 0.22, 0.22);
function frame(now: number) {
  const dt = Math.min(0.05, (now - last) / 1000); last = now; acc += dt;
  const slow = keys.has("shift") ? 0.4 : 1;
  sim.cmd.vx = ((keys.has("w") || keys.has("arrowup") ? 1 : 0) - (keys.has("s") || keys.has("arrowdown") ? 1 : 0)) * slow;
  sim.cmd.vy = ((keys.has("a") || keys.has("arrowleft") ? 1 : 0) - (keys.has("d") || keys.has("arrowright") ? 1 : 0)) * slow;   // di ngang
  sim.cmd.w = ((keys.has("q") ? 1 : 0) - (keys.has("e") ? 1 : 0)) * slow;                                                         // quay
  const h = sim.world.timestep;
  while (acc >= h) { sim.control(h); sim.step(); acc -= h; }
  syncVis();
  const s = sim.state();
  if (chase) { camera.position.lerp(s.pos.clone().add(camOff), 0.08); camera.lookAt(s.pos); } else orbit.update();
  sun.position.copy(s.pos).add(new THREE.Vector3(0.6, 1.2, 0.4)); sun.target.position.copy(s.pos);
  $("mode").textContent = sim.h > 0.99 ? "Đứng" : sim.h < 0.01 ? "Nghỉ" : sim.mode === "dung" ? "Đang đứng dậy" : "Đang hạ xuống";
  $("spd").textContent = `${(s.speed * 100).toFixed(1)} cm/s`;
  $("pitch").textContent = `${s.pitch.toFixed(1)}°`; $("roll").textContent = `${s.roll.toFixed(1)}°`;
  $("h").textContent = `${(s.pos.y * 1000).toFixed(0)} mm`;
  $("load").textContent = `${(s.load * 100).toFixed(0)}%`; ($("bload") as HTMLElement).style.width = `${Math.min(100, s.load * 100)}%`;
  ($("bload") as HTMLElement).style.background = s.load > 0.95 ? "#ff5a4f" : s.load > 0.7 ? "#ffb347" : "#4da3ff";
  $("warn").style.display = s.upY < 0.6 ? "" : "none";
  renderer.render(scene, camera);
  requestAnimationFrame(frame);
}
requestAnimationFrame(frame);
