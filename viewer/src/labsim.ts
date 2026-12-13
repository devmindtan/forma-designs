// Phan VAT LY cua phong lab (khong phu thuoc DOM — chay duoc ca trong Node de kiem thu: npx tsx viewer/test/lab_test.ts).
// Toa do: met, truc three (Y len). Forma (mm, Z len): F(x, y, z) -> (x, z, -y) / 1000.
// Xich mo phong bang cac banh tiep dat co motor (sao, 3 banh ti tren tay don lo xo, banh dan) — khong mo phong tung mat xich.
import * as THREE from "three";
import RAPIER from "@dimforge/rapier3d-compat";

export const MM = 0.001;
export const F = (x: number, y: number, z: number) => new THREE.Vector3(x * MM, z * MM, -y * MM);

// ---------- thong so xe (theo src/banh_xich.forma, nhap v1.3) ----------
export const GROUND_Z = -2;                 // mat dat duoi banh ti (tam chot 12.5 + gai/day xich 7)
const TRACK_Y_V13 = 51, TRACK_Y_V12 = 47, TRACK_HALF = 10;   // v1.3 doi xich ra ngoai 4 mm/ben        // tam be rong xich (y), nua be rong
const SAO = { x: 0, z: 31, r: 23.2, m: 0.017 };
const DAN = { x: 128.57, z: 35, r: 23.2, m: 0.012 };
const TI = [39, 68.5, 98].map((x, i) => ({ x, z: 17.5, r: 19.5, m: 0.007, P: { x: x - 11.5, z: 24 }, up: i < 2 ? 18 : 12 }));
// con lan phu theo duong bao xich: giua cac banh ti, doan xien truoc (banh ti 3 -> banh dan), doan xien sau (sao -> banh ti 1)
const LIFT = 4.5;
function tangentRollers(a: { x: number; z: number; r: number }, b: { x: number; z: number; r: number }, n: number, rr: number): [number, number, number][] {
  // tiep tuyen duoi chung cua 2 duong tron (a -> b), dat n con lan ban kinh rr ben trong, cao LIFT
  const dx = b.x - a.x, dz = b.z - a.z, L = Math.hypot(dx, dz), ux = dx / L, uz = dz / L;
  const k = (a.r - b.r) / L, px = uz, pz = -ux;              // phap tuyen huong xuong
  const nx = k * ux + Math.sqrt(1 - k * k) * px, nz = k * uz + Math.sqrt(1 - k * k) * pz;
  const p0 = { x: a.x + a.r * nx, z: a.z + a.r * nz }, p1 = { x: b.x + b.r * nx, z: b.z + b.r * nz };
  const out: [number, number, number][] = [];
  for (let i = 1; i <= n; i++) { const t = i / (n + 1); out.push([p0.x + (p1.x - p0.x) * t - nx * (rr + LIFT), p0.z + (p1.z - p0.z) * t - nz * (rr + LIFT), rr]); }
  return out;
}
const LUG_H = 2.5, LUG_W = 2.4, PITCH_XICH = 10.04;   // vau mat_xich (banh_xich.forma)
const DROOP = 6;
const ROLLERS: [number, number, number][] = [
  ...tangentRollers(TI[0], TI[1], 1, 8), ...tangentRollers(TI[1], TI[2], 1, 8),
  ...tangentRollers(TI[2], DAN, 2, 7), ...tangentRollers(SAO, TI[0], 1, 7),
];                            // do (cham dem chan duoi)
const K_SPRING = 245 * 0.016 * 0.016;       // N.m/rad: lo xo 0.245 N/mm x can 16 mm
const PRELOAD = 1.0 * 0.016;                // N.m (nen san 4 mm ~ 1 N)
const R_SAO_PITCH = 0.01618;
// On dinh so: bo giai khong chiu ti le khoi luong qua lon (tay don 3 g / than 400 g) -> tang khoi luong banh/tay don, tru bot o than.
const WHEEL_M = 0.02, ARM_M = 0.01;
const W0_6V = 20.9, T_STALL_6V = 0.08;      // motor TT 1:48 @6 V: ~200 v/ph khong tai, ~0.8 kg.cm ket
// Mach cau: sut ap = vd0 + rd*I. L298N (BJT Darlington): ~1.4 V khi dong nho (do khong tai thay >6 V voi pin 2S day),
// tang len ~2.5 V khi gan ket. TB6612 (MOSFET): ~0.5 ohm tong, gan nhu khong sut khi khong tai.
// Motor TT: R ~ 4 ohm (ket ~1.5 A @6 V).
const R_MOTOR = 4;
export const DRIVER: Record<string, { vd0: number; rd: number; duty: number }> = {
  l298: { vd0: 1.4, rd: 0.8, duty: 1 }, tb85: { vd0: 0, rd: 0.5, duty: 0.85 }, tb100: { vd0: 0, rd: 0.5, duty: 1 },
};
/** dien ap motor: khong tai (V0, ~ toc do toi da) va luc mo-men ket tuong duong (Vst = V0 * Rm/(Rm+rd)) */
export function motorVolt(driver: string, vbat: number) {
  const d = DRIVER[driver], v = d.duty * vbat - d.vd0;
  return { v0: v, vst: (v * R_MOTOR) / (R_MOTOR + d.rd) };
}

