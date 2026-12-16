// Quet repo forma-designs: san pham, canh (.forma), ban phat hanh, anh, file tai ve.
import fs from "node:fs";
import path from "node:path";
import { execFileSync } from "node:child_process";

export const REPO = path.resolve(import.meta.dirname, "../..");
const PRODUCTS = path.join(REPO, "products");

export type SceneKind = "nhap" | "lap-rap" | "phat-hanh";
export interface Scene { id: string; label: string; kind: SceneKind; version?: string; path: string }
export interface FileRef { label: string; path: string }
export interface Release { version: string; images: FileRef[]; downloads: FileRef[]; readme?: string }
export interface Product {
  id: string; title: string; status: string; current?: string; updated: number;
  readme?: string; changelog?: string; firmware?: { text: string; url?: string };
  scenes: Scene[]; releases: Release[]; draftImages: FileRef[]; draftDownloads: FileRef[];
}

const rel = (p: string) => path.relative(REPO, p).split(path.sep).join("/");
const exists = (p: string) => fs.existsSync(p);
const ls = (d: string) => (exists(d) ? fs.readdirSync(d, { withFileTypes: true }) : []);

function walk(dir: string, pred: (f: string) => boolean, depth = 4): string[] {
  if (depth < 0) return [];
  const out: string[] = [];
  for (const e of ls(dir)) {
    const p = path.join(dir, e.name);
    if (e.isDirectory()) out.push(...walk(p, pred, depth - 1));
    else if (pred(p)) out.push(p);
  }
  return out.sort();
}

const isImg = (f: string) => /\.(png|jpe?g|svg|webp)$/i.test(f);
const isDl = (f: string) => /\.(stl|3mf|step|glb|obj)$/i.test(f);
const verKey = (v: string) => v.replace(/^v/, "").split(".").map((n) => n.padStart(4, "0")).join(".");

/** Canh lap rap trong work/: file .forma co ten goi y lap rap (lap, xe, tach_doc...), bo file tach roi va file in. */
function isAssembly(f: string) {
  const b = path.basename(f);
  return /^(lap|xe|tach_doc|cat|mat_cat)/.test(b) && !f.includes(`${path.sep}in${path.sep}`);
}

/** Chi phan hinh hoc: bo comment, mau/do nham (doi mau khong tinh la ban moi). */
const geom = (t: string) => t.split("\n").filter((l) => !l.trim().startsWith("#"))
  .join("\n").replace(/color=\([^)]*\)/g, "").replace(/roughness=[0-9.]+/g, "").replace(/\s+/g, " ").trim();

const git = (args: string[]) => execFileSync("git", args, { cwd: REPO, maxBuffer: 64 << 20 }).toString();
/** Ban sao nguon .forma cua cac nhanh khac (bat bien theo commit) — viewer doc tu day, khong can gop nhanh. */
export const BRANCHES = path.resolve(import.meta.dirname, "../.cache/branches");

/** Nhap tren NHANH KHAC (<san-pham>/<viec>, khac nhanh dang mo): hien canh lap rap cua nhanh do ma khong can checkout/gop.
 *  Chi hien khi hinh hoc src/ cua nhanh khac thu muc lam viec (nhanh da gop/giong het thi an). */
