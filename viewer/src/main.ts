import * as THREE from "three";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";
import { GLTFLoader } from "three/addons/loaders/GLTFLoader.js";
import { RoomEnvironment } from "three/addons/environments/RoomEnvironment.js";
import { marked } from "marked";
import { englishName, groupName } from "./names";
import { thumbnail } from "./thumb";

// ---------- kieu du lieu tu /api/manifest (xem server/repo.ts) ----------
interface FileRef { label: string; path: string }
interface Scene { id: string; label: string; kind: "nhap" | "lap-rap" | "phat-hanh"; version?: string; path: string }
interface Release { version: string; images: FileRef[]; downloads: FileRef[]; readme?: string }
interface Product {
  id: string; title: string; status: string; current?: string; readme?: string; changelog?: string; firmware?: { text: string; url?: string };
  updated: number; scenes: Scene[]; releases: Release[]; draftImages: FileRef[]; draftDownloads: FileRef[];
}

const $ = <T extends HTMLElement>(s: string) => document.querySelector(s) as T;
const canvas = $<HTMLCanvasElement>("#c");
const statusEl = $("#status");
const loadingEl = $("#loading");

// ---------- three.js ----------
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true });
renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
renderer.localClippingEnabled = true;
renderer.toneMapping = THREE.NeutralToneMapping;
renderer.toneMappingExposure = 0.85;
const scene = new THREE.Scene();
scene.background = new THREE.Color(0x1a1d22);
scene.environment = new THREE.PMREMGenerator(renderer).fromScene(new RoomEnvironment(), 0.04).texture;
scene.environmentIntensity = 0.45;
const sun = new THREE.DirectionalLight(0xffffff, 1.6);
sun.position.set(1, 2, 1.5);
scene.add(sun, new THREE.HemisphereLight(0xffffff, 0x333344, 0.4));
const camera = new THREE.PerspectiveCamera(40, 1, 0.1, 100000);
const controls = new OrbitControls(camera, canvas);
controls.enableDamping = true;
let grid: THREE.GridHelper | null = null;

const root = new THREE.Group(); // chua mo hinh dang xem
scene.add(root);
const overlay = new THREE.Group(); // duong do, diem do
scene.add(overlay);

interface Part { node: THREE.Object3D; name: string; base: THREE.Vector3; center: THREE.Vector3; color: string; li?: HTMLLIElement }
let parts: Part[] = [];
let modelBox = new THREE.Box3();
let unitScale = 1; // so mm tren 1 don vi glTF

const clipPlane = new THREE.Plane(new THREE.Vector3(1, 0, 0), 0);
let clipOn = false;

function resize() {
  const r = canvas.parentElement!.getBoundingClientRect();
  renderer.setSize(r.width, r.height, false);
  camera.aspect = r.width / Math.max(r.height, 1);
  camera.updateProjectionMatrix();
}
new ResizeObserver(resize).observe(canvas.parentElement!);
renderer.setAnimationLoop(() => { controls.update(); renderer.render(scene, camera); });

// ---------- tai mo hinh ----------
const loader = new GLTFLoader();
let currentProduct: Product | null = null;
let currentScene: Scene | null = null;
let loadToken = 0;

async function loadScene(sc: Scene, keepView = false) {
  const token = ++loadToken;
  currentScene = sc;
  location.hash = `${currentProduct?.id ?? ""}|${sc.path}`;
  loadingEl.hidden = false;
  statusEl.textContent = "Đang xuất bằng forma-3d…";
  const t0 = performance.now();
  try {
    const res = await fetch(`/api/model?path=${encodeURIComponent(sc.path)}`);
    if (!res.ok) {
      const j = await res.json().catch(() => ({}));
      throw new Error(`${j.error ?? res.status}\n${j.log ?? ""}`);
    }
    const buf = await res.arrayBuffer();
    const gltf = await loader.parseAsync(buf, "");
    if (token !== loadToken) return;
    setModel(gltf.scene, keepView);
    statusEl.textContent = `${parts.length} chi tiết · ${Math.round(performance.now() - t0)} ms`;
  } catch (e) {
    if (token !== loadToken) return;
    statusEl.innerHTML = `<span class="err">Lỗi: ${String((e as Error).message).slice(0, 400)}</span>`;
  } finally {
    if (token === loadToken) loadingEl.hidden = true;
  }
}

