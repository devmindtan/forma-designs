// Trang kho chi tiết in thừa: đọc/ghi kho/linh-kien-thua.json (/api/kho), ảnh lưu kho/anh/ (/api/kho-anh).
type Banh = { z?: number; m?: number; day?: number; rang_con?: number; ghi?: string };
type Item = { id: string; loai: string; ten: string; nguon: string; so_luong: number; banh?: Banh[]; lo?: string;
  dai?: number | null; an_khop?: string; stl?: string; ghi?: string; anh?: string };
type Kho = { ghi_chu?: string; items: Item[] };

const $ = <T extends HTMLElement = HTMLElement>(id: string) => document.getElementById(id) as T;
const inp = (id: string) => $<HTMLInputElement>(id);
let kho: Kho = { items: [] };
let editing: Item | null = null;

const esc = (s: unknown) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]!);
const banhTxt = (b: Banh) => [b.z != null ? `${b.z} răng` : "", b.m != null ? `m${b.m}` : "", b.day != null ? `dày ${b.day}` : "",
  b.rang_con != null ? `còn ${b.rang_con} răng` : ""].filter(Boolean).join(" · ");
const banhStr = (bs?: Banh[]) => (bs ?? []).map((b) => [b.z ?? "", b.m != null ? `m${b.m}` : "", b.day != null ? `d${b.day}` : ""].join(" ").trim()).join("; ");

let tSave: number | undefined;
function flash(msg: string) {
  const s = $("status"); s.textContent = msg; s.style.display = "block";
  clearTimeout(tSave); tSave = window.setTimeout(() => (s.style.display = "none"), 1400);
}
async function save() {
  const r = await fetch("/api/kho", { method: "POST", body: JSON.stringify(kho) });
  flash(r.ok ? "Đã lưu" : "Lỗi lưu");
}
let tDeb: number | undefined;
const saveSoon = () => { clearTimeout(tDeb); tDeb = window.setTimeout(save, 500); };

function render() {
  const q = inp("q").value.trim().toLowerCase();
  const loai = $<HTMLSelectElement>("loai").value;
  const con = inp("con").checked;
  const items = kho.items.filter((it) => (!loai || it.loai === loai) && (!con || it.so_luong > 0)
    && (!q || JSON.stringify(it).toLowerCase().includes(q) || banhStr(it.banh).toLowerCase().includes(q)));
  const tong = kho.items.reduce((a, i) => a + (i.so_luong || 0), 0);
  $("sum").textContent = `${kho.items.length} loại · ${tong} cái`;
  $("grid").innerHTML = items.map((it) => `
    <div class="card ${it.so_luong > 0 ? "" : "zero"}" data-id="${esc(it.id)}">
      <div class="ph">${it.anh ? `<img src="/repo/${encodeURI(it.anh)}" alt="">` : "chưa có ảnh"}
        <label>📷 ${it.anh ? "Đổi ảnh" : "Thêm ảnh"}<input type="file" accept="image/*" data-act="anh"></label></div>
      <div class="body">
        <div><div class="t">${esc(it.ten)}</div><div class="src">${esc(it.loai)} · ${esc(it.nguon)}</div></div>
        ${(it.banh ?? []).length ? `<div class="tags">${(it.banh ?? []).map((b) => `<span title="${esc(b.ghi)}">${esc(banhTxt(b))}</span>`).join("")}</div>` : ""}
        ${it.lo ? `<div class="kv"><b>Lỗ:</b> ${esc(it.lo)}${it.dai ? ` · dài ${it.dai}` : ""}</div>` : ""}
        ${it.an_khop ? `<div class="kv"><b>Ăn khớp:</b> ${esc(it.an_khop)}</div>` : ""}
        ${it.ghi ? `<div class="note">${esc(it.ghi)}</div>` : ""}
      </div>
      <div class="foot">
        <div class="qty"><button data-act="-">−</button><input type="number" min="0" value="${it.so_luong}" data-act="sl"><button data-act="+">+</button></div>
        <span class="sp"></span>
        ${it.stl ? `<a href="/repo/${encodeURI(it.stl)}?tai">⬇ STL</a>` : ""}
        <button data-act="sua">✏️ Sửa</button>
      </div>
    </div>`).join("") || `<div class="empty">Không có chi tiết nào khớp.</div>`;
}

function parseBanh(s: string): Banh[] {
  return s.split(";").map((p) => p.trim()).filter(Boolean).map((p) => {
    const z = p.match(/^(\d+)/), m = p.match(/m\s*([\d.]+)/i), d = p.match(/d\s*([\d.]+)/i);
    return { z: z ? +z[1] : undefined, m: m ? +m[1] : undefined, day: d ? +d[1] : undefined };
  });
}
async function upAnh(id: string, f: File): Promise<string | undefined> {
  const ext = (f.name.split(".").pop() || "jpg").toLowerCase();
  const r = await fetch(`/api/kho-anh?id=${encodeURIComponent(id)}&ext=${ext}`, { method: "POST", body: f });
  return r.ok ? (await r.json()).path : undefined;
}