// San pham chi co tren nhanh (chua gop): README/CHANGELOG/docs doc tu nhanh moi nhat -> .cache/branches/<sha>/
function branchDocs(id: string): { readme?: string; changelog?: string; text: string } {
  try {
    const cur = git(["rev-parse", "--abbrev-ref", "HEAD"]).trim();
    const refs = git(["for-each-ref", "--sort=-committerdate", "--format=%(refname:short)", "refs/heads/"]).split("\n")
      .map((x) => x.trim()).filter((b) => b.startsWith(`${id}/`) && b !== cur);
    for (const b of refs) {
      const sha = git(["rev-parse", b]).trim();
      const files = git(["ls-tree", "-r", "--name-only", sha, "--", `products/${id}/README.md`, `products/${id}/CHANGELOG.md`, `products/${id}/docs`])
        .split("\n").filter(Boolean);
      if (!files.some((f) => f.endsWith("/README.md"))) continue;
      const base = path.join(BRANCHES, sha);
      for (const f of files) {
        const dst = path.join(base, f);
        if (exists(dst)) continue;
        fs.mkdirSync(path.dirname(dst), { recursive: true });
        fs.writeFileSync(dst, execFileSync("git", ["show", `${sha}:${f}`], { cwd: REPO, maxBuffer: 64 << 20 }));
      }
      const r = path.join(base, `products/${id}/README.md`), c = path.join(base, `products/${id}/CHANGELOG.md`);
      return { readme: rel(r), changelog: exists(c) ? rel(c) : undefined, text: fs.readFileSync(r, "utf8") };
    }
  } catch { /* bo qua */ }
  return { text: "" };
}

function branchScenes(id: string, dir: string): Scene[] {
  let cur = "", refs: string[] = [];
  try {
    cur = git(["rev-parse", "--abbrev-ref", "HEAD"]).trim();
    refs = git(["for-each-ref", "--format=%(refname:short)", "refs/heads/"]).split("\n").map((x) => x.trim())
      .filter((b) => b.startsWith(`${id}/`) && b !== cur);
  } catch { return []; }
  const out: Scene[] = [];
  for (const b of refs) {
    try {
      const sha = git(["rev-parse", b]).trim();
      // da gop vao nhanh dang mo -> nam san trong thu muc lam viec, bo qua
      try { execFileSync("git", ["merge-base", "--is-ancestor", sha, "HEAD"], { cwd: REPO }); continue; } catch {}
      const files = git(["ls-tree", "-r", "--name-only", sha, "--", `products/${id}/src`, `products/${id}/work`]).split("\n")
        .filter((f) => f.endsWith(".forma") && !f.includes("/work/in/") && (f.includes("/src/") || /\/work\/(?:[^/]+\/)?(lap|xe)[^/]*\.forma$/.test(f)));
      const srcs = files.filter((f) => f.includes("/src/"));
      if (!srcs.length) continue;
      const read = (f: string) => git(["show", `${sha}:${f}`]);
      const same = srcs.every((f) => { const w = path.join(REPO, f); return exists(w) && geom(fs.readFileSync(w, "utf8")) === geom(read(f)); });
      if (same) continue;
      const base = path.join(BRANCHES, sha);
      for (const f of files) {
        const dst = path.join(base, f);
        if (exists(dst)) continue;
        fs.mkdirSync(path.dirname(dst), { recursive: true });
        fs.writeFileSync(dst, read(f));
      }
      // moi bien the (src/<bien-the>/) mot canh: work/[bien-the/](lap|xe)*.forma neu co, khong thi file src
      const seen = new Set<string>();
      for (const f of srcs) {
        const v = path.posix.relative(`products/${id}/src`, path.posix.dirname(f));
        if (seen.has(v)) continue;
        seen.add(v);
        const asm = files.filter((x) => path.posix.dirname(x) === path.posix.join(`products/${id}/work`, v)
          && x.includes("/work/")).sort((a, c) => a.length - c.length)[0];
        const r = rel(path.join(base, asm ?? f));
        out.push({ id: r, label: `Nhánh ${b.slice(id.length + 1)} (chưa gộp)${v ? ` · ${v}` : ""}`, kind: "nhap", path: r });
      }
    } catch { /* nhanh loi: bo qua */ }
  }
  return out;
}