function setModel(obj: THREE.Object3D, keepView: boolean) {
  const prevVisible = new Map(parts.map((p) => [p.name, p.node.visible]));
  root.clear();
  clearMeasure();
  root.add(obj);
  obj.updateMatrixWorld(true);
  modelBox = new THREE.Box3().setFromObject(obj);
  const size = modelBox.getSize(new THREE.Vector3());
  unitScale = Math.max(size.x, size.y, size.z) < 2 ? 1000 : 1; // glTF met -> mm

  // moi node con cap dau = mot chi tiet Forma
  const nodes = obj.children.length === 1 && obj.children[0].children.length > 1 ? obj.children[0].children : obj.children;
  parts = nodes.map((node) => {
    const b = new THREE.Box3().setFromObject(node);
    let color = "#999";
    const capList: THREE.Mesh[] = [];
    node.traverse((m) => {
      if ((m as THREE.Mesh).isMesh && !m.userData.cap) {
        const mesh = m as THREE.Mesh;
        const mats = Array.isArray(mesh.material) ? mesh.material : [mesh.material];
        mesh.material = mats.map((mt) => {
          const c = (mt as THREE.MeshStandardMaterial).clone();
          c.side = THREE.FrontSide;
          c.clippingPlanes = [clipPlane];
          c.clipShadows = true;
          if (c.color) color = `#${c.color.getHexString()}`;
          return c;
        }) as unknown as THREE.Material;
        if (mats.length === 1) mesh.material = (mesh.material as unknown as THREE.Material[])[0];
        // Mat cat: ve mat trong (BackSide) bang mau phang -> nhin nhu mat cat dac, khong bi soc xam.
        if (!mesh.userData.cap) {
          const base = (mats[0] as THREE.MeshStandardMaterial).color?.clone() ?? new THREE.Color(0x999999);
          const cap = new THREE.Mesh(mesh.geometry, new THREE.MeshBasicMaterial({
            color: base.multiplyScalar(0.72), side: THREE.BackSide, clippingPlanes: [clipPlane], polygonOffset: true, polygonOffsetFactor: 1, polygonOffsetUnits: 1 }));
          cap.userData.cap = true;
          cap.raycast = () => {};
          capList.push(cap);
          mesh.add(cap);
        }
      }
    });
    node.visible = prevVisible.get(node.name) ?? true;
    return { node, name: node.name || "(không tên)", base: node.position.clone(), center: b.getCenter(new THREE.Vector3()), color };
  });
  selected.clear();
  buildPartList();
  applyExplode();
  applySelection();
  applyEdges();
  updateGrid();
  showDims();
  if (!keepView) fitView();
}

function fitView() {
  const box = new THREE.Box3().setFromObject(root);
  if (box.isEmpty()) return;
  const c = box.getCenter(new THREE.Vector3());
  const r = box.getBoundingSphere(new THREE.Sphere()).radius;
  const d = r / Math.sin(THREE.MathUtils.degToRad(camera.fov / 2)) * 1.1;
  camera.position.copy(c).add(new THREE.Vector3(1, 0.75, 1.2).normalize().multiplyScalar(d));
  camera.near = d / 100; camera.far = d * 100; camera.updateProjectionMatrix();
  controls.target.copy(c);
  controls.update();
}

function updateGrid() {
  if (grid) { scene.remove(grid); grid.dispose(); grid = null; }
  if (!$<HTMLInputElement>("#opt-grid").checked || modelBox.isEmpty()) return;
  const size = modelBox.getSize(new THREE.Vector3());
  const step = 10 / unitScale; // o 10 mm
  const n = Math.max(10, Math.ceil((Math.max(size.x, size.z) * 1.6) / step / 10) * 10);
  grid = new THREE.GridHelper(n * step, n, 0x3a404a, 0x262a31);
  const c = modelBox.getCenter(new THREE.Vector3());
  grid.position.set(c.x, modelBox.min.y - 0.01 / unitScale, c.z);
  scene.add(grid);
}

