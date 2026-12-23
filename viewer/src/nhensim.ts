// VAT LY phong lab robot nhen (khong phu thuoc DOM — chay trong Node: npx tsx test/nhen_test.ts).
// Toa do: met, truc three (Y len). Forma (mm, Z len): F(x, y, z) -> (x, z, -y) / 1000.
// Hinh hoc lay theo products/robot-nhen/src/gen_nhen.py (bo qua lech truc y giua cac khop -> 4 chan giong nhau, IK theo mat phang chan).
import * as THREE from "three";
import RAPIER from "@dimforge/rapier3d-compat";

export const MM = 0.001;
export const F = (x: number, y: number, z: number) => new THREE.Vector3(x * MM, z * MM, -y * MM);
const D2R = Math.PI / 180;

// ---------- hinh hoc (mm, khung chan: x huong ra ngoai, z len, goc than z = 0 = mat san than) ----------
export const G = {
  RB: 55, RC: 40, ZB: -8.2, XF: 64, ZF: -20.4, L1: 68, SX: 13, SZ: -82, RFOOT: 5,
  PHI: [45, 135, 225, 315],                       // chan 1 truoc-trai, 2 sau-trai, 3 sau-phai, 4 truoc-phai (+x = truoc)
};
const L2 = Math.hypot(G.SX, G.SZ), SIG = Math.atan2(G.SZ, G.SX);
// ---------- servo SG90 (GIA DINH theo datasheet: 1.8 kg.cm @4.8 V, 0.1 s/60 do) ----------
export const SERVO = { TMAX: 0.176, WMAX: (60 * D2R) / 0.1, K: 3.0, D: 0.004 };
// khoi luong (kg, uoc tinh): than + vom + mach + hop pin 2x18650 + 4 servo xoay; ga + servo dui; dui + servo goi; cang chan + dem
export const MASS = { body: 0.3, coxa: 0.028, thigh: 0.024, shin: 0.022 };

export interface Pose { yaw: number; a: number; b: number }        // do: xoay hong, nang dui, goi
export const OPT = { ...DEF0() };   // thong so dang dung (lab chinh truc tiep); mac dinh o DEF0
/** thong so dang di mac dinh. H: gam them (mm, so voi dung -30/30 = 70 mm); R: do mo chan = khoang tam than -> ban chan (mm);
 *  lift: nhac chan (mm); S: buoc toi da (mm); T: chu ky (s) — 0.45 s / 55 mm la nhanh nhat ma van len doc 20° (da do: test/nhen_test.ts) */
export function DEF0() { return { lift: 20, lp: 2, adapt: true, ki: 8, kp: 0.6, tau: 0.03, H: 0, R: 129, S: 55, T: 0.45 }; }
/** gam cao nhat (mm, so voi dung mac dinh) ma khop con trong tam (hong -57..+20, goi -7..+61) o do mo R */
export function hmax(R: number) {
  const z0 = fk(DUNG).z, ok = (H: number) => { const p = ik(R, 0, z0 - H); return p.a >= -57 && p.a <= 20 && p.b >= -7 && p.b <= 61 && Math.abs(fk(p).z - (z0 - H)) < 0.5; };
  let lo = -20, hi = 60; for (let i = 0; i < 20; i++) { const m = (lo + hi) / 2; if (ok(m)) lo = m; else hi = m; } return lo;
}
/** gioi han theo chu ky (do tu quet test/_q.ts): nhac cao / buoc dai trong chu ky ngan -> chan vung qua nhanh, servo bao hoa -> rung, nga.
 *  nhac <= 60*T mm, buoc <= 120*T mm (T = 0.45 s: 27 / 54 mm) */
export const effLift = () => Math.min(OPT.lift, 60 * OPT.T), effS = () => Math.min(OPT.S, 120 * OPT.T);
export const NGHI: Pose = { yaw: 0, a: -11, b: -70 }, DUNG: Pose = { yaw: 0, a: -30, b: 30 };