function openDlg(it: Item | null) {
  editing = it;
  $("dlg-t").textContent = it ? "Sửa chi tiết" : "Thêm chi tiết";
  inp("f-ten").value = it?.ten ?? ""; inp("f-loai").value = it?.loai ?? "banh-rang"; inp("f-sl").value = String(it?.so_luong ?? 1);
  inp("f-banh").value = banhStr(it?.banh); inp("f-lo").value = it?.lo ?? ""; inp("f-ak").value = it?.an_khop ?? "";
  inp("f-nguon").value = it?.nguon ?? ""; inp("f-stl").value = it?.stl ?? ""; inp("f-anh").value = "";
  $<HTMLTextAreaElement>("f-ghi").value = it?.ghi ?? "";
  $("f-del").style.display = it ? "" : "none";
  $<HTMLDialogElement>("dlg").showModal();
}

async function load() {
  kho = await (await fetch("/api/kho")).json();
  const loais = [...new Set(kho.items.map((i) => i.loai))].sort();
  const cur = $<HTMLSelectElement>("loai").value;
  $("loai").innerHTML = `<option value="">Mọi loại</option>` + loais.map((l) => `<option ${l === cur ? "selected" : ""}>${esc(l)}</option>`).join("");
  $("loais").innerHTML = loais.map((l) => `<option value="${esc(l)}">`).join("");
  render();
}

const itemOf = (el: Element) => kho.items.find((i) => i.id === (el.closest(".card") as HTMLElement)?.dataset.id);
$("grid").addEventListener("click", (e) => {
  const b = (e.target as HTMLElement).closest("button[data-act]") as HTMLButtonElement | null;
  if (!b) return;
  const it = itemOf(b); if (!it) return;
  if (b.dataset.act === "sua") return openDlg(it);
  it.so_luong = Math.max(0, (it.so_luong || 0) + (b.dataset.act === "+" ? 1 : -1));
  (b.parentElement!.querySelector("input") as HTMLInputElement).value = String(it.so_luong);
  b.closest(".card")!.classList.toggle("zero", it.so_luong === 0);
  saveSoon();
});
$("grid").addEventListener("change", async (e) => {
  const t = e.target as HTMLInputElement;
  const it = itemOf(t); if (!it) return;
  if (t.dataset.act === "sl") {
    it.so_luong = Math.max(0, Math.round(Number(t.value) || 0)); t.value = String(it.so_luong);
    t.closest(".card")!.classList.toggle("zero", it.so_luong === 0); saveSoon();
  } else if (t.dataset.act === "anh" && t.files?.[0]) {
    const p = await upAnh(it.id, t.files[0]); if (p) { it.anh = p; await save(); render(); }
  }
});
$("grid").addEventListener("keydown", (e) => { if ((e.target as HTMLElement).dataset.act === "sl" && e.key === "Enter") (e.target as HTMLInputElement).blur(); });
for (const id of ["q", "loai", "con"]) $(id).addEventListener("input", render);
$("btn-add").addEventListener("click", () => openDlg(null));
$("f-huy").addEventListener("click", () => $<HTMLDialogElement>("dlg").close());
$("f-del").addEventListener("click", async () => {
  if (!editing || !confirm(`Xoá "${editing.ten}" khỏi kho?`)) return;
  kho.items = kho.items.filter((i) => i !== editing); await save(); $<HTMLDialogElement>("dlg").close(); load();
});
$("f-luu").addEventListener("click", async () => {
  const v = (id: string) => inp(id).value.trim();
  if (!v("f-ten")) return alert("Nhập tên");
  const it: Item = editing ?? { id: `ct-${Date.now()}`, ten: "", loai: "", nguon: "", so_luong: 0 };
  Object.assign(it, { ten: v("f-ten"), loai: v("f-loai") || "khac", so_luong: Math.max(0, Number(v("f-sl")) || 0),
    banh: parseBanh(v("f-banh")), lo: v("f-lo"), an_khop: v("f-ak"), nguon: v("f-nguon"), stl: v("f-stl") || undefined,
    ghi: $<HTMLTextAreaElement>("f-ghi").value.trim() });
  const f = inp("f-anh").files?.[0];
  if (f) it.anh = (await upAnh(it.id, f)) ?? it.anh;
  if (!editing) kho.items.push(it);
  await save(); $<HTMLDialogElement>("dlg").close(); load();
});
load();
