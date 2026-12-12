// Kiem thu vat ly phong lab khong can trinh duyet: npx tsx test/lab_test.ts
import * as THREE from "three";
import { Sim } from "../src/labsim";
await Sim.init();
function run(lane: number, o: Partial<{ driver: string; susp: string; pin: string; duoi: string; mu: number }>, secs = 8, tl = 1, tr = 1) {
  const sim = new Sim({ driver: "tb85", susp: "on", pin: "top", lane, ...o });
  if (o.mu) sim.setMu(o.mu);
  const n = Math.round(secs / sim.world.timestep);
  let maxPitch = 0, maxRoll = 0, flipped = false;
  for (let i = 0; i < n; i++) {
    const t = i * sim.world.timestep;
    sim.control(t < 0.5 ? 0 : tl, t < 0.5 ? 0 : tr, sim.world.timestep); sim.step();
    const s = sim.state();
    maxPitch = Math.max(maxPitch, Math.abs(s.pitch)); maxRoll = Math.max(maxRoll, Math.abs(s.roll));
    if (s.upY < 0.2) flipped = true;
  }
  const s = sim.state();
  return `x=${(s.pos.x * 100).toFixed(1)}cm y=${(s.pos.y * 1000).toFixed(0)}mm v=${(s.speed * 100).toFixed(1)}cm/s pitchMax=${maxPitch.toFixed(0)} rollMax=${maxRoll.toFixed(0)} ${flipped ? "LAT" : ""}`;
}
const args = process.argv.slice(2);
const cases: [string, number, object, number?, number?, number?][] = [
  ["gat40", 8, {}, 10], ["gat40 khong duoi", 8, { duoi: "off" }, 10], ["gat40 bam1.2", 8, { mu: 1.2 }, 10], ["gat40 bam1.2 khong duoi", 8, { mu: 1.2, duoi: "off" }, 10], ["doc bam1.2 tb100", 1, { mu: 1.2, driver: "tb100" }, 14], ["doc bam1.2 tb100 khong duoi", 1, { mu: 1.2, driver: "tb100", duoi: "off" }, 14], ["phang tb85", 0, {}], ["phang l298", 0, { driver: "l298" }], ["quay tai cho", 0, {}, 4, 1, -1],
  ["doc", 1, {}, 14], ["bac", 2, {}, 14], ["da", 3, {}, 10], ["ngang15", 4, {}, 6], ["ngang20", 5, {}, 6], ["ngang25", 6, {}, 6], ["ngang30", 7, {}, 6], ["ngang30 pin duoi", 7, { pin: "low" }, 6],
  ["bac khong giam xoc", 2, { susp: "off" }, 14], ["doc pin duoi", 1, { pin: "low" }, 14],
];
for (const [name, lane, o, secs, tl, tr] of cases) if (!args.length || args.some((a) => name.includes(a))) console.log(name.padEnd(22), run(lane, o, secs, tl, tr));
for (const su of ["on", "off"]) if (args.includes("goc")) {
  const sim = new Sim({ driver: "tb85", susp: su, pin: "top", lane: 0 });
  for (let i = 0; i < 480; i++) { sim.control(0, 0, sim.world.timestep); sim.step(); }
  console.log("y", (sim.state().pos.y * 1000).toFixed(2), "arm angles", [...sim.veh!.bodies.entries()].filter(([k]) => k.startsWith("a")).map(([k, b]) => { const c = sim.veh!.chassis.rotation(), r = b.rotation(); const qc = new THREE.Quaternion(c.x, c.y, c.z, c.w), qa = new THREE.Quaternion(r.x, r.y, r.z, r.w); const rel = qc.invert().multiply(qa); return k + ":" + ((2 * Math.atan2(rel.z, rel.w) * 180) / Math.PI).toFixed(1); }).join(" "));
}
