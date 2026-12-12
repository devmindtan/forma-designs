// Ten tieng Anh de doc cho tung chi tiet (ten goc trong .forma giu nguyen, hien nho ben canh).
// Khoa: ten goc; ten co duoi so duoc tra theo tien to (vd pm12 -> "pm").
const COMMON: Record<string, string> = {
  // chung
  kep: "Clamp", chot: "Hinge pin", gia: "Bracket", gia_b: "Bracket (variant B)", tay: "Arm", tay_b: "Arm (variant B)",
  moc: "Hook", moc_tron: "Round hook", num: "Knob", body: "Box body", lid: "Lid", vit: "Screw", dai_oc: "Nut",
  de: "Base plate", nap: "Lid", hop: "Aluminium Pi case (reference)", h: "Aluminium Pi case (reference)",
  // ke-camera-ban
  ong: "Outer tube", thanh: "Inner sliding bar", dau: "Tilt head", de_cam: "Camera plate", num6: "M6 lock knob",
  dem: "Clamp pad", ban: "Desk (reference)", bulong: "M8 bolt (bought)",
  // ke-ban-nghieng
  ray_giua: "Center rail", ray_trai: "Left rail", ray_phai: "Right rail", giang_trai: "Left cross brace",
  giang_phai: "Right cross brace", go_trai: "Left lip", go_phai: "Right lip",
  manh_truoc_trai: "Front left piece", manh_truoc_phai: "Front right piece",
  manh_sau_trai: "Rear left piece", manh_sau_phai: "Rear right piece",
  chan_chong_trai: "Left kickstand", chan_chong_phai: "Right kickstand", chan_chong_giua: "Center kickstand",
  // yoyo-looping
  nua_a: "Half A", nua_b: "Half B", vong_bi: "Ball bearing (bought)", day: "String",
  // moc-treo-gio-meo
  plate: "Back plate", hook: "Hook", ears_in: "Inner ears", eyes: "Eyes", nose: "Nose", cheeks: "Cheeks", shine: "Eye shine",
  // xe-tang-trinh-sat
  mat_xich: "Track link", banh_sao: "Drive sprocket", banh_dan: "Idler wheel", banh_do: "Road wheel",
  khung: "Hull", mat_tren: "Top deck", thap: "Turret",
  esp: "ESP32-C3 mini (reference)", l298: "L298N driver (reference)", pin: "2×18650 battery (reference)",
  mo: "TT motor (reference)", th: "Turret",
  pm: "Right track link", tm: "Left track link", pw: "Right wheel", tw: "Left wheel",
};

// Ten trung nhau nhung khac nghia theo san pham.
const PER_PRODUCT: Record<string, Record<string, string>> = {
  "ke-camera-ban": { k: "Clamp", o: "Outer tube", t: "Inner sliding bar", d: "Tilt head", p: "Camera plate",
    m: "Clamp pad", n: "M8 knob", n6: "M6 lock knob", vit: "M6 bolt (bought)" },
  "vo-pi4-nhom": { n: "Lid (lifted)", x: "Section" },
  "xe-tang-trinh-sat": { esp: "ESP32-CAM (reference)", k: "Hull", n: "Top deck", mo1: "Right TT motor (reference)", mo2: "Left TT motor (reference)",
    tr: "Steel axle Ø3", na: "Right axle cap", nb: "Left axle cap", ns1: "Right sprocket cap", ns2: "Left sprocket cap",
    v1_: "Right motor screw M3×29", v2_: "Left motor screw M3×29" },
  "gia-remote": { gia: "Remote holder" },
  "moc-treo-ao": { moc: "Coat hook" },
  "moc-dan-tuong": { moc: "Adhesive wall hook" },
};

export function englishName(product: string, raw: string): string {
  const pp = PER_PRODUCT[product] ?? {};
  const base = raw.replace(/\d+$/, "");
  const num = raw.slice(base.length);
  const hit = pp[raw] ?? COMMON[raw] ?? pp[base] ?? COMMON[base];
  if (!hit) return raw;
  return num && !(pp[raw] ?? COMMON[raw]) ? `${hit} ${Number(num) + 1}` : hit;
}
export function groupName(product: string, prefix: string): string {
  const pp = PER_PRODUCT[product] ?? {};
  const n = pp[prefix] ?? COMMON[prefix];
  return n ? `${n}s` : `${prefix}*`;
}