function showDims() {
  const s = modelBox.getSize(new THREE.Vector3()).multiplyScalar(unitScale);
  // hien theo truc Forma: X, Y (sau), Z (cao) — glTF Y-up nen Z_forma = y, Y_forma = -z
  $("#dims").textContent = `Kích thước bao: X ${s.x.toFixed(1)} × Y ${s.z.toFixed(1)} × Z ${s.y.toFixed(1)} mm`;
}

// ---------- danh sach chi tiet ----------
const groupBoxes: { cb: HTMLInputElement; parts: Part[] }[] = [];
/** Cap nhat o tick cua nhom theo chi tiet con: het hien -> bo tick, mot phan -> gach ngang. */
function syncGroups() {
  for (const g of groupBoxes) {
    const n = g.parts.filter((p) => p.node.visible).length;
    g.cb.checked = n === g.parts.length;
    g.cb.indeterminate = n > 0 && n < g.parts.length;
  }
}
function buildPartList() {
  groupBoxes.length = 0;
  const ul = $("#parts");
  ul.innerHTML = "";
  // gom nhom ten co duoi so (pm0, pm1, ... -> pm*) khi nhom co tu 3 chi tiet
  const groups = new Map<string, Part[]>();
  for (const p of parts) {
    const k = p.name.replace(/\d+$/, "");
    groups.set(k, [...(groups.get(k) ?? []), p]);
  }
  for (const [k, g] of groups) {
    if (g.length < 3) { g.forEach((p) => ul.append(partItem(p))); continue; }
    const li = document.createElement("li");
    li.className = "grp";
    li.innerHTML = `<input type="checkbox" ${g.some((p) => p.node.visible) ? "checked" : ""}/><span class="sw" style="background:${g[0].color}"></span><span class="nm">${groupName(currentProduct?.id ?? "", k)} <small>${k}* · ${g.length}</small></span><button class="tg">▸</button>`;
    const cb = li.querySelector("input")!;
    const sub = document.createElement("ul");
    sub.className = "sub"; sub.hidden = true;
    g.forEach((p) => sub.append(partItem(p)));
    cb.onchange = () => { g.forEach((p) => { p.node.visible = cb.checked; p.li!.querySelector("input")!.checked = cb.checked; }); syncGroups(); };
    groupBoxes.push({ cb, parts: g });
    const tg = li.querySelector<HTMLButtonElement>(".tg")!;
    tg.onclick = (e) => { e.stopPropagation(); sub.hidden = !sub.hidden; tg.textContent = sub.hidden ? "▸" : "▾"; };
    ul.append(li, sub);
  }
  syncGroups();
}
function partItem(p: Part) {
  const li = document.createElement("li");
  li.innerHTML = `<input type="checkbox" ${p.node.visible ? "checked" : ""}/><span class="sw" style="background:${p.color}"></span><span class="nm">${englishName(currentProduct?.id ?? "", p.name)} <small>${p.name}</small></span>`;
  const cb = li.querySelector("input")!;
  cb.onchange = () => { p.node.visible = cb.checked; syncGroups(); };
  li.onclick = (e) => { if (e.target !== cb) { flash(p); toggleSelect(p, e.ctrlKey || e.metaKey || e.shiftKey); } };
  p.li = li;
  return li;
}
function setAll(v: boolean) { parts.forEach((p) => { p.node.visible = v; p.li!.querySelector("input")!.checked = v; }); syncGroups(); }
$("#all-on").onclick = () => setAll(true);
$("#all-off").onclick = () => setAll(false);

