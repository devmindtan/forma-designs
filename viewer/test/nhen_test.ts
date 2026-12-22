// Kiem thu vat ly robot nhen khong can trinh duyet: npx tsx test/nhen_test.ts
import { Sim, fk, ik, DUNG, NGHI } from "../src/nhensim";
await Sim.init();
const f = fk(DUNG), b = ik(f.x, f.y, f.z);
console.log("IK kiem", JSON.stringify(DUNG), "->", JSON.stringify({ yaw: +b.yaw.toFixed(2), a: +b.a.toFixed(2), b: +b.b.toFixed(2) }));
function run(name: string, lane: number, plan: (s: Sim, t: number) => void, secs: number, balance = true) {
  const sim = new Sim(lane, {}, "nghi"); sim.balance = balance;
  const dt = sim.world.timestep, n = Math.round(secs / dt);
  let maxT = 0, maxP = 0, maxR = 0, fell = false; const p0 = sim.state().pos.clone();
  for (let i = 0; i < n; i++) {
    const t = i * dt; plan(sim, t); sim.control(dt); sim.step();
    const s = sim.state(); if (t > 3) { maxP = Math.max(maxP, Math.abs(s.pitch)); maxR = Math.max(maxR, Math.abs(s.roll)); maxT = Math.max(maxT, s.load); }
    if (s.upY < 0.5) fell = true;
  }
  const s = sim.state();
  console.log(name.padEnd(26), `cao than ${((s.pos.y) * 1000).toFixed(0)}mm  di ${((s.pos.x - p0.x) * 100).toFixed(1)}cm ngang ${((s.pos.z - p0.z) * 100).toFixed(1)}cm  huong ${s.heading.toFixed(0)}°  pitchMax ${maxP.toFixed(1)} rollMax ${maxR.toFixed(1)}  tai servo max ${(maxT * 100).toFixed(0)}% ${fell ? "NGA" : ""}`);
}
run("nghi (giu nguyen)", 0, () => {}, 3);
run("dung day", 0, (s, t) => { if (t > 1) s.mode = "dung"; }, 4);
run("di thang 6s", 0, (s, t) => { if (t > 0.5) s.mode = "dung"; s.cmd.vx = t > 3 ? 1 : 0; }, 9);
run("lui 4s", 0, (s, t) => { if (t > 0.5) s.mode = "dung"; s.cmd.vx = t > 3 ? -1 : 0; }, 7);
run("quay trai 4s", 0, (s, t) => { if (t > 0.5) s.mode = "dung"; s.cmd.w = t > 3 ? 1 : 0; }, 7);
run("ban lac co can bang", 2, (s, t) => { if (t > 0.3) s.mode = "dung"; }, 12, true);
run("ban lac KHONG can bang", 2, (s, t) => { if (t > 0.3) s.mode = "dung"; }, 12, false);
run("doc 10/20", 1, (s, t) => { if (t > 0.5) s.mode = "dung"; s.cmd.vx = t > 3 ? 1 : 0; }, 20);
run("bac 8/16", 3, (s, t) => { if (t > 0.5) s.mode = "dung"; s.cmd.vx = t > 3 ? 1 : 0; }, 16);
run("di ngang trai 4s", 0, (s, t) => { if (t > 0.5) s.mode = "dung"; s.cmd.vy = t > 3 ? 1 : 0; }, 7);
run("di cheo 4s", 0, (s, t) => { if (t > 0.5) s.mode = "dung"; s.cmd.vx = t > 3 ? 0.7 : 0; s.cmd.vy = t > 3 ? 0.7 : 0; }, 7);
run("cau thang - di thuong", 4, (s, t) => { if (t > 0.5) s.mode = "dung"; s.cmd.vx = t > 3 ? 1 : 0; }, 45);
import { OPT, DEF0 } from "../src/nhensim";
function voi(o: object, f: () => void) { Object.assign(OPT, o); f(); Object.assign(OPT, DEF0()); }
voi({ H: 20, R: 115, lift: 30, S: 35, T: 0.55 }, () => run("cau thang - goi y", 4, (s, t) => { if (t > 0.5) s.mode = "dung"; s.cmd.vx = t > 3 ? 1 : 0; }, 45));
voi({ H: 20 }, () => run("phang - gam cao 90mm", 0, (s, t) => { if (t > 0.5) s.mode = "dung"; s.cmd.vx = t > 3 ? 1 : 0; }, 9));
voi({ H: 20 }, () => run("doc - gam cao 90mm", 1, (s, t) => { if (t > 0.5) s.mode = "dung"; s.cmd.vx = t > 3 ? 1 : 0; }, 20));
voi({ R: 150 }, () => run("phang - chan mo 150", 0, (s, t) => { if (t > 0.5) s.mode = "dung"; s.cmd.vx = t > 3 ? 1 : 0; }, 9));
