// Vite plugin: API danh muc, xuat .forma -> .glb (hang doi 1 viec), phuc vu file repo, theo doi thay doi .forma.
import fs from "node:fs";
import path from "node:path";
import crypto from "node:crypto";
import { spawn } from "node:child_process";
import type { Plugin, ViteDevServer } from "vite";
import { REPO, scanAll, safePath } from "./repo";

/** Thu muc file in ung voi mot canh: ban phat hanh -> releases/vX/[bien-the/]print, nhap -> work/in. */
function walkFiles(d: string): string[] {
  return fs.readdirSync(d, { withFileTypes: true }).flatMap((e) => {
    const p = path.join(d, e.name);
    return e.isDirectory() ? walkFiles(p) : [p];
  });
}

/** Nen file thanh zip (giu duong dan tuong doi so voi base) bang python zipfile. */
function zipFiles(base: string, files: string[]): Promise<Buffer> {
  const py = "import sys,zipfile,io,os\nb=sys.argv[1];buf=io.BytesIO()\nwith zipfile.ZipFile(buf,'w',zipfile.ZIP_DEFLATED) as z:\n  for f in sys.argv[2:]: z.write(f, os.path.relpath(f,b))\nsys.stdout.buffer.write(buf.getvalue())";
  return new Promise((resolve, reject) => {
    const p = spawn("python3", ["-I", "-c", py, base, ...files]);
    const out: Buffer[] = [];
    let err = "";
    p.stdout.on("data", (d) => out.push(d));
    p.stderr.on("data", (d) => (err += d));
    p.on("close", (c) => (c === 0 ? resolve(Buffer.concat(out)) : reject(new Error(err))));
  });
}

export function printDir(scene: string): string | null {
  const abs = safePath(scene);
  if (!abs) return null;
  const m = abs.match(/^(.*\/products\/[^/]+)\/releases\/(v[^/]+)\/(.*)$/);
  const parts = m ? m[3].split("/") : [];
  const variant = !m ? undefined : ["source", "cad"].includes(parts[0]) ? (parts.length > 2 ? parts[1] : undefined) : parts[0];
  const cands = m
    ? [variant && `${m[1]}/releases/${m[2]}/${variant}/print`, `${m[1]}/releases/${m[2]}/print`, `${m[1]}/releases/${m[2]}`]
    : (() => { const pm = abs.match(/^(.*\/products\/[^/]+)\/(?:src|work)\/(?:([^/]+)\/)?/); if (!pm) return [];
        const v = pm[2] && pm[2] !== "in" && !pm[2].endsWith(".forma") ? pm[2] : undefined;
        return [v && `${pm[1]}/work/${v}/in`, `${pm[1]}/work/in`, v && `${pm[1]}/work/${v}`, `${pm[1]}/work`]; })();
  return (cands.filter(Boolean) as string[]).find((d) => fs.existsSync(d)) ?? null;
}

const CACHE = path.resolve(import.meta.dirname, "../.cache/models");
fs.mkdirSync(CACHE, { recursive: true });

const MIME: Record<string, string> = {
  ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".svg": "image/svg+xml", ".webp": "image/webp",
  ".md": "text/markdown; charset=utf-8", ".glb": "model/gltf-binary", ".stl": "model/stl", ".3mf": "model/3mf",
  ".step": "application/step", ".obj": "text/plain", ".forma": "text/plain; charset=utf-8",
};

const LIMITED = path.join(process.env.HOME ?? "", ".local/bin/limited");

interface Job { file: string; out: string; resolve: (r: ExportResult) => void }
export interface ExportResult { ok: boolean; out?: string; log: string; ms: number }

// Hang doi: moi lan chi 1 tien trinh forma-3d (quy tac may: mot viec nang mot luc).
const queue: Job[] = [];
const pending = new Map<string, Promise<ExportResult>>();
let busy = false;

function cacheFile(abs: string) {
  const st = fs.statSync(abs);
  const h = crypto.createHash("sha1").update(`${abs}|${st.mtimeMs}|${st.size}`).digest("hex").slice(0, 16);
  return path.join(CACHE, `${h}.glb`);
}

