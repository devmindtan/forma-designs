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
  readme?: string; changelog?: string;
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

export function scanProduct(id: string): Product | null {
  const dir = path.join(PRODUCTS, id);
  if (!exists(dir)) return null;
  const readmeP = path.join(dir, "README.md");
  const readme = exists(readmeP) ? fs.readFileSync(readmeP, "utf8") : "";
  const title = (readme.match(/^#\s+(.+)$/m)?.[1] ?? id).trim();
  const status = (readme.match(/\*\*(Trạng thái|Phiên bản hiện hành):\*\*\s*(.+)$/m)?.[2] ?? "").trim();

  const scenes: Scene[] = [];
  const releases: Release[] = [];
  const relDirs = ls(path.join(dir, "releases")).filter((e) => e.isDirectory() && /^v\d/.test(e.name))
    .map((e) => e.name).sort((a, b) => (verKey(a) < verKey(b) ? 1 : -1));

  // Ban nhap: chi khi src/ khac nguon cua ban phat hanh moi nhat (hoac chua phat hanh). Hien dang LAP RAP:
  // work/[bien-the/](lap|xe)*.forma neu co, khong thi chinh file src.
  const srcFiles = walk(path.join(dir, "src"), (f) => f.endsWith(".forma"));
  const latestSrc = relDirs[0] ? path.join(dir, "releases", relDirs[0], "source") : "";
  const changed = !relDirs[0] || srcFiles.some((f) => {
    const twin = path.join(latestSrc, path.relative(path.join(dir, "src"), f));
    return !exists(twin) || geom(fs.readFileSync(twin, "utf8")) !== geom(fs.readFileSync(f, "utf8"));
  });
  if (changed) {
    const after = relDirs[0] ? ` (sau ${relDirs[0]})` : "";
    const variants = new Map<string, string>(); // bien the -> canh
    for (const f of srcFiles) {
      const sub = path.relative(path.join(dir, "src"), path.dirname(f));
      const key = sub || "";
      if (variants.has(key)) continue;
      const wdir = path.join(dir, "work", sub);
      const asm = ls(wdir).filter((e) => e.isFile() && /^(lap|xe)[^/]*\.forma$/.test(e.name)).map((e) => e.name)
        .sort((a, b) => a.length - b.length || a.localeCompare(b))[0];
      variants.set(key, asm ? path.join(wdir, asm) : f);
    }
    for (const [v, f] of variants) {
      const r = rel(f);
      scenes.push({ id: r, label: `Nháp${after}${v ? ` · ${v}` : ""}`, kind: "nhap", path: r });
    }
  }

  // Ban phat hanh: canh lap rap = GLB trong cad/ (hoac <bien-the>/cad/); thieu thi dung nguon .forma.
  for (const v of relDirs) {
    const rd = path.join(dir, "releases", v);
    const glbs = walk(rd, (f) => f.endsWith(".glb") && path.basename(path.dirname(f)) === "cad", 2);
    const pick = new Map<string, string>();
    for (const g of glbs) {
      const sub = path.relative(rd, path.dirname(path.dirname(g)));
      const cur = pick.get(sub);
      const score = (x: string) => (/lap_rap/.test(path.basename(x)) ? 0 : 1);
      if (!cur || score(g) < score(cur)) pick.set(sub, g);
    }
    if (pick.size) for (const [sub, g] of pick) {
      const r = rel(g);
      scenes.push({ id: r, label: `${v}${sub ? ` · ${sub}` : ""}`, kind: "phat-hanh", version: v, path: r });
    }
    else for (const f of walk(path.join(rd, "source"), (f) => f.endsWith(".forma"))) {
      const r = rel(f);
      scenes.push({ id: r, label: `${v} · ${path.relative(path.join(rd, "source"), f)}`, kind: "phat-hanh", version: v, path: r });
    }
    releases.push({
      version: v,
      images: walk(rd, isImg).map((f) => ({ label: path.relative(rd, f), path: rel(f) })),
      downloads: walk(rd, isDl).map((f) => ({ label: path.relative(rd, f), path: rel(f) })),
      readme: exists(path.join(rd, "README.md")) ? rel(path.join(rd, "README.md")) : undefined,
    });
  }
  const work = path.join(dir, "work");
  return {
    id, title, status, updated: lastChange(dir),
    current: relDirs[0],
    readme: exists(readmeP) ? rel(readmeP) : undefined,
    changelog: exists(path.join(dir, "CHANGELOG.md")) ? rel(path.join(dir, "CHANGELOG.md")) : undefined,
    scenes, releases,
    draftImages: walk(work, isImg, 2).map((f) => ({ label: path.relative(work, f), path: rel(f) })),
    draftDownloads: walk(path.join(work, "in"), isDl, 3).map((f) => ({ label: path.relative(work, f), path: rel(f) })),
  };
}

/** Thoi diem sua gan nhat (giay): max(commit git cuoi, mtime file trong src/ va work/). */
function lastChange(dir: string): number {
  let t = 0;
  try { t = Number(execFileSync("git", ["log", "-1", "--format=%ct", "--", dir], { cwd: REPO }).toString().trim()) || 0; } catch {}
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
  if (!abs.startsWith(PRODUCTS + path.sep)) return null;
  return abs;
}
