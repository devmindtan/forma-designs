// Trang kho chi tiết in thừa: đọc/ghi kho/linh-kien-thua.json qua /api/kho.
type Banh = { z?: number; m?: number; day?: number; rang_con?: number; ghi?: string };
type Item = { id: string; loai: string; ten: string; nguon: string; so_luong: number; banh?: Banh[];
  lo?: string; dai?: number | null; an_khop?: string; stl?: string; ghi?: string };
type Kho = { ghi_chu?: string; items: Item[] };

const $ = <T extends HTMLElement>(id: string) => document.getElementById(id) as T;
let kho: Kho = { items: [] };

const esc = (s: unknown) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]!);
const banhTxt = (b: Banh) => [b.z != null ? `${b.z} răng` : "", b.m != null ? `m${b.m}` : "", b.day != null ? `dày ${b.day}` : "",
  b.rang_con != null ? `còn ${b.rang_con} răng` : ""].filter(Boolean).join(" · ");

async function save() {
  const r = await fetch("/api/kho", { method: "POST", body: JSON.stringify(kho) });
  $("status").textContent = r.ok ? "Đã lưu" : "Lỗi lưu";
  setTimeout(() => ($("status").textContent = ""), 1500);
}

function render() {
  const q = $<HTMLInputElement>("q").value.trim().toLowerCase();
  const loai = $<HTMLSelectElement>("loai").value;
  const con = $<HTMLInputElement>("con").checked;
  const rows = kho.items.filter((it) => (!loai || it.loai === loai) && (!con || it.so_luong > 0)
    && (!q || JSON.stringify(it).toLowerCase().replace(/"m":/g, "m").includes(q.replace(/\s+/g, ""))
      || JSON.stringify(it).toLowerCase().includes(q)));
  $("rows").innerHTML = rows.map((it) => `<tr class="${it.so_luong > 0 ? "" : "zero"}">
    <td><b>${esc(it.ten)}</b><div class="muted">${esc(it.loai)}${it.ghi ? " — " + esc(it.ghi) : ""}</div>
      ${it.stl ? `<div><a href="/repo/${encodeURI(it.stl)}?tai" style="color:#4da3ff">⬇ STL</a></div>` : ""}</td>
    <td>${(it.banh ?? []).map((b) => `<div><span class="tag">${esc(banhTxt(b))}</span><span class="muted">${esc(b.ghi)}</span></div>`).join("")}</td>
    <td>${esc(it.lo)}${it.dai ? `<div class="muted">dài ${it.dai}</div>` : ""}</td>
    <td class="muted">${esc(it.an_khop)}</td>
    <td class="muted">${esc(it.nguon)}</td>
    <td><div class="qty"><button data-d="-1" data-id="${esc(it.id)}">−</button><b>${it.so_luong}</b><button data-d="1" data-id="${esc(it.id)}">+</button></div></td>
  </tr>`).join("") || `<tr><td colspan="6" class="muted">Không có chi tiết nào khớp.</td></tr>`;
}

function parseBanh(s: string): Banh[] {
  return s.split(";").map((p) => p.trim()).filter(Boolean).map((p) => {
    const z = p.match(/^(\d+)/), m = p.match(/m\s*([\d.]+)/i), d = p.match(/d\s*([\d.]+)/i);
    return { z: z ? +z[1] : undefined, m: m ? +m[1] : undefined, day: d ? +d[1] : undefined };
  });
}

async function load() {
  kho = await (await fetch("/api/kho")).json();
  const loais = [...new Set(kho.items.map((i) => i.loai))].sort();
  $("loai").innerHTML = `<option value="">Mọi loại</option>` + loais.map((l) => `<option>${esc(l)}</option>`).join("");
  render();
}

$("rows").addEventListener("click", (e) => {
  const b = (e.target as HTMLElement).closest("button[data-id]") as HTMLButtonElement | null;
  if (!b) return;
  const it = kho.items.find((i) => i.id === b.dataset.id);
  if (!it) return;
  it.so_luong = Math.max(0, it.so_luong + Number(b.dataset.d));
  render(); save();
});
for (const id of ["q", "loai", "con"]) $(id).addEventListener("input", render);
$("f-add").addEventListener("click", () => {
  const v = (id: string) => $<HTMLInputElement>(id).value.trim();
  if (!v("f-ten")) return alert("Nhập tên");
  kho.items.push({ id: `${Date.now()}`, ten: v("f-ten"), loai: v("f-loai") || "khac", banh: parseBanh(v("f-banh")), lo: v("f-lo"),
    an_khop: v("f-ak"), nguon: v("f-nguon"), stl: v("f-stl") || undefined, so_luong: Number(v("f-sl")) || 0, ghi: v("f-ghi") });
  save().then(load);
});
load();