function runNext() {
  if (busy || !queue.length) return;
  busy = true;
  const job = queue.shift()!;
  const t0 = Date.now();
  const tmp = `${job.out}.tmp.glb`;
  const args = ["-y", "forma-3d", "eval", "--scene", "--out", tmp, job.file];
  const useLimited = fs.existsSync(LIMITED);
  const p = useLimited ? spawn(LIMITED, ["npx", ...args], { cwd: REPO }) : spawn("npx", args, { cwd: REPO });
  let log = "";
  p.stdout.on("data", (d) => (log += d));
  p.stderr.on("data", (d) => (log += d));
  p.on("close", () => {
    const ok = fs.existsSync(tmp) && !/^ERR/m.test(log);
    if (ok) fs.renameSync(tmp, job.out); else fs.rmSync(tmp, { force: true });
    job.resolve({ ok, out: ok ? job.out : undefined, log: log.trim(), ms: Date.now() - t0 });
    busy = false;
    runNext();
  });
}

export function exportForma(abs: string): Promise<ExportResult> {
  const out = cacheFile(abs);
  if (fs.existsSync(out)) return Promise.resolve({ ok: true, out, log: "cache", ms: 0 });
  const running = pending.get(out);
  if (running) return running;
  const pr = new Promise<ExportResult>((resolve) => { queue.push({ file: abs, out, resolve }); runNext(); });
  pending.set(out, pr);
  pr.finally(() => pending.delete(out));
  return pr;
}

function send(res: import("node:http").ServerResponse, code: number, body: string | Buffer, type = "application/json") {
  res.statusCode = code;
  res.setHeader("Content-Type", type);
  res.setHeader("Cache-Control", "no-store");
  res.end(body);
}