// ---------- chon chi tiet (mat cat chi ap vao chi tiet dang chon) ----------
const selected = new Set<Part>();
function partOf(o: THREE.Object3D | null): Part | undefined {
  while (o) { const p = parts.find((q) => q.node === o); if (p) return p; o = o.parent; }
  return undefined;
}
const isClipped = (p: Part) => selected.size === 0 || selected.has(p);
/** Bam: chon rieng chi tiet (bam lai de bo). Ctrl/Shift: them/bot vao nhom chon. */
function toggleSelect(p: Part, multi: boolean) {
  if (multi) { if (selected.has(p)) selected.delete(p); else selected.add(p); }
  else if (selected.has(p) && selected.size === 1) selected.clear();
  else { selected.clear(); selected.add(p); }
  applySelection();
}
function applySelection() {
  for (const p of parts) {
    p.li?.classList.toggle("sel", selected.has(p));
    const planes = isClipped(p) ? [clipPlane] : [];
    p.node.traverse((m) => {
      const mm = (m as THREE.Mesh).material as THREE.Material | THREE.Material[] | undefined;
      if (!mm) return;
      for (const x of Array.isArray(mm) ? mm : [mm]) {
        x.clippingPlanes = planes; x.needsUpdate = true;
        // to sang chi tiet dang chon, giu den khi bo chon
        (x as THREE.MeshStandardMaterial).emissive?.setHex(selected.has(p) ? 0x1f5fa8 : 0x000000);
      }
    });
  }
  const n = selected.size;
  $("#cut-target").innerHTML = n === 0 ? "Cắt: <b>tất cả</b> (bấm chi tiết để chỉ cắt chi tiết đó, Ctrl+bấm để chọn thêm)"
    : `Cắt: <b>${n} chi tiết đã chọn</b> <button id="cut-clear">Bỏ chọn</button>`;
  const btn = document.querySelector<HTMLButtonElement>("#cut-clear");
  if (btn) btn.onclick = () => { selected.clear(); applySelection(); };
  applyClip();
}

function flash(_p: Part) { /* to sang giu nguyen theo lua chon: xem applySelection */ }

// ---------- tach roi ----------
const explodeEl = $<HTMLInputElement>("#explode");
function applyExplode() {
  const k = Number(explodeEl.value);
  const c = modelBox.getCenter(new THREE.Vector3());
  const span = modelBox.getSize(new THREE.Vector3()).length();
  for (const p of parts) {
    const dir = p.center.clone().sub(c);
    if (dir.lengthSq() < 1e-9) dir.set(0, 1, 0).multiplyScalar(span * 0.2);
    // doi trong toa do cha cua node
    const off = dir.multiplyScalar(k);
    const parentInv = new THREE.Matrix4().copy(p.node.parent!.matrixWorld).invert();
    const worldBase = p.base.clone().applyMatrix4(p.node.parent!.matrixWorld);
    p.node.position.copy(worldBase.add(off).applyMatrix4(parentInv));
  }
}
explodeEl.oninput = applyExplode;

// ---------- mat cat ----------
const cutPos = $<HTMLInputElement>("#cut-pos");
function applyClip() {
  const mode = (document.querySelector('input[name="cut"]:checked') as HTMLInputElement).value;
  clipOn = mode !== "off";
  cutPos.disabled = !clipOn;
  const flip = $<HTMLInputElement>("#cut-flip").checked ? -1 : 1;
  if (!clipOn) { clipPlane.set(new THREE.Vector3(0, -1, 0), 1e9); return; }
  // truc Forma -> truc glTF: X->x, Y->-z, Z->y
  const axis = { x: new THREE.Vector3(1, 0, 0), y: new THREE.Vector3(0, 0, -1), z: new THREE.Vector3(0, 1, 0) }[mode as "x" | "y" | "z"];
  let box = modelBox;
  if (selected.size) { box = new THREE.Box3(); selected.forEach((p) => box.expandByObject(p.node)); }
  const lo = box.min.dot(axis), hi = box.max.dot(axis);
  const [a, b] = lo < hi ? [lo, hi] : [hi, lo];
  const t = a + (b - a) * Number(cutPos.value);
  const n = axis.clone().multiplyScalar(-flip);
  clipPlane.set(n, t * flip); // giu phan co axis·p < t (hoac > t khi lat)
}
document.querySelectorAll('input[name="cut"]').forEach((r) => ((r as HTMLInputElement).onchange = applyClip));
cutPos.oninput = applyClip;
$<HTMLInputElement>("#cut-flip").onchange = applyClip;