export function scanProduct(id: string): Product | null {
  const dir = path.join(PRODUCTS, id);
  if (!exists(dir)) return null;
  const readmeP = path.join(dir, "README.md");
  const bd = exists(readmeP) ? undefined : branchDocs(id);
  const readme = exists(readmeP) ? fs.readFileSync(readmeP, "utf8") : bd!.text;
  const title = (readme.match(/^#\s+(.+)$/m)?.[1] ?? id).trim();
  const status = (readme.match(/\*\*(Trạng thái|Phiên bản hiện hành):\*\*\s*(.+)$/m)?.[2] ?? "").trim();
  // Firmware o repo rieng (nguoi dung 2026-12-14): README co dong "**Firmware:** ..." -> hien tren viewer
  const fwLine = readme.match(/\*\*Firmware:\*\*\s*(.+)$/m)?.[1]?.trim();
  const firmware = fwLine ? { text: fwLine, url: fwLine.match(/https?:\/\/[^\s)>\]]+/)?.[0] } : undefined;

  const scenes: Scene[] = [];
  const releases: Release[] = [];
  const relDirs = ls(path.join(dir, "releases")).filter((e) => e.isDirectory() && /^v\d/.test(e.name))
    .map((e) => e.name).sort((a, b) => (verKey(a) < verKey(b) ? 1 : -1));

  // Bo phan co phien ban rieng (nguoi dung 2026-12-16): releases/<bo-phan>/vX.Y.Z, nguon src/<bo-phan>/.
  const compRel = new Map<string, string[]>();
  for (const e of ls(path.join(dir, "releases"))) {
    if (!e.isDirectory() || /^v\d/.test(e.name)) continue;
    const vs = ls(path.join(dir, "releases", e.name)).filter((x) => x.isDirectory() && /^v\d/.test(x.name))
      .map((x) => x.name).sort((a, b) => (verKey(a) < verKey(b) ? 1 : -1));
    if (vs.length) compRel.set(e.name, vs);
  }

  // Ban nhap (tung bien the / bo phan): chi khi src/<sub> khac nguon ban phat hanh moi nhat cua no (hoac chua phat hanh).
  // Hien dang LAP RAP: work/[sub/](lap|xe)*.forma neu co, khong thi chinh file src.
  const srcFiles = walk(path.join(dir, "src"), (f) => f.endsWith(".forma"));
  const bySub = new Map<string, string[]>();
  for (const f of srcFiles) {
    const sub = path.relative(path.join(dir, "src"), path.dirname(f));
    bySub.set(sub, [...(bySub.get(sub) ?? []), f]);
  }
  for (const [sub, files] of bySub) {
    const comp = sub && compRel.get(sub);
    const base = comp ? path.join(dir, "releases", sub, comp[0], "source")
      : relDirs[0] ? path.join(dir, "releases", relDirs[0], "source") : "";
    const changed = !base || files.some((f) => {
      const twin = comp ? path.join(base, path.basename(f)) : path.join(base, path.relative(path.join(dir, "src"), f));
      return !exists(twin) || geom(fs.readFileSync(twin, "utf8")) !== geom(fs.readFileSync(f, "utf8"));
    });
    if (!changed) continue;
    const multi = srcFiles.some((f) => path.dirname(f) === path.join(dir, "src")) && bySub.size > 1;
    const after = sub && !comp && multi ? "" : comp ? ` (sau ${sub} ${comp[0]})` : relDirs[0] ? ` (sau ${compRel.size && !sub ? path.basename(files[0], ".forma") + " " : ""}${relDirs[0]})` : "";
    const wdir = path.join(dir, "work", sub);
    const asm = ls(wdir).filter((e) => e.isFile() && /^(lap|xe)[^/]*\.forma$/.test(e.name)).map((e) => e.name)
      .sort((a, b) => a.length - b.length || a.localeCompare(b))[0];
    const r = rel(asm ? path.join(wdir, asm) : files[0]);
    scenes.push({ id: r, label: `Nháp${after}${sub && !comp ? ` · ${sub}` : ""}`, kind: "nhap", path: r });
  }

  scenes.push(...branchScenes(id, dir));

  // Ban phat hanh: canh lap rap = GLB trong cad/ (hoac <bien-the>/cad/); thieu thi dung nguon .forma.
  const addRelease = (rd: string, v: string, prefix: string) => {
    const glbs = walk(rd, (f) => f.endsWith(".glb") && path.basename(path.dirname(f)) === "cad", 2);
    const pick = new Map<string, string>();
    for (const g of glbs) {
      const sub = path.relative(rd, path.dirname(path.dirname(g)));
      const cur = pick.get(sub);
      const score = (x: string) => (/lap_rap/.test(path.basename(x)) ? 0 : 1);
      if (!cur || score(g) < score(cur)) pick.set(sub, g);
    }
    const ver = prefix ? `${prefix} ${v}` : v;
    if (pick.size) for (const [sub, g] of pick) {
      const r = rel(g);
      scenes.push({ id: r, label: `${ver}${sub ? ` · ${sub}` : ""}`, kind: "phat-hanh", version: ver, path: r });
    }
    else for (const f of walk(path.join(rd, "source"), (f) => f.endsWith(".forma"))) {
      const r = rel(f);
      scenes.push({ id: r, label: `${ver} · ${path.relative(path.join(rd, "source"), f)}`, kind: "phat-hanh", version: ver, path: r });
    }
    releases.push({
      version: ver,
      images: walk(rd, isImg).map((f) => ({ label: path.relative(rd, f), path: rel(f) })),
      downloads: walk(rd, isDl).map((f) => ({ label: path.relative(rd, f), path: rel(f) })),
      readme: exists(path.join(rd, "README.md")) ? rel(path.join(rd, "README.md")) : undefined,
    });
  };
  // Nguoi dung 2026-12-16: moi bo phan chi hien 3 phien ban gan nhat; day releases/vX phang cua san pham nhieu bo phan
  // mang ten bo phan dau tien = ten file .forma nam thang trong src/ (vd sung.forma -> "sung").
  const MAX_VER = 3;
  const flatName = compRel.size ? (srcFiles.find((f) => path.dirname(f) === path.join(dir, "src")) ?? "").replace(/^.*\//, "").replace(/\.forma$/, "") : "";
  for (const v of relDirs.slice(0, MAX_VER)) addRelease(path.join(dir, "releases", v), v, flatName);
  for (const [c, vs] of compRel) for (const v of vs.slice(0, MAX_VER)) addRelease(path.join(dir, "releases", c, v), v, c);
  const work = path.join(dir, "work");
  return {
    id, title, status, updated: lastChange(dir),
    current: relDirs[0],
    readme: exists(readmeP) ? rel(readmeP) : bd?.readme,
    changelog: exists(path.join(dir, "CHANGELOG.md")) ? rel(path.join(dir, "CHANGELOG.md")) : bd?.changelog,
    firmware,
    scenes, releases,
    draftImages: walk(work, isImg, 2).map((f) => ({ label: path.relative(work, f), path: rel(f) })),
    draftDownloads: walk(path.join(work, "in"), isDl, 3).map((f) => ({ label: path.relative(work, f), path: rel(f) })),
  };
}

/** Thoi diem sua gan nhat (giay): max(commit git cuoi, mtime file trong src/ va work/). */
function lastChange(dir: string): number {
  let t = 0;
  try { t = Number(execFileSync("git", ["log", "-1", "--all", "--format=%ct", "--", dir], { cwd: REPO }).toString().trim()) || 0; } catch {}
  for (const f of [...walk(path.join(dir, "src"), () => true, 2), ...walk(path.join(dir, "work"), (f) => f.endsWith(".forma"), 1)])
    t = Math.max(t, Math.floor(fs.statSync(f).mtimeMs / 1000));
  return t;
}

export function scanAll(): Product[] {
  return ls(PRODUCTS).filter((e) => e.isDirectory()).map((e) => scanProduct(e.name))
    .filter((p): p is Product => !!p).sort((a, b) => a.id.localeCompare(b.id));
}

/** Duong dan an toan trong repo (chi products/). Tra null neu ra ngoai. */
export function safePath(p: string): string | null {
  const abs = path.resolve(REPO, p);
  if (!abs.startsWith(PRODUCTS + path.sep) && !abs.startsWith(BRANCHES + path.sep)) return null;
  return abs;
}