export function formaPlugin(): Plugin {
  return {
    name: "forma-repo",
    configureServer(server: ViteDevServer) {
      server.middlewares.use(async (req, res, next) => {
        const url = new URL(req.url ?? "/", "http://x");
        try {
          if (url.pathname === "/api/kho-anh" && req.method === "POST") {
            const id = (url.searchParams.get("id") ?? "").replace(/[^a-z0-9_-]/gi, "");
            const ext = (url.searchParams.get("ext") ?? "jpg").replace(/[^a-z]/gi, "").toLowerCase();
            if (!id || !["jpg", "jpeg", "png", "webp"].includes(ext)) return send(res, 400, '{"error":"sai ten"}');
            const chunks: Buffer[] = [];
            for await (const c of req) chunks.push(c as Buffer);
            const dir = path.join(REPO, "kho", "anh");
            fs.mkdirSync(dir, { recursive: true });
            const rel = `kho/anh/${id}.${ext}`;
            fs.writeFileSync(path.join(REPO, rel), Buffer.concat(chunks));
            return send(res, 200, JSON.stringify({ path: rel }));
          }
          if (url.pathname === "/api/kho") {
            const f = path.join(REPO, "kho", "linh-kien-thua.json");
            if (req.method === "POST") {
              const chunks: Buffer[] = [];
              for await (const c of req) chunks.push(c as Buffer);
              const data = JSON.parse(Buffer.concat(chunks).toString("utf8"));
              if (!data || !Array.isArray(data.items)) return send(res, 400, '{"error":"sai dinh dang"}');
              fs.writeFileSync(f, JSON.stringify(data, null, 2) + "\n");
              return send(res, 200, '{"ok":true}');
            }
            return send(res, 200, fs.existsSync(f) ? fs.readFileSync(f) : '{"items":[]}');
          }
          if (url.pathname === "/api/manifest") return send(res, 200, JSON.stringify(scanAll()));
          if (url.pathname === "/api/model") {
            const abs = safePath(url.searchParams.get("path") ?? "");
            if (!abs || !/\.(forma|glb)$/.test(abs) || !fs.existsSync(abs)) return send(res, 404, '{"error":"khong tim thay"}');
            if (abs.endsWith(".glb")) return send(res, 200, fs.readFileSync(abs), MIME[".glb"]);
            const r = await exportForma(abs);
            if (!r.ok || !r.out) return send(res, 500, JSON.stringify({ error: "xuat loi", log: r.log }));
            return send(res, 200, fs.readFileSync(r.out), MIME[".glb"]);
          }
          if (url.pathname === "/api/print-files") {
            const dir = printDir(url.searchParams.get("path") ?? "");
            if (!dir) return send(res, 200, JSON.stringify({ dir: null, files: [] }));
            const files = walkFiles(dir).filter((f) => /\.(stl|3mf)$/i.test(f))
              .map((f) => ({ path: path.relative(dir, f).split(path.sep).join("/"), size: fs.statSync(f).size })).sort((a, b) => a.path.localeCompare(b.path));
            return send(res, 200, JSON.stringify({ dir: path.relative(REPO, dir), files }));
          }
          if (url.pathname === "/api/zip") {
            const scene = url.searchParams.get("path") ?? "";
            const type = url.searchParams.get("type") === "3mf" ? "3mf" : "stl";
            const dir = printDir(scene);
            if (!dir) return send(res, 404, '{"error":"chua co thu muc file in"}');
            const pick = url.searchParams.get("files")?.split(",").filter(Boolean);
            const files = walkFiles(dir).filter((f) => f.toLowerCase().endsWith(`.${type}`)
              && (!pick || pick.includes(path.relative(dir, f).split(path.sep).join("/"))));
            if (!files.length) return send(res, 404, JSON.stringify({ error: `khong co file .${type}` }));
            const m = scene.match(/products\/([^/]+)\/(?:releases\/(v[^/]+))?/);
            const all = walkFiles(dir).filter((f) => f.toLowerCase().endsWith(`.${type}`)).length;
            // 1 file: tai thang file do, giu ten goc.
            if (files.length === 1) {
              res.setHeader("Content-Disposition", `attachment; filename="${path.basename(files[0])}"`);
              return send(res, 200, fs.readFileSync(files[0]), MIME[`.${type}`]);
            }
            const head = `${m?.[1] ?? "forma"}_${m?.[2] ?? "nhap"}`;
            // ca bo: nhu cu; mot phan: ghep ten chi tiet (<= 3), nhieu hon thi ghi so chi tiet.
            const stems = files.map((f) => path.basename(f).replace(/\.[^.]+$/, ""));
            const name = files.length === all ? `${head}_${type}.zip`
              : files.length <= 3 ? `${head}_${stems.join("+")}_${type}.zip`
              : `${head}_${files.length}-chi-tiet_${type}.zip`;
            const zip = await zipFiles(dir, files);
            res.setHeader("Content-Disposition", `attachment; filename="${name}"`);
            return send(res, 200, zip, "application/zip");
          }
          if (url.pathname === "/api/open-print" && req.method === "POST") {
            const dir = printDir(url.searchParams.get("path") ?? "");
            if (!dir) return send(res, 404, '{"error":"chua co thu muc file in"}');
            spawn("xdg-open", [dir], { detached: true, stdio: "ignore" }).unref();
            return send(res, 200, JSON.stringify({ dir: path.relative(REPO, dir) }));
          }
          if (url.pathname.startsWith("/repo/")) {
            const abs = safePath(decodeURIComponent(url.pathname.slice(6)));
            if (!abs || !fs.existsSync(abs) || !fs.statSync(abs).isFile()) return send(res, 404, "khong tim thay", "text/plain");
            const type = MIME[path.extname(abs).toLowerCase()] ?? "application/octet-stream";
            if (url.searchParams.has("tai")) res.setHeader("Content-Disposition", `attachment; filename="${path.basename(abs)}"`);
            return send(res, 200, fs.readFileSync(abs), type);
          }
        } catch (e) {
          return send(res, 500, JSON.stringify({ error: String(e) }));
        }
        next();
      });

      // Theo doi .forma va anh trong products/: bao client tai lai.
      const products = path.join(REPO, "products");
      server.watcher.add(products);
      const onChange = (f: string) => {
        if (!f.startsWith(products)) return;
        const r = path.relative(REPO, f).split(path.sep).join("/");
        if (f.endsWith(".forma")) {
          // Xuat truoc de client tai ve nhanh; gui su kien khi xong.
          exportForma(f).then((x) => server.ws.send({ type: "custom", event: "forma:changed", data: { path: r, ok: x.ok, log: x.ok ? "" : x.log } }));
        } else if (/\.(md|png|jpe?g|svg|stl|3mf)$/i.test(f)) {
          server.ws.send({ type: "custom", event: "repo:changed", data: { path: r } });
        }
      };
      server.watcher.on("change", onChange);
      server.watcher.on("add", onChange);
    },
  };
}