export interface Opt { duoi?: string; vbat?: number; driver: string; susp: string; pin: string; lane: number }
interface Box { m: number; c: [number, number, number]; s: [number, number, number]; collide?: boolean }
function chassisBoxes(pin: string, driver: string): Box[] {
  const b: Box[] = [
    { m: 0.095, c: [60.5, 0, 30.75], s: [155, 60.2, 32.5] },                  // than (va cham: bao loi bien dang that, xem HULL)
    { m: 0.030, c: [48, 0, 50.1], s: [124, 60.2, 6.2], collide: true },       // nap
    { m: 0.030, c: [45.75, 0, 64.7], s: [128.5, 47, 23], collide: true },     // thap
    { m: 0.012, c: [92.6, 0, 86.7], s: [34.8, 47, 21], collide: true },       // dau cam
    { m: 0.030, c: [23.2, 15.4, 31], s: [70, 19, 22.5] }, { m: 0.030, c: [23.2, -15.4, 31], s: [70, 19, 22.5] }, // motor
    { m: 0.012, c: [100, 0, 73], s: [5, 27, 40] },                             // ESP32-CAM
    // xich (~56 g) + banh that (~60 g) da nam trong khoi luong banh/tay don gia lap (WHEEL_M, ARM_M)
  ];
  b.push(pin === "top" ? { m: 0.096, c: [36.5, 0, 63.2], s: [77, 41, 20] } : { m: 0.096, c: [70, 0, 30], s: [77, 41, 20] });
  b.push(driver === "l298" ? { m: 0.028, c: [83.5, 0, 35], s: [43, 43, 26] } : { m: 0.004, c: [83.5, 0, 25], s: [20, 20, 3] });
  return b;
}

// bien dang than that (x, z) tu khung trong banh_xich.forma: mui vat, duoi vat
const HULL: [number, number][] = [[-17, 18.5], [-13, 14.5], [110, 14.5], [138, 30], [138, 38], [110, 47], [-17, 47]];
export const LANE_Z = [0, -0.7, -1.4, -2.1, -2.9, -3.6, -4.3, -5.0, 0.8];
export const LANE_NAME = ["Bãi phẳng", "Dốc 15° / 25° / 35°", "Bậc 10 / 20 / 30 mm", "Bãi đá 8–24 mm", "Dốc ngang 15°", "Dốc ngang 20°", "Dốc ngang 25°", "Dốc ngang 30°", "Dốc gắt 40° (thử lật ngửa)"];
export const SIDE_DEG: Record<number, number> = { 4: 15, 5: 20, 6: 25, 7: 30 };
const SIDE_W = 0.3;