/** FK: goc (do) -> vi tri ban chan trong khung chan (mm) */
export function fk(p: Pose) {
  const a = p.a * D2R, c = (p.a + p.b) * D2R, y = p.yaw * D2R;
  const r = G.XF - G.RC + G.L1 * Math.cos(-a) + L2 * Math.cos(SIG - c);
  const z = G.ZF + G.L1 * Math.sin(-a) + L2 * Math.sin(SIG - c);
  return { x: G.RC + r * Math.cos(y), y: r * Math.sin(y), z };
}
/** IK: vi tri ban chan (khung chan, mm) -> goc (do); goi luon gap len tren */
export function ik(x: number, y: number, z: number): Pose {
  const yaw = Math.atan2(y, x - G.RC), rho = Math.hypot(x - G.RC, y) - (G.XF - G.RC), dz = z - G.ZF;
  const d2 = rho * rho + dz * dz, ct = Math.max(-1, Math.min(1, (d2 - G.L1 ** 2 - L2 ** 2) / (2 * G.L1 * L2)));
  const th = -Math.acos(ct);
  const p1 = Math.atan2(dz, rho) - Math.atan2(L2 * Math.sin(th), G.L1 + L2 * Math.cos(th));
  const a = -p1, c = SIG - (p1 + th);
  return { yaw: yaw / D2R, a: a / D2R, b: (c - a) / D2R };
}

export const LANE_NAME = ["Sàn phẳng", "Dốc 10° / 20°", "Bàn lắc ±12° (thử cân bằng)", "Bậc 8 / 16 mm", "Cầu thang lên 4 bậc + xuống 4 bậc × 30 mm (gợi ý: gầm 90, mở chân 115, nhấc 30, bước 35, chu kỳ 0.55)"];
const G_ROBOT = (0x0001 << 16) | 0x0002, G_TERRAIN = (0x0002 << 16) | 0x0001;

export interface Hooks { box?(c: THREE.Vector3, h: THREE.Vector3, q: THREE.Quaternion, kind: string): THREE.Object3D | void; label?(t: string, x: number, y: number, z: number): void }
interface Joint { j: RAPIER.RevoluteImpulseJoint; p: RAPIER.RigidBody; c: RAPIER.RigidBody; axis: THREE.Vector3; tq: number }
export interface Leg { coxa: RAPIER.RigidBody; thigh: RAPIER.RigidBody; shin: RAPIER.RigidBody; js: Joint[]; phi: number; up: number; hit: number; foot: RAPIER.Collider; dz: number; touch: boolean; air: number }