// ---------- vien canh ----------
function applyEdges() {
  const on = $<HTMLInputElement>("#opt-edges").checked;
  root.traverse((m) => {
    const mesh = m as THREE.Mesh;
    if (!mesh.isMesh || mesh.userData.cap) return;
    let ln = mesh.children.find((c) => c.userData.edges) as THREE.LineSegments | undefined;
    if (on && !ln) {
      ln = new THREE.LineSegments(new THREE.EdgesGeometry(mesh.geometry, 30),
        new THREE.LineBasicMaterial({ color: 0x111111, clippingPlanes: [clipPlane] }));
      ln.userData.edges = true;
      mesh.add(ln);
    }
    if (ln) ln.visible = on;
  });
}
$<HTMLInputElement>("#opt-edges").onchange = () => { applyEdges(); applySelection(); };
$<HTMLInputElement>("#opt-grid").onchange = updateGrid;

// ---------- do khoang cach ----------
let measuring = false;
let pts: THREE.Vector3[] = [];
const ray = new THREE.Raycaster();
function clearMeasure() { overlay.clear(); pts = []; $("#measure-out").textContent = ""; }
function toggleMeasure() {
  measuring = !measuring;
  $("#btn-measure").classList.toggle("on", measuring);
  if (!measuring) clearMeasure(); else $("#measure-out").textContent = "Bấm 2 điểm trên mô hình để đo (Esc: thoát)";
}
$("#btn-measure").onclick = toggleMeasure;

function pick(ev: PointerEvent) {
  const r = canvas.getBoundingClientRect();
  ray.setFromCamera(new THREE.Vector2(((ev.clientX - r.left) / r.width) * 2 - 1, -((ev.clientY - r.top) / r.height) * 2 + 1), camera);
  const hits = ray.intersectObject(root, true).filter((h) => {
    if (!(h.object as THREE.Mesh).isMesh || h.object.userData.edges) return false;
    let o: THREE.Object3D | null = h.object;
    while (o) { if (!o.visible) return false; o = o.parent; }
    const pp = partOf(h.object);
    return !clipOn || !pp || !isClipped(pp) || clipPlane.distanceToPoint(h.point) >= 0;
  });
  return hits[0];
}

let downAt = { x: 0, y: 0 };
canvas.addEventListener("pointerdown", (e) => (downAt = { x: e.clientX, y: e.clientY }));
canvas.addEventListener("pointerup", (e) => {
  if (Math.hypot(e.clientX - downAt.x, e.clientY - downAt.y) > 4) return; // keo xoay, khong phai bam
  const h = pick(e);
  if (!h) { if (!measuring && selected.size) { selected.clear(); applySelection(); } return; }
  if (!measuring) {
    const p = parts.find((q) => { let o: THREE.Object3D | null = h.object; while (o) { if (o === q.node) return true; o = o.parent; } return false; });
    if (p) { const sub = p.li?.closest<HTMLElement>("ul.sub"); if (sub) sub.hidden = false; flash(p); toggleSelect(p, e.ctrlKey || e.metaKey || e.shiftKey); p.li?.scrollIntoView({ block: "nearest" }); }
    return;
  }
  if (pts.length === 2) clearMeasure();
  pts.push(h.point.clone());
  const s = modelBox.getSize(new THREE.Vector3()).length() * 0.006;
  const dot = new THREE.Mesh(new THREE.SphereGeometry(s, 16, 12), new THREE.MeshBasicMaterial({ color: 0xffcc33, depthTest: false }));
  dot.position.copy(h.point); dot.renderOrder = 10;
  overlay.add(dot);
  if (pts.length === 2) {
    const line = new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts), new THREE.LineBasicMaterial({ color: 0xffcc33, depthTest: false }));
    line.renderOrder = 10;
    overlay.add(line);
    const d = pts[1].clone().sub(pts[0]).multiplyScalar(unitScale);
    $("#measure-out").textContent = `Khoảng cách ${d.length().toFixed(2)} mm  (ΔX ${Math.abs(d.x).toFixed(2)} · ΔY ${Math.abs(d.z).toFixed(2)} · ΔZ ${Math.abs(d.y).toFixed(2)})`;
  } else $("#measure-out").textContent = "Chọn điểm thứ 2…";
});
addEventListener("keydown", (e) => {
  if ((e.target as HTMLElement).tagName === "INPUT") return;
  if (e.key === "Escape" && measuring) toggleMeasure();
  if (e.key === "m" || e.key === "M") toggleMeasure();
  if (e.key === "f" || e.key === "F") fitView();
});
$("#btn-fit").onclick = fitView;