export interface Hooks {
  box?(c: THREE.Vector3, h: THREE.Vector3, q: THREE.Quaternion, kind: string): void;
  hull?(pts: THREE.Vector3[], kind: string): THREE.Object3D | void;
  label?(t: string, x: number, y: number, z: number): void;
}
export interface Drive { j: RAPIER.RevoluteImpulseJoint; r: number; side: number; f: number }
export interface Veh { armJ: RAPIER.RevoluteImpulseJoint[]; chassis: RAPIER.RigidBody; bodies: Map<string, RAPIER.RigidBody>; drive: Drive[]; mass: number; com: THREE.Vector3; rest: Map<string, THREE.Matrix4>; tipSide: number; cgH: number }

const G_TERRAIN = (0x0004 << 16) | 0xffff, G_CHASSIS = (0x0001 << 16) | 0x0004, G_WHEEL = (0x0002 << 16) | 0x0004;
const qCyl = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(1, 0, 0), Math.PI / 2); // truc Y -> truc Z
const poseMat = (t: THREE.Vector3, q = new THREE.Quaternion()) => new THREE.Matrix4().compose(t, q, new THREE.Vector3(1, 1, 1));

export class Sim {
  world: RAPIER.World;
  mu = 0.8;
  terrain: RAPIER.Collider[] = [];
  rocks: { b: RAPIER.RigidBody; p: THREE.Vector3; q: THREE.Quaternion; obj?: THREE.Object3D }[] = [];
  veh: Veh | null = null;
  opt: Opt;
  thrL = 0; thrR = 0;
  constructor(opt: Opt, hooks: Hooks = {}) {
    this.opt = opt;
    this.world = new RAPIER.World({ x: 0, y: -9.81, z: 0 });
    this.world.timestep = 1 / 240;
    this.world.integrationParameters.numSolverIterations = 12;
    this.world.lengthUnit = 0.02;   // vat nho co mm: thu hep sai so tiep xuc
    this.world.integrationParameters.contact_natural_frequency = 30; this.world.integrationParameters.numInternalPgsIterations = 1;
    this.buildTerrain(hooks);
    this.buildVehicle();
  }
  static async init() { await RAPIER.init(); }