export class Sim {
  world: RAPIER.World; body!: RAPIER.RigidBody; legs: Leg[] = []; table?: RAPIER.RigidBody; t = 0;
  // dieu khien
  mode: "nghi" | "dung" = "dung"; h = 0;           // h: 0 = nghi, 1 = dung (chuyen tu tu)
  cmd = { vx: 0, vy: 0, w: 0 }; cf = { vx: 0, vy: 0, w: 0 }; balance = true; phase = 0; stepping = false; tilt = { p: 0, r: 0 }; ip = 0; ir = 0; hd0 = 0; Hf = 0; Rf = 129; fp = 0; fr = 0;
  static async init() { await RAPIER.init(); }
  constructor(public lane = 0, public hooks: Hooks = {}, startMode: "nghi" | "dung" = "nghi") {
    this.world = new RAPIER.World({ x: 0, y: -9.81, z: 0 });
    this.world.timestep = 1 / 480;
    this.world.integrationParameters.numSolverIterations = 16;
    this.terrain();
    this.build(startMode);
  }
  private fixed(kin = false) { return this.world.createRigidBody(kin ? RAPIER.RigidBodyDesc.kinematicPositionBased() : RAPIER.RigidBodyDesc.fixed()); }
  private gbox(cx: number, cy: number, cz: number, hx: number, hy: number, hz: number, rot: THREE.Euler | null, kind: string, body?: RAPIER.RigidBody) {
    const b = body ?? this.fixed(), q = new THREE.Quaternion().setFromEuler(rot ?? new THREE.Euler());
    this.world.createCollider(RAPIER.ColliderDesc.cuboid(hx, hy, hz).setTranslation(cx, cy, cz).setRotation(q).setFriction(1.0).setCollisionGroups(G_TERRAIN), b);
    this.hooks.box?.(new THREE.Vector3(cx, cy, cz), new THREE.Vector3(hx, hy, hz), q, kind);
    return b;
  }
  private terrain() {
    this.gbox(1.5, -0.05, -1, 3, 0.05, 3, null, "ground");
    if (this.lane === 1) {   // doc lien: 10 do -> 20 do -> mat bang -> xuong 10 do (khong con vach dung)
      let x = 0.25, h = 0;
      const ramp = (L: number, deg: number) => {
        const a = deg * D2R, cx = x + (L / 2) * Math.cos(a), cy = h + (L / 2) * Math.sin(a);
        this.gbox(cx + 0.03 * Math.sin(a), cy - 0.03 * Math.cos(a), 0, L / 2 + 0.002, 0.03, 0.6, new THREE.Euler(0, 0, a), "obs");
        x += L * Math.cos(a); h += L * Math.sin(a);
      };
      ramp(0.4, 10); this.hooks.label?.("10°", 0.4, 0.06, -0.3);
      ramp(0.35, 20); this.hooks.label?.("20°", 0.8, 0.14, -0.3);
      ramp(0.3, 0); ramp(0.8, -14); this.hooks.label?.("xuống 14°", 1.6, 0.14, -0.3);
    } else if (this.lane === 3) {
      this.gbox(0.4, 0.004, 0, 0.1, 0.004, 0.3, null, "obs"); this.gbox(0.6, 0.008, 0, 0.1, 0.008, 0.3, null, "obs");
      this.hooks.label?.("8 mm", 0.4, 0.03, -0.35); this.hooks.label?.("16 mm", 0.6, 0.04, -0.35);
    }
    if (this.lane === 4) {   // cau thang: 4 bac cao 30 mm, sau 150 mm, roi chieu nghi
      // len 4 bac, chieu nghi 0.5 m, xuong 4 bac (khong con mep hut)
      for (let k = 1; k <= 4; k++) { const h = 0.03 * k; this.gbox(0.25 + 0.15 * (k - 1) + 0.075, h / 2, 0, 0.075, h / 2, 0.5, null, "obs"); }
      this.gbox(0.85 + 0.25, 0.06, 0, 0.25, 0.06, 0.5, null, "obs");
      for (let k = 1; k <= 4; k++) { const h = 0.03 * (4 - k); if (h > 0) this.gbox(1.35 + 0.15 * (k - 1) + 0.075, h / 2, 0, 0.075, h / 2, 0.5, null, "obs"); }
      this.hooks.label?.("4 bậc × 30 mm", 0.5, 0.16, -0.55);
    }
    if (this.lane === 2) {   // ban lac: tam 400 x 400 dat tai goc, lac quanh 2 truc
      this.table = this.fixed(true);
      this.gbox(0, -0.01, 0, 0.25, 0.01, 0.25, null, "table", this.table);
    }
  }
  private start() { return this.lane === 2 ? new THREE.Vector3(0, 0, 0) : new THREE.Vector3(-0.1, 0, 0); }
  private build(startMode: "nghi" | "dung") {
    const W = this.world, p0 = this.start();
    const zero: Pose = { yaw: 0, a: 0, b: 0 };
    const footZ = fk(zero).z - G.RFOOT;               // tu the 0: dui ngang, cang thang xuong
    const lift = -footZ * MM + 0.002;
    const at = (v: THREE.Vector3) => v.clone().add(p0).add(new THREE.Vector3(0, lift, 0));
    const mk = (pos: THREE.Vector3) => W.createRigidBody(RAPIER.RigidBodyDesc.dynamic().setTranslation(pos.x, pos.y, pos.z).setCanSleep(false));
    this.body = mk(at(F(0, 0, 0)));
    W.createCollider(RAPIER.ColliderDesc.cylinder(30.25 * MM, G.RB * MM).setTranslation(0, 27.75 * MM, 0).setMass(MASS.body).setFriction(0.6).setCollisionGroups(G_ROBOT), this.body);
    for (const phi of G.PHI) {
      const c = Math.cos(phi * D2R), s = Math.sin(phi * D2R);
      const L = (x: number, z: number) => F(x * c, x * s, z);            // khung chan -> forma -> three
      const q = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), phi * D2R);  // xoay quanh truc len (forma z)
      const pc = L(G.RC, G.ZB), pf = L(G.XF, G.ZF), pk = L(G.XF + G.L1, G.ZF), pt = L(G.XF + G.L1 + G.SX, G.ZF + G.SZ);
      const coxa = mk(at(pc)), thigh = mk(at(pf)), shin = mk(at(pk));
      const col = (b: RAPIER.RigidBody, d: RAPIER.ColliderDesc, m: number, mu = 0.6) => W.createCollider(d.setMass(m).setFriction(mu).setCollisionGroups(G_ROBOT), b);
      const rel = (v: THREE.Vector3, o: THREE.Vector3) => v.clone().sub(o);
      // ga hong: khoi 47 x 19 x 17 (dang vien thuoc), day cham dat khi nghi
      col(coxa, RAPIER.ColliderDesc.cuboid(34.5 * MM, 8.5 * MM, 9.5 * MM).setTranslation(...rel(L(G.RC + 17, -16.7), pc).toArray() as [number, number, number]).setRotation(q), MASS.coxa);
      // dui: capsule F -> K; cang chan: capsule K -> mui + bi dem chan
      const cap = (a: THREE.Vector3, b: THREE.Vector3, r: number, o: THREE.Vector3) => {
        const d = b.clone().sub(a), m = a.clone().add(b).multiplyScalar(0.5).sub(o);
        const qq = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.clone().normalize());
        return RAPIER.ColliderDesc.capsule(d.length() / 2, r * MM).setTranslation(m.x, m.y, m.z).setRotation(qq);
      };
      col(thigh, cap(pf, pk, 8, pf), MASS.thigh);
      col(shin, cap(pk, pt, 5, pk), MASS.shin * 0.5);
      const foot = col(shin, RAPIER.ColliderDesc.ball(G.RFOOT * MM).setTranslation(...rel(pt, pk).toArray() as [number, number, number]), MASS.shin * 0.5, 1.0);
      const yAxis = F(-s, c, 0).normalize();                              // truc khop nang dui / goi (forma y cua chan)
      const up = new THREE.Vector3(0, 1, 0);
      const js: Joint[] = [];
      const joint = (p: RAPIER.RigidBody, ch: RAPIER.RigidBody, anchorW: THREE.Vector3, axis: THREE.Vector3) => {
        const pp = p.translation(), cc = ch.translation(), aw = at(anchorW);
        const j = W.createImpulseJoint(RAPIER.JointData.revolute(
          { x: aw.x - pp.x, y: aw.y - pp.y, z: aw.z - pp.z }, { x: aw.x - cc.x, y: aw.y - cc.y, z: aw.z - cc.z }, { x: axis.x, y: axis.y, z: axis.z }), p, ch, true) as RAPIER.RevoluteImpulseJoint;
        j.configureMotorModel(RAPIER.MotorModel.ForceBased);
        js.push({ j, p, c: ch, axis: axis.clone(), tq: 0 });
      };
      joint(this.body, coxa, L(G.RC, 0), up);
      joint(coxa, thigh, pf, yAxis);
      joint(thigh, shin, pk, yAxis);
      this.legs.push({ coxa, thigh, shin, js, phi, foot, dz: 0, touch: false, air: 0, up: 0, hit: 0 });
    }
    this.mode = startMode; this.h = startMode === "dung" ? 1 : 0;
    // tu the 0 -> dat ngay vao tu the bat dau (servo keo ve trong 0.4 s dau)
  }
  /** goc khop hien tai (do) */
  angle(J: Joint) {
    const a = J.p.rotation(), b = J.c.rotation();
    const qr = new THREE.Quaternion(a.x, a.y, a.z, a.w).invert().multiply(new THREE.Quaternion(b.x, b.y, b.z, b.w));
    return (2 * Math.atan2(qr.x * J.axis.x + qr.y * J.axis.y + qr.z * J.axis.z, qr.w)) / D2R;
  }
  private rate(J: Joint) {
    const a = J.p.angvel(), b = J.c.angvel();
    const ra = J.p.rotation(), axW = J.axis.clone().applyQuaternion(new THREE.Quaternion(ra.x, ra.y, ra.z, ra.w));
    return (b.x - a.x) * axW.x + (b.y - a.y) * axW.y + (b.z - a.z) * axW.z;
  }
  /** servo SG90: bam goc dat, gioi han toc do quay va mo-men (dich diem dat cua motor vi tri an de mo-men khong vuot TMAX) */
  private servo(J: Joint, targetDeg: number, dt: number) {
    const th = this.angle(J) * D2R, w = this.rate(J);
    let tgt = targetDeg * D2R;
    const prev = (J as Joint & { cmd?: number }).cmd ?? th;
    const step = SERVO.WMAX * dt; tgt = Math.max(prev - step, Math.min(prev + step, tgt));
    (J as Joint & { cmd?: number }).cmd = tgt;
    let tq = SERVO.K * (tgt - th) - SERVO.D * w;
    if (Math.abs(tq) > SERVO.TMAX) { tq = Math.sign(tq) * SERVO.TMAX; tgt = th + (tq + SERVO.D * w) / SERVO.K; }
    J.tq = tq;
    J.j.configureMotorPosition(tgt, SERVO.K, SERVO.D);
  }
  state() {
    const t = this.body.translation(), r = this.body.rotation();
    const q = new THREE.Quaternion(r.x, r.y, r.z, r.w);
    const fwd = new THREE.Vector3(1, 0, 0).applyQuaternion(q), left = new THREE.Vector3(0, 0, -1).applyQuaternion(q), upv = new THREE.Vector3(0, 1, 0).applyQuaternion(q);
    const v = this.body.linvel();
    return {
      pos: new THREE.Vector3(t.x, t.y, t.z), q,
      pitch: Math.asin(Math.max(-1, Math.min(1, fwd.y))) / D2R,     // + = mui ngoc len
      roll: Math.asin(Math.max(-1, Math.min(1, left.y))) / D2R,     // + = ben trai cao
      upY: upv.y, speed: v.x * fwd.x + v.z * fwd.z,
      heading: Math.atan2(-fwd.z, fwd.x) / D2R,
      load: Math.max(...this.legs.flatMap((l) => l.js.map((j) => Math.abs(j.tq) / SERVO.TMAX))),
    };
  }
  /** bo dieu khien (chay o day = mau cho firmware): chuyen nghi/dung, di trot bang IK, can bang theo IMU */
  control(dt: number) {
    this.t += dt;
    if (this.table) {   // ban lac sau 2 s
      const tt = Math.max(0, this.t - 2), A = 12 * D2R * Math.min(1, tt / 3);
      const qq = new THREE.Quaternion().setFromEuler(new THREE.Euler(A * Math.sin(tt * 1.1), 0, A * 0.8 * Math.sin(tt * 0.7 + 1)));
      this.table.setNextKinematicRotation({ x: qq.x, y: qq.y, z: qq.z, w: qq.w });
    }
    const st = this.state();
    const startup = Math.min(1, this.t / 0.4);
    this.h += (this.mode === "dung" ? 1 : -1) * dt / 1.5; this.h = Math.max(0, Math.min(1, this.h));
    const ease = 0.5 - 0.5 * Math.cos(Math.PI * this.h);
    // can bang: tich phan goc nghieng than -> nang/ha ban chan (chi khi dung)
    if (this.balance && this.h > 0.99) {
      // PI: tich phan nhanh (8/s) + ti le (0.6) tren goc than da loc; gioi han +-35 deg = gan het bien do khop (hong -56..+20, goi -90..+61)
      const a = 1 - Math.exp(-dt / OPT.tau);   // loc 120 ms: bo dao dong do buoc chan
      this.fp += (st.pitch - this.fp) * a; this.fr += (st.roll - this.fr) * a;
      const dead = (v: number) => Math.abs(v) < 0.8 ? 0 : v - Math.sign(v) * 0.8;   // vung chet 0.8 deg: khong rung khi da phang
      this.ip = Math.max(-35, Math.min(35, this.ip + dead(this.fp) * OPT.ki * dt));
      this.ir = Math.max(-35, Math.min(35, this.ir + dead(this.fr) * OPT.ki * dt));
      const rl = 45 * dt;                                                       // gioi han toc do bu 45 deg/s -> khong giat
      const tp = Math.max(-35, Math.min(35, this.ip + OPT.kp * this.fp)), tr = Math.max(-35, Math.min(35, this.ir + OPT.kp * this.fr));
      this.tilt.p += Math.max(-rl, Math.min(rl, tp - this.tilt.p));
      this.tilt.r += Math.max(-rl, Math.min(rl, tr - this.tilt.r));
    } else { this.tilt.p *= 1 - 2 * dt; this.tilt.r *= 1 - 2 * dt; this.ip = this.tilt.p; this.ir = this.tilt.r; }
    // loc lenh: tang/giam toc trong ~0.35 s -> buoc dai dan, khong giat
    const kf = 1 - Math.exp(-dt / 0.35);
    for (const k of ["vx", "vy", "w"] as const) this.cf[k] += (this.cmd[k] - this.cf[k]) * kf;
    const amp = Math.abs(this.cf.vx) + Math.abs(this.cf.vy) + Math.abs(this.cf.w);
    const moving = this.h > 0.99 && (amp > 0.02 || this.stepping);
    const T = OPT.T, SW = 0.5;   // chu ky (s), ti le thoi gian vung
    if (moving) {
      const prev = this.phase; this.phase = (this.phase + dt / T) % 1;
      if (amp <= 0.02 && prev > this.phase) this.stepping = false;          // dung lai khi het mot chu ky
      else if (amp > 0.02) this.stepping = true;
    }
    // tu the dung tinh tu VI TRI ban chan (khong phai goc): nang gam thi chan van mo rong nhu cu (IK tu gap/duoi goi)
    // giu du tru: tren doc chan sau phai duoi them tan(nghieng)*tam -> tu ha gam neu can (chi khi gam qua cao so voi tam khop)
    const rsv = (Math.abs(Math.tan(this.tilt.p * D2R)) + Math.abs(Math.tan(this.tilt.r * D2R))) * this.Rf * 0.71 + effLift() * 0.3 + 6;
    const Ht = Math.min(OPT.H, hmax(this.Rf) - rsv);
    const kh = Math.min(1, dt / 0.5); this.Hf += (Ht - this.Hf) * kh; this.Rf += (OPT.R - this.Rf) * kh;   // doi muot trong ~0.5 s
    const base = { x: this.Rf, z: fk(DUNG).z - this.Hf };
    const STAND: Pose = ik(base.x, 0, base.z);
    // cham dat tung chan (cam bien: dong servo/cong tac dau chan tren robot that)
    for (const leg of this.legs) { leg.touch = false; this.world.contactPairsWith(leg.foot, (o) => { this.world.contactPair(leg.foot, o, (m) => { if (m.numContacts() > 0) leg.touch = true; }); }); }
    { const m = this.legs.reduce((a, l) => a + l.dz, 0) / 4; for (const l of this.legs) l.dz -= m; }   // chi giu chenh lech giua cac chan
    // giu huong (con quay IMU): khi khong ra lenh quay, tu bu lech huong
    if (Math.abs(this.cmd.w) > 0.02 || !moving) this.hd0 = st.heading;
    else { let e = st.heading - this.hd0; e = ((e + 540) % 360) - 180; this.cf.w = Math.max(-0.4, Math.min(0.4, -e * 0.04)); }
    const shx = 0, shy = 0;
    this.legs.forEach((leg, i) => {
      let pose: Pose;
      if (this.h < 0.99) {
        const p = (k: keyof Pose) => NGHI[k] + (STAND[k] - NGHI[k]) * ease;
        pose = { yaw: p("yaw"), a: p("a"), b: p("b") };
      } else {
        const c = Math.cos(leg.phi * D2R), s = Math.sin(leg.phi * D2R);
        const bx = base.x * c, by = base.x * s;                         // chan dung trong khung than (mm)
        const ph = (this.phase + (i === 0 || i === 2 ? 0 : 0.5)) % 1;   // song: 0,2,1,3 lech 1/4
        // tru: ban chan lui deu (u 0.5 -> -0.5); vung: ve truoc theo duong cong em (cosin), nhac len hinh sin^2
        let u = 0, lift = 0, swing = false, q = 0;
        if (moving) {
          if (ph < 1 - SW) u = 0.5 - ph / (1 - SW);
          else { swing = true; q = (ph - (1 - SW)) / SW; u = -0.5 * Math.cos(Math.PI * q); lift = (effLift() + leg.up) * Math.sin(Math.PI * q) ** OPT.lp * Math.min(1, amp * 2 + 0.3); }
        }
        // thich nghi dia hinh: cuoi pha vung / pha tru ma chua cham dat -> duoi chan xuong tim mat dat (toi -40 mm);
        // cham dat som (bac cao) -> giu do cao do. Tru trung binh 4 chan de than khong tut.
        leg.air = leg.touch ? 0 : leg.air + dt;
        // phan xa vap: chan dang vung (truoc 75%) ma cham vat -> nhac cao them (toi +40 mm); het pha vung thi quen
        leg.hit = 0;
        if (leg.hit > 0.03) leg.up = Math.min(40, leg.up + 250 * dt); else if (!swing) leg.up = Math.max(0, leg.up - 60 * dt);
        if (this.h > 0.99 && moving) {
          const win = (swing && q > 0.8) || (!swing && ph < 0.12);           // quanh luc dat chan
          if (OPT.adapt && win && leg.air > 0.04) leg.dz = Math.max(-40, leg.dz - 150 * dt);
          else if (swing && q < 0.5) leg.dz += (this.legs.reduce((a, l) => a + l.dz, 0) / 4 - leg.dz) * Math.min(1, 3 * dt);
        } else leg.dz *= 1 - 0.5 * dt;
        leg.dz *= 1 - 0.3 * dt;                                            // quen dan khi da tren mat phang
        const S = effS();   // buoc toi da (mm)
        const fx = bx + shx + u * S * (this.cf.vx - this.cf.w * by / 100), fy = by + shy + u * S * (this.cf.vy + this.cf.w * bx / 100);
        const tz = Math.tan(this.tilt.p * D2R) * fx + Math.tan(this.tilt.r * D2R) * fy;   // mat phang dia hinh uoc tinh tai diem dat chan (ca khi vung)
        const fz = base.z + lift + tz + leg.dz;
        const lx = fx * c + fy * s, ly = -fx * s + fy * c;               // khung than -> khung chan
        pose = ik(lx, ly, fz);
      }
      const k = (v: number) => v * startup;
      this.servo(leg.js[0], k(pose.yaw), dt); this.servo(leg.js[1], k(pose.a), dt); this.servo(leg.js[2], k(pose.b), dt);
    });
  }
  step() { this.world.step(); }
}