// ---------- danh muc san pham ----------
let products: Product[] = [];
async function loadManifest() {
  products = (await (await fetch("/api/manifest")).json() as Product[]).sort((a, b) => b.updated - a.updated);
  renderProducts();
}
function renderProducts() {
  const q = $<HTMLInputElement>("#search").value.toLowerCase();
  const ul = $("#products");
  ul.innerHTML = "";
  for (const p of products.filter((p) => !q || (p.id + p.title).toLowerCase().includes(q))) {
    const li = document.createElement("li");
    li.className = p.id === currentProduct?.id ? "on" : "";
    li.innerHTML = `<div class="t">${p.id}</div><div class="s"><span class="badge ${p.current ? "rel" : "draft"}">${p.current ?? "nháp"}</span>${p.current && p.scenes.some((s) => s.kind === "nhap") ? ` <span class="badge draft">nháp</span>` : ""} ${p.firmware ? ` <span class="badge rel" title="Firmware: ${p.firmware.text.replace(/"/g, "&quot;")}">FW</span>` : ""} ${p.scenes.length} cảnh · ${ago(p.updated)}</div>`;
    li.onclick = () => selectProduct(p);
    ul.append(li);
  }
}
$<HTMLInputElement>("#search").oninput = renderProducts;
function ago(t: number) {
  const d = (Date.now() / 1000 - t) / 86400;
  if (d < 1) return "hôm nay";
  if (d < 2) return "hôm qua";
  if (d < 31) return `${Math.floor(d)} ngày trước`;
  return new Date(t * 1000).toLocaleDateString("vi-VN");
}

const KIND_ORDER = { nhap: 0, "lap-rap": 1, "phat-hanh": 2 };
function selectProduct(p: Product, scenePath?: string) {
  currentProduct = p;
  // nut lab chi co o san pham co mo phong (hien chi xe trinh sat)
  document.getElementById("btn-lab")!.style.display = p.id === "xe-tang-trinh-sat" ? "" : "none";
  document.getElementById("btn-nhen")!.style.display = p.id === "robot-nhen" ? "" : "none";
  renderProducts();
  const sel = $<HTMLSelectElement>("#scene");
  const scenes = [...p.scenes].sort((a, b) => KIND_ORDER[a.kind] - KIND_ORDER[b.kind]);
  sel.innerHTML = scenes.map((s) => `<option value="${s.path}">${s.label}</option>`).join("");
  const pick = scenes.find((s) => s.path === scenePath) ?? scenes[0];
  if (pick) { sel.value = pick.path; explodeEl.value = "0"; loadScene(pick); }
  else { root.clear(); parts = []; buildPartList(); statusEl.textContent = "Không có file .forma"; }
}
$<HTMLSelectElement>("#scene").onchange = (e) => {
  const sc = currentProduct?.scenes.find((s) => s.path === (e.target as HTMLSelectElement).value);
  if (sc) loadScene(sc);
};