  private fixed() { return this.world.createRigidBody(RAPIER.RigidBodyDesc.fixed()); }
  private addBox(c: THREE.Vector3, h: THREE.Vector3, q: THREE.Quaternion, kind: string, hk: Hooks) {
    this.terrain.push(this.world.createCollider(RAPIER.ColliderDesc.cuboid(h.x, h.y, h.z).setTranslation(c.x, c.y, c.z).setRotation(q)
      .setFriction(this.mu).setCollisionGroups(G_TERRAIN), this.fixed()));
    hk.box?.(c, h, q, kind);
  }
  private addHull(pts: THREE.Vector3[], kind: string, hk: Hooks) {
    const arr = new Float32Array(pts.flatMap((p) => [p.x, p.y, p.z]));
    this.terrain.push(this.world.createCollider(RAPIER.ColliderDesc.convexHull(arr)!.setFriction(this.mu).setCollisionGroups(G_TERRAIN), this.fixed()));
    hk.hull?.(pts, kind);
  }
  private buildTerrain(hk: Hooks) {
    const V = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z), Q = new THREE.Quaternion();
    this.addBox(V(2, -0.05, -2.0), V(6, 0.05, 3.6), Q, "ground", hk);
    LANE_Z.forEach((z, i) => hk.label?.(LANE_NAME[i], -0.3, 0, z + 0.2));
    // 1: doc len/xuong 15, 25, 35 do, cao 50 mm
    let x = 0.45;
    for (const d of [15, 25, 35]) {
      const h = 0.05, L = 0.25, w = 0.25, z = LANE_Z[1], run = h / Math.tan((d * Math.PI) / 180);
      const xs = [x, x + run, x + run + L, x + 2 * run + L];
      this.addHull([V(xs[0], 0, z - w), V(xs[0], 0, z + w), V(xs[1], h, z - w), V(xs[1], h, z + w), V(xs[2], h, z - w), V(xs[2], h, z + w), V(xs[3], 0, z - w), V(xs[3], 0, z + w)], "obs", hk);
      hk.label?.(`${d}°`, xs[1], h, z + w);
      x = xs[3] + 0.35;
    }
    // 2: bac 10, 20, 30 mm
    [10, 20, 30].forEach((h, i) => { const cx = 0.6 + i * 0.7; this.addBox(V(cx, (h * MM) / 2, LANE_Z[2]), V(0.2, (h * MM) / 2, 0.25), Q, "obs", hk); hk.label?.(`${h} mm`, cx - 0.2, h * MM, LANE_Z[2] + 0.25); });
    // 3: bai da roi (soi 8..24 mm, khoi luong rieng 2.6 g/cm3): xich co the day, lan, de len nhu da that
    let seed = 7; const rnd = () => ((seed = (seed * 16807) % 2147483647) / 2147483647);
    for (let i = 0; i < 140; i++) {
      const d = 0.008 + rnd() * 0.016, ax = [1, 0.6 + rnd() * 0.4, 0.5 + rnd() * 0.4];
      const pts: THREE.Vector3[] = [];
      for (let k = 0; k < 14; k++) { const v = new THREE.Vector3(rnd() - 0.5, rnd() - 0.5, rnd() - 0.5).normalize(); pts.push(V(v.x * ax[0] * d / 2, v.y * ax[2] * d / 2, v.z * ax[1] * d / 2)); }
      const p = V(0.45 + rnd() * 1.8, ax[2] * d / 2 + 0.001, LANE_Z[3] - 0.22 + rnd() * 0.44);
      const q = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), rnd() * 6.28);
      const b = this.world.createRigidBody(RAPIER.RigidBodyDesc.dynamic().setTranslation(p.x, p.y, p.z).setRotation(q).setAngularDamping(0.5).setLinearDamping(0.2));
      const c = this.world.createCollider(RAPIER.ColliderDesc.convexHull(new Float32Array(pts.flatMap((v) => v.toArray())))!.setDensity(2600).setFriction(this.mu).setCollisionGroups(G_TERRAIN), b);
      this.terrain.push(c);
      const obj = hk.hull?.(pts, "rock") ?? undefined;
      this.rocks.push({ b, p, q, obj });
    }
    // 8: doc gat 40 do cao 150 mm (thu lat ngua / duoi chong lat)
    {
      const d = 40, h = 0.15, z = LANE_Z[8], w = 0.25, x0 = 0.45, run = h / Math.tan((d * Math.PI) / 180);
      this.addHull([V(x0, 0, z - w), V(x0, 0, z + w), V(x0 + run, h, z - w), V(x0 + run, h, z + w), V(x0 + run + 0.4, h, z - w), V(x0 + run + 0.4, h, z + w), V(x0 + run + 0.4, 0, z - w), V(x0 + run + 0.4, 0, z + w)], "obs", hk);
      hk.label?.("40°", x0 + run, h, z + w);
    }
    // 4..7: doc ngang — xe dat san tren mat nghieng, chay doc x (thu lat ngang)
    for (const [lane, deg] of Object.entries(SIDE_DEG)) {
      const z = LANE_Z[+lane], h = 2 * SIDE_W * Math.tan((deg * Math.PI) / 180), x0 = -0.4, x1 = 1.8;
      this.addHull([V(x0, 0, z + SIDE_W), V(x1, 0, z + SIDE_W), V(x0, h, z - SIDE_W), V(x1, h, z - SIDE_W), V(x0, 0, z - SIDE_W), V(x1, 0, z - SIDE_W)], "obs", hk);
    }
  }

  setMu(mu: number) {
    this.mu = mu;
    for (const c of this.terrain) c.setFriction(mu);
    if (this.veh) for (const b of this.veh.bodies.values()) for (let i = 0; i < b.numColliders(); i++) b.collider(i).setFriction(mu);
  }

  resetRocks() {
    for (const r of this.rocks) { r.b.setTranslation(r.p, true); r.b.setRotation(r.q, true); r.b.setLinvel({ x: 0, y: 0, z: 0 }, true); r.b.setAngvel({ x: 0, y: 0, z: 0 }, true); }
  }
  syncRocks() {
    for (const r of this.rocks) if (r.obj) { const t = r.b.translation(), q = r.b.rotation(); r.obj.position.set(t.x, t.y, t.z); r.obj.quaternion.set(q.x, q.y, q.z, q.w); }
  }
  buildVehicle(spawnX = 0) {
    const TRACK_Y = this.opt.susp === "on" ? TRACK_Y_V13 : TRACK_Y_V12;
    this.resetRocks();
    const W = this.world, o = this.opt;
    if (this.veh) for (const b of [this.veh.chassis, ...this.veh.bodies.values()]) W.removeRigidBody(b);
    this.thrL = this.thrR = 0;
    const deg = SIDE_DEG[o.lane] ?? 0, th = (deg * Math.PI) / 180;
    const qS = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(1, 0, 0), th);
    const spawnPos = new THREE.Vector3(spawnX, SIDE_W * Math.tan(th) + (-GROUND_Z * MM + 0.004) / Math.cos(th), LANE_Z[o.lane]);
    const S = poseMat(spawnPos, qS);
    const at = (p: THREE.Vector3) => p.clone().applyMatrix4(S);
    const rot = { x: qS.x, y: qS.y, z: qS.z, w: qS.w };
    const boxes = chassisBoxes(o.pin, o.driver);
    let M = 0; const com = new THREE.Vector3();
    for (const b of boxes) { M += b.m; com.addScaledVector(F(...b.c), b.m); }
    com.divideScalar(M);
    const I = new THREE.Vector3();
    for (const b of boxes) {
      const sx = b.s[0] * MM, sy = b.s[2] * MM, sz = b.s[1] * MM, d = F(...b.c).sub(com);
      I.x += (b.m * (sy ** 2 + sz ** 2)) / 12 + b.m * (d.y ** 2 + d.z ** 2);
      I.y += (b.m * (sx ** 2 + sz ** 2)) / 12 + b.m * (d.x ** 2 + d.z ** 2);
      I.z += (b.m * (sx ** 2 + sy ** 2)) / 12 + b.m * (d.x ** 2 + d.y ** 2);
    }
    const chassis = W.createRigidBody(RAPIER.RigidBodyDesc.dynamic().setTranslation(spawnPos.x, spawnPos.y, spawnPos.z).setRotation(rot)
      .setAdditionalMassProperties(M, com, I, { x: 0, y: 0, z: 0, w: 1 }).setCanSleep(false));
    {
      const pts = new Float32Array(HULL.flatMap(([x, z]) => [...F(x, 30.1, z).toArray(), ...F(x, -30.1, z).toArray()]));
      W.createCollider(RAPIER.ColliderDesc.convexHull(pts)!.setDensity(0).setFriction(0.5).setCollisionGroups(G_CHASSIS), chassis);
    }
    // duoi chong lat (v1.3, xe-tang-trinh-sat/chong-lat): con lan O12 dai 47.2 tam (x -45, z 40.8) + 2 tay nghieng
    if (o.susp === "on" && (o.duoi ?? "on") === "on") {
      const cr = F(-45, 0, 40.8);
      W.createCollider(RAPIER.ColliderDesc.cylinder(0.0236, 0.006).setRotation(qCyl).setTranslation(cr.x, cr.y, cr.z)
        .setDensity(0).setFriction(0.3).setCollisionGroups(G_CHASSIS), chassis);
      for (const y of [27.6, -27.6]) {
        const pts = [[-18.43, 58.64], [-46.43, 43.44], [-43.57, 38.16], [-15.57, 53.2]].flatMap(([x, z]) => [...F(x, y + 3.6, z).toArray(), ...F(x, y - 3.6, z).toArray()]);
        W.createCollider(RAPIER.ColliderDesc.convexHull(new Float32Array(pts))!.setDensity(0).setFriction(0.3).setCollisionGroups(G_CHASSIS), chassis);
      }
    }
    for (const b of boxes.filter((b) => b.collide)) {
      const c = F(...b.c);
      W.createCollider(RAPIER.ColliderDesc.cuboid((b.s[0] * MM) / 2, (b.s[2] * MM) / 2, (b.s[1] * MM) / 2).setTranslation(c.x, c.y, c.z)
        .setDensity(0).setFriction(0.5).setCollisionGroups(G_CHASSIS), chassis);
    }
    const bodies = new Map<string, RAPIER.RigidBody>(), rest = new Map<string, THREE.Matrix4>([["chassis", poseMat(new THREE.Vector3())]]);
    const drive: Drive[] = []; const armJ: RAPIER.RevoluteImpulseJoint[] = [];
    const mv = motorVolt(o.driver, o.vbat ?? 7.8), v0 = W0_6V * (mv.v0 / 6) * R_SAO_PITCH, Fst = (T_STALL_6V * (mv.vst / 6)) / R_SAO_PITCH;
    // khoi luong hien thi theo phien ban (than + xich 56 g +):
    //  v1.3: 6 tay don PLA 3 g + 6 truc thep O3x38.9 2.2 g + 6 lo xo 0.5 g + 6 vit M3 1 g
    //  v1.2: 3 thanh thep O3x130 xuyen than 7.2 g
    let mTot = M, mReal = M + 0.056 + (o.susp === "on" ? 6 * (0.003 + 0.0022 + 0.0005 + 0.001) : 3 * 0.0072);
    const wheel = (key: string, pos: THREE.Vector3, r: number, m: number, parent: RAPIER.RigidBody, parentLocal: THREE.Vector3, side: number) => {
      const p = at(pos);
      // quan tinh quay: roto motor TT qua hop so 48:1 (~1e-7 x 48^2 ~ 2e-4 kg.m2 / ben) chia cho cac banh -> on dinh motor
      const b = W.createRigidBody(RAPIER.RigidBodyDesc.dynamic().setTranslation(p.x, p.y, p.z).setRotation(rot).setCanSleep(false)
        .setAdditionalMassProperties(0, { x: 0, y: 0, z: 0 }, { x: 4e-5, y: 4e-5, z: 4e-5 }, { x: 0, y: 0, z: 0, w: 1 }));
      // mat xich = tru tron (de ban xich) + vau (gan 2.4 x 2.5 mm, buoc 10.04 mm) quay theo banh -> vau moc vao mep bac/da
      W.createCollider(RAPIER.ColliderDesc.cylinder(TRACK_HALF * MM, (r - LUG_H) * MM).setRotation(qCyl).setMass(WHEEL_M).setFriction(this.mu).setCollisionGroups(G_WHEEL), b);
      const nLug = Math.max(6, Math.round((2 * Math.PI * r) / PITCH_XICH));
      for (let k = 0; k < nLug; k++) {
        const a = (2 * Math.PI * k) / nLug, rc = (r - LUG_H / 2) * MM;
        W.createCollider(RAPIER.ColliderDesc.cuboid((LUG_W / 2) * MM, (LUG_H / 2 + 0.3) * MM, TRACK_HALF * MM)
          .setTranslation(rc * Math.sin(a), -rc * Math.cos(a), 0).setRotation({ x: 0, y: 0, z: Math.sin(a / 2), w: Math.cos(a / 2) })
          .setDensity(0).setFriction(this.mu).setCollisionGroups(G_WHEEL), b);
      }
      mTot += WHEEL_M; if (!key.startsWith("r")) mReal += m;
      const j = W.createImpulseJoint(RAPIER.JointData.revolute(parentLocal, { x: 0, y: 0, z: 0 }, { x: 0, y: 0, z: 1 }), parent, b, true) as RAPIER.RevoluteImpulseJoint;
      j.configureMotorModel(RAPIER.MotorModel.ForceBased);
      drive.push({ j, r: r * MM, side, f: ((Fst / v0) * (r * MM) ** 2) / 3 });
      bodies.set(key, b); rest.set(key, poseMat(pos));
    };
    for (const side of [1, -1]) {
      // forma: x tien, z len -> y+ la ben TRAI xe (tag "R" chi la ten noi bo, theo ten pw/tw cua mo hinh)
      const y = side * TRACK_Y, tag = side > 0 ? "R" : "L";
      wheel(`s${tag}`, F(SAO.x, y, SAO.z), SAO.r, SAO.m, chassis, F(SAO.x, y, SAO.z), side);
      wheel(`i${tag}`, F(DAN.x, y, DAN.z), DAN.r, DAN.m, chassis, F(DAN.x, y, DAN.z), side);
      // con lan phu (gan cung than, cao hon dat 4.5 mm khi dung yen): thay mat xich nam giua cac banh -> da khong lot khe,
      // doan xich xien truoc/sau van keo xe leo len vat can.
      ROLLERS.forEach(([x, z, r], k) => wheel(`r${tag}${k}`, F(x, y, z), r, 0.004, chassis, F(x, y, z), side));
      TI.forEach((t, i) => {
        const Pp = F(t.P.x, y, t.P.z), Wp = F(t.x, y, t.z), pp = at(Pp);
        const arm = W.createRigidBody(RAPIER.RigidBodyDesc.dynamic().setTranslation(pp.x, pp.y, pp.z).setRotation(rot).setCanSleep(false)
          .setAdditionalMassProperties(ARM_M, { x: 0, y: 0, z: 0 }, { x: 4e-6, y: 4e-6, z: 4e-6 }, { x: 0, y: 0, z: 0, w: 1 }));
        mTot += ARM_M;
        const rad = Math.PI / 180, jd = RAPIER.JointData.revolute(Pp, { x: 0, y: 0, z: 0 }, { x: 0, y: 0, z: 1 });
        const ja = W.createImpulseJoint(jd, chassis, arm, true) as RAPIER.RevoluteImpulseJoint;
        if (o.susp === "on") ja.setLimits(-DROOP * rad, t.up * rad); else ja.setLimits(-0.001, 0.001);   // (jd.limits bi bo qua)
        ja.configureMotorModel(RAPIER.MotorModel.ForceBased);
        if (o.susp === "on") ja.configureMotorPosition(-PRELOAD / K_SPRING, K_SPRING, 0.0006);
        armJ.push(ja);
        bodies.set(`a${tag}${i + 1}`, arm); rest.set(`a${tag}${i + 1}`, poseMat(Pp));
        wheel(`w${tag}${i + 1}`, Wp, t.r, t.m, arm, Wp.clone().sub(Pp), side);
      });
    }
    const cgH = com.y - GROUND_Z * MM;
    this.veh = { chassis, bodies, drive, armJ, mass: mReal, com, rest, cgH, tipSide: (Math.atan((TRACK_Y * MM) / cgH) * 180) / Math.PI };
  }

  // ga trai/phai -1..1 (dich dan theo dt)
  control(tl: number, tr: number, dt: number) {
    if (!this.veh) return;
    const k = Math.min(1, dt * 6);
    this.thrL += (tl - this.thrL) * k; this.thrR += (tr - this.thrR) * k;
    const mv = motorVolt(this.opt.driver, this.opt.vbat ?? 7.8), v0 = W0_6V * (mv.v0 / 6) * R_SAO_PITCH, Fst = (T_STALL_6V * (mv.vst / 6)) / R_SAO_PITCH;
    for (const d of this.veh.drive) d.j.configureMotorVelocity((-(d.side > 0 ? this.thrL : this.thrR) * v0) / d.r, ((Fst / v0) * d.r ** 2) / 3);
  }
  step() { this.world.step(); }

  state() {
    const c = this.veh!.chassis, r = c.rotation(), t = c.translation(), v = c.linvel();
    const q = new THREE.Quaternion(r.x, r.y, r.z, r.w);
    const fwd = new THREE.Vector3(1, 0, 0).applyQuaternion(q), up = new THREE.Vector3(0, 1, 0).applyQuaternion(q), side = new THREE.Vector3(0, 0, 1).applyQuaternion(q);
    const deg = (a: number) => (Math.asin(Math.max(-1, Math.min(1, a))) * 180) / Math.PI;
    return { pos: new THREE.Vector3(t.x, t.y, t.z), q, speed: v.x * fwd.x + v.y * fwd.y + v.z * fwd.z, pitch: deg(fwd.y), roll: deg(side.y), upY: up.y, fwd };
  }
}
