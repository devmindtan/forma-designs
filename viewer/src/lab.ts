// Phong lab mo phong lai thu xe tang trinh sat: giao dien + hien thi (three.js). Vat ly o labsim.ts.
import * as THREE from "three";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";
import { GLTFLoader } from "three/addons/loaders/GLTFLoader.js";
import { RoomEnvironment } from "three/addons/environments/RoomEnvironment.js";
import { ConvexGeometry } from "three/addons/geometries/ConvexGeometry.js";
import type RAPIER from "@dimforge/rapier3d-compat";
import { Sim, type Opt } from "./labsim";

const QS = new URLSearchParams(location.search);
const SCENE_PATH = QS.get("path") ?? "products/xe-tang-trinh-sat/work/xe.forma";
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
orbit.enableDamping = true; orbit.enabled = false;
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
  hull(pts: THREE.Vector3[], kind: string) { addMesh(new THREE.Mesh(new ConvexGeometry(pts), MAT[kind])); },
  label(t: string, x: number, y: number, z: number) {
    const c = document.createElement("canvas"); c.width = 512; c.height = 96;
    const g = c.getContext("2d")!; g.fillStyle = "#fff"; g.font = "bold 56px system-ui"; g.textAlign = "center"; g.fillText(t, 256, 70);
    const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: new THREE.CanvasTexture(c), depthTest: false }));
    s.position.set(x, y + 0.05, z); s.scale.set(0.2, 0.0375, 1); scene.add(s);
  },
};

// ---------- vat ly ----------
await Sim.init();
const opt: Opt = { driver: QS.get("driver") ?? "tb85", susp: QS.get("susp") ?? "on", pin: QS.get("pin") ?? "top", lane: +(QS.get("lane") ?? 0) };
for (const id of ["driver", "susp", "pin"] as const) $<HTMLSelectElement>(id).value = opt[id];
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
  const res = await fetch(`/api/model?path=${encodeURIComponent(SCENE_PATH)}`);
  if (!res.ok) throw new Error(`Không nạp được ${SCENE_PATH}`);
  const root = (await new GLTFLoader().parseAsync(await res.arrayBuffer(), "")).scene;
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
}
const _q = new THREE.Quaternion(), _v = new THREE.Vector3(), ONE = new THREE.Vector3(1, 1, 1);
function bodyMat(b: RAPIER.RigidBody) { const t = b.translation(), r = b.rotation(); return new THREE.Matrix4().compose(_v.set(t.x, t.y, t.z), _q.set(r.x, r.y, r.z, r.w), ONE); }
function syncVis() {
  const v = sim.veh; if (!v) return;
  const cache = new Map<string, THREE.Matrix4>();
  for (const p of vis) {
    let T = cache.get(p.body);
    if (!T) { T = bodyMat(p.body === "chassis" ? v.chassis : v.bodies.get(p.body)!).multiply(v.rest.get(p.body)!.clone().invert()); cache.set(p.body, T); }
    p.node.matrix.copy(T).multiply(p.M0);
  }
}

// ---------- dieu khien ----------
const keys = new Set<string>(QS.get("auto") ? [QS.get("auto")!] : []);
addEventListener("keydown", (e) => {
  const k = e.key.toLowerCase(); keys.add(k);
  if (k === "r") rebuild();
  if (k === "c") toggleCam();
  if (/^[1-8]$/.test(k)) { opt.lane = +k - 1; rebuild(); }
});
addEventListener("keyup", (e) => keys.delete(e.key.toLowerCase()));
addEventListener("blur", () => keys.clear());
document.querySelectorAll<HTMLButtonElement>("#touch button").forEach((b) => {
  const k = ({ f: "w", b: "s", l: "a", r: "d" } as Record<string, string>)[b.dataset.k!];
  b.addEventListener("pointerdown", () => keys.add(k)); b.addEventListener("pointerup", () => keys.delete(k)); b.addEventListener("pointerleave", () => keys.delete(k));
});
document.querySelectorAll<HTMLButtonElement>("[data-lane]").forEach((b) => b.addEventListener("click", () => { opt.lane = +b.dataset.lane!; rebuild(); b.blur(); }));
$("reset").addEventListener("click", () => rebuild());
$("cam").addEventListener("click", () => toggleCam());
for (const id of ["driver", "susp", "pin"] as const) $<HTMLSelectElement>(id).addEventListener("change", (e) => { opt[id] = (e.target as HTMLSelectElement).value; rebuild(); (e.target as HTMLElement).blur(); });
$<HTMLInputElement>("mu").addEventListener("input", (e) => { const mu = +(e.target as HTMLInputElement).value; $("muv").textContent = mu.toFixed(2); sim.setMu(mu); });
function toggleCam() { chase = !chase; orbit.enabled = !chase; if (!chase) orbit.target.copy(sim.state().pos); }
function input() {
  const fwd = (keys.has("w") || keys.has("arrowup") ? 1 : 0) - (keys.has("s") || keys.has("arrowdown") ? 1 : 0);
  const turn = (keys.has("d") || keys.has("arrowright") ? 1 : 0) - (keys.has("a") || keys.has("arrowleft") ? 1 : 0);
  const slow = keys.has("shift") ? 0.4 : 1, cl = (x: number) => Math.max(-1, Math.min(1, x));
  return [cl(fwd + turn) * slow, cl(fwd - turn) * slow];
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
  syncVis();
  const s = sim.state(), t = s.pos;
  sun.position.set(t.x + 1.5, t.y + 3, t.z + 1); sun.target.position.copy(t);
  if (chase) {
    const yaw = s.fwd.clone(); yaw.y = 0; yaw.normalize();
    camTgt.copy(t).add(new THREE.Vector3(0, 0.04, 0)).addScaledVector(yaw, 0.06);
    camPos.copy(t).addScaledVector(yaw, -0.36).add(new THREE.Vector3(0, 0.18, 0)).addScaledVector(new THREE.Vector3(-yaw.z, 0, yaw.x), 0.14);
    if (snapCam) { camera.position.copy(camPos); snapCam = false; } else camera.position.lerp(camPos, 0.1);
    camera.lookAt(camTgt);
  } else orbit.update();
  hud();
  renderer.render(scene, camera);
});