// ---------- thong tin san pham ----------
const dlg = $<HTMLDialogElement>("#info");
function fixLinks(html: string, mdPath: string) {
  const dir = mdPath.split("/").slice(0, -1).join("/");
  return html.replace(/(src|href)="(?!https?:|\/|#|mailto:)([^"]+)"/g, (_m, a, u) => `${a}="/repo/${dir}/${u}"`);
}
async function md(path: string) { return fixLinks(await marked.parse(await (await fetch(`/repo/${path}`)).text()), path); }
function gallery(imgs: FileRef[]) {
  return `<div class="gallery">${imgs.map((i) => `<figure><a href="/repo/${i.path}" target="_blank"><img loading="lazy" src="/repo/${i.path}"/></a><figcaption>${i.label}</figcaption></figure>`).join("")}</div>`;
}
function downloads(files: FileRef[]) {
  return `<div class="dl">${files.map((f) => `<a href="/repo/${f.path}?tai=1">${f.label}</a>`).join("") || "<i>Không có</i>"}</div>`;
}
async function openInfo() {
  const p = currentProduct;
  if (!p) return;
  const tabs: [string, () => Promise<string> | string][] = [];
  if (p.firmware) {
    const fw = p.firmware;
    tabs.push(["Firmware", async () => `<h3>Firmware</h3>${await marked.parse(fw.text)}${fw.url ? `<p><a href="${fw.url}" target="_blank">Mở repo firmware ↗</a></p>` : ""}`]);
  }
  if (p.readme) tabs.push(["README", () => md(p.readme!)]);
  if (p.changelog) tabs.push(["CHANGELOG", () => md(p.changelog!)]);
  if (p.draftImages.length || p.draftDownloads.length)
    tabs.push(["Nháp (work/)", () => `<h3>Ảnh</h3>${gallery(p.draftImages)}<h3>File in</h3>${downloads(p.draftDownloads)}`]);
  for (const r of p.releases)
    tabs.push([r.version, async () => `${r.readme ? await md(r.readme) : ""}<h3>Ảnh</h3>${gallery(r.images)}<h3>Tải về</h3>${downloads(r.downloads)}`]);
  const nav = $("#info-tabs"), body = $("#info-body");
  nav.innerHTML = "";
  const show = async (i: number) => {
    [...nav.children].forEach((b, j) => b.classList.toggle("on", i === j));
    body.innerHTML = "Đang tải…";
    body.innerHTML = await tabs[i][1]();
  };
  tabs.forEach(([name], i) => { const b = document.createElement("button"); b.textContent = name; b.onclick = () => show(i); nav.append(b); });
  dlg.showModal();
  if (tabs.length) show(0);
}
$("#btn-info").onclick = openInfo;
// ---------- xuat file in (chon chi tiet + loai file) ----------
interface PrintFile { path: string; size: number }
const exDlg = $<HTMLDialogElement>("#export");
let exFiles: PrintFile[] = [];
let exDir = "";
const exType = () => (document.querySelector('input[name="ex-type"]:checked') as HTMLInputElement).value;
/** Doan ten tieng Anh tu ten file (kep_doi_khop_gai_tay -> thu duoi "tay" -> "Arm"). */
function fileLabel(stem: string) {
  const pid = currentProduct?.id ?? "";
  const parts = stem.split("_");
  for (let i = 0; i < parts.length; i++) {
    const k = parts.slice(i).join("_");
    const n = englishName(pid, k);
    if (n !== k) return n;
  }
  return stem;
}
function renderExport() {
  const t = exType();
  const list = exFiles.filter((f) => f.path.toLowerCase().endsWith(`.${t}`));
  const ul = $("#ex-list");
  ul.innerHTML = list.length ? "" : `<li class="mute">Không có file .${t} cho cảnh này</li>`;
  for (const f of list) {
    const stem = f.path.split("/").pop()!.replace(/\.[^.]+$/, "");
    const li = document.createElement("li");
    li.innerHTML = `<label><input type="checkbox" checked value="${f.path}"/><img class="th" alt=""/> <span class="nm">${fileLabel(stem)} <small>${f.path} · ${(f.size / 1024).toFixed(0)} KB</small></span></label>`;
    ul.append(li);
    const url = `/repo/${exDir}/${f.path}`;
    const img = li.querySelector<HTMLImageElement>("img.th")!;
    thumbnail(url, 160).then((d) => (img.src = d)).catch(() => img.classList.add("none"));
    li.onmouseenter = () => showPreview(url, fileLabel(stem));
  }
  ul.querySelectorAll("input").forEach((c) => (c.onchange = exSum));
  const first = list[0];
  if (first) showPreview(`/repo/${exDir}/${first.path}`, fileLabel(first.path.split("/").pop()!.replace(/\.[^.]+$/, "")));
  else { $<HTMLImageElement>("#ex-big").removeAttribute("src"); $("#ex-cap").textContent = ""; }
  exSum();
}
let previewTok = 0;
function showPreview(url: string, label: string) {
  const tok = ++previewTok;
  $("#ex-cap").textContent = label;
  thumbnail(url, 520).then((d) => { if (tok === previewTok) $<HTMLImageElement>("#ex-big").src = d; }).catch(() => {});
}
function exChecked() { return [...document.querySelectorAll<HTMLInputElement>("#ex-list input:checked")].map((c) => c.value); }
function exSum() {
  const n = exChecked().length;
  $("#ex-sum").textContent = `Đã chọn ${n} file`;
  $<HTMLButtonElement>("#ex-go").disabled = n === 0;
  $("#ex-go").textContent = n === 1 ? `⬇ Tải file .${exType()}` : "⬇ Tải zip";
}
$("#btn-export").onclick = async () => {
  if (!currentScene) return;
  const j = await (await fetch(`/api/print-files?path=${encodeURIComponent(currentScene.path)}`)).json();
  exFiles = j.files;
  exDir = j.dir ?? "";
  $("#ex-dir").textContent = j.dir ? `Thư mục: ${j.dir}` : "Cảnh này chưa có thư mục file in";
  // mac dinh chon loai file co san
  if (!exFiles.some((f) => f.path.endsWith(".stl")) && exFiles.some((f) => f.path.endsWith(".3mf")))
    (document.querySelector('input[name="ex-type"][value="3mf"]') as HTMLInputElement).checked = true;
  renderExport();
  exDlg.showModal();
};
document.querySelectorAll<HTMLInputElement>('input[name="ex-type"]').forEach((r) => (r.onchange = renderExport));
const exSet = (v: boolean) => { document.querySelectorAll<HTMLInputElement>("#ex-list input").forEach((c) => (c.checked = v)); exSum(); };
$("#ex-all").onclick = () => exSet(true);
$("#ex-none").onclick = () => exSet(false);
$("#ex-go").onclick = () => {
  if (!currentScene) return;
  const a = document.createElement("a");
  a.href = `/api/zip?type=${exType()}&path=${encodeURIComponent(currentScene.path)}&files=${encodeURIComponent(exChecked().join(","))}`;
  a.click();
  exDlg.close();
};
$("#btn-print").onclick = async () => {
  if (!currentScene) return;
  const r = await fetch(`/api/open-print?path=${encodeURIComponent(currentScene.path)}`, { method: "POST" });
  const j = await r.json().catch(() => ({}));
  statusEl.textContent = r.ok ? `Đã mở thư mục: ${j.dir}` : "Chưa có thư mục file in cho cảnh này";
};

// ---------- tu tai lai khi .forma doi ----------
if (import.meta.hot) {
  import.meta.hot.on("forma:changed", (d: { path: string; ok: boolean; log: string }) => {
    if (d.path === currentScene?.path) {
      if (d.ok) loadScene(currentScene, true);
      else statusEl.innerHTML = `<span class="err">Lỗi xuất sau khi sửa:\n${d.log.slice(0, 400)}</span>`;
    }
    loadManifest();
  });
  import.meta.hot.on("repo:changed", () => loadManifest());
}

// ---------- khoi dong ----------
await loadManifest();
{
  const [pid, sp] = decodeURIComponent(location.hash.slice(1)).split("|");
  const p = products.find((x) => x.id === pid) ?? products[0];
  if (p) selectProduct(p, sp);
}
resize();
