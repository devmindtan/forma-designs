# CHANGELOG — kep-ghe-gap

## [Chưa phát hành]

_(trống)_

## [4.0.0] — 2026-12-10 — doi-khop-gai theo khoảng cách thực tế (không lắp lẫn v3)

Người dùng đo: mép ống ghế trong cách tường **40 mm**, ghế ngoài **115 mm** (tâm 49 / 124, cách 75; v3: 13.25 / 109.25).
Ngàm C dời ra, đỡ bằng cột liền đế (khoét cửa sổ 20 × 20); bản lề (47.75, 36.2), kệ đỡ và móc J dời theo; tay ngắn đi 21 mm.
Chịu 100 N: kệ ~209 N, chốt ~109 N, gốc kệ ~8 MPa; mô-men bật VHB +14 %. Bản trước: `archive/v3.3_truoc-doi-khoang-cach.forma`.

## [3.0.0] — 2026-12-09 — doi-khop-gai làm lại (không lắp lẫn v2)

`doi-khop-gai`: ghế trong ngàm C (Ø18.5, càng 2.5) đẩy ngang, ghế ngoài móc J (Ø19) thả từ trên; bản lề M3 phía trên ngàm 1, tay nằm trên kệ đỡ liền giá; tâm 2 ống 96; dán VHB đế 66 × 25. Biến thể khác không đổi.

Phản hồi v2.0.0 (người dùng): ngàm C càng 1.9 có dấu hiệu lỏng; muốn tay dài thêm 1 cm.

Quá trình (mới nhất ở trên):
- `doi-khop-gai` (người dùng: dán, không khoan): bỏ 2 lỗ vít tường, gắn bằng VHB; đế rút 84 → **66 mm** (y −22..44, vừa ngàm C + tai bản lề).
- `doi-khop-gai` **nháp v4** (2026-12-09, người dùng: ghế trong bị kẹt với 2 móc J; "ghế trong ngàm cũ, ghế ngoài J"):
  ngàm 1 = **ngàm C** (Ø18.5, càng 2.5, đẩy ngang) — đường đẩy ngang trống tới chân móc 2; ngàm 2 = **móc J** (Ø19, thả từ trên).
  Bản lề + tay dời **lên trên** ngàm 1 (trục (12, 36.2), M3 + nylock), tay nằm trên kệ đỡ liền giá (dày 17 ở gốc),
  chân tay thả xuống làm thành sau móc J. Chịu 100 N kéo xuống: tay 9.0 MPa, kệ 9.2 MPa, chốt 166 N. 2 vít tường (y 47, −26).
  Tay gập lên dọc tường, giữ bằng ma sát nylock. Bản 2 móc J: `archive/v3.2_hai-moc-j.forma`.

- `doi-khop-gai` hoàn thiện (2026-12-09): miệng 2 móc vát loe 1.5 × 45°; lấp khe giữa mép móc 1 và tai bản lề;
  **cột chặn gập**: tay gập tới 93° tựa vào cột, tự đứng (không che đường thả ống 1). Bản trước: `archive/v3.1_moc-j_truoc-hoan-thien.forma`.
- `doi-khop-gai` (2026-12-09, người dùng có sẵn ốc): lỗ trục bản lề Ø5.4 → **Ø3.3** cho vít M3×25 + tán như bản cũ.
- `doi-khop-gai` nháp v3.1 (2026-12-09, người dùng: ghế nặng, tay phải chịu kéo xuống): thân tay 6 → **12 mm** (σ 7.6 MPa ở 100 N);
  gờ chặn kéo dài tới x 64 + **thanh chống tam giác** liền giá (khoét lòng); tấm đế dài 44 → 96 với **2 lỗ vít bắt tường** Ø4 đầu bằng
  (y +16, −68) — VHB không chịu tải treo lâu dài. Gờ chặn hạ 0.6 mm đoạn sát trục → tay chỉ tì đoạn x 54–64 (lực chốt ~200 N thay vì tới ~1080 N). Bản trước: `archive/v3.0_moc-j_tay-6.forma`.
- `doi-khop-gai` **nháp v3** (2026-12-09, người dùng chọn): bỏ ngàm chữ C (giữ bằng lực uốn → lỏng dần) → **cả 2 ngàm là móc chữ J mở lên**,
  lòng Ø19, mép móc cao 6 trên tâm ống, dày 4–5 (σ ~9 MPa ở 100 N). Thả ống từ trên xuống, nhấc lên là ra; đổ ra phải nâng ghế ~15 mm.
  Bản lề dời ra trước ngàm 1, **trục ngang tâm ống** (34, 0): lực ghế 2 kéo ra ép tay xuống gờ chặn; tay gập lên dọc tường không che ngàm 1.
  Trục: bu-long M5×30 + nylock. Tâm 2 ống 96. Bản ngàm C lưu `archive/v2.1_khop-gai_ngam-c-2.5.forma`. File in nháp: `work/doi-khop-gai/in/{stl,3mf,step}/`.

- `doi-khop-gai` (nháp, 2026-12-09; người dùng: ngàm có dấu hiệu lỏng, tay dài thêm 1 cm):
  càng ngàm (cả giá lẫn tay) 1.9 → **2.3 mm** (ε 1.92 % < 2 %, lực rút ~77 → **~145 N**);
  tâm 2 ống 86 → **96 mm**. Lỗ trục tay cắt segs 64 (48 lỗi non-manifold). Bản cũ: `archive/v2.0.0_khop-gai_cang-1.9.forma`.
  Vòng 2 (người dùng): lỗ ngàm Ø18.3 → **Ø18.5** (khe 0.25/phía), càng 2.3 → **2.5 mm** (ε 2.03 %, lực rút ~177 N). `gen_profile.py` nhận tham số `t` và khe.
  Kiểm tra: lint mở/gập 45°/90° không chạm; xoay xuống 3° chạm gờ chặn (đúng).

Phản hồi in thử: _(chưa có)_

## [2.0.0] — 2026-12-06 — ống Ø18, 4 biến thể

**Đổi** (2026-12-05) — không lắp lẫn v1
- `doi-ban-le`: thay vít khóa bằng **lẫy khóa in liền** trên giá (dầm 12.5×1.2, ε 1.6%, cột Ø4.4 cắm vào tay; nhấc đầu lẫy để gập, mở lại tự "tách"). Vật tư chỉ còn 1 vít M3×25 làm trục.
- `doi-ban-le`: theo người dùng, quay về bản lề gập LÊN (trục 9.3,22) + **gờ chặn bên dưới** tay, không khóa. Gờ chặn làm liền với đĩa tai (viền tròn) thay vì khối vuông. Bo vát thống nhất: mép trên/dưới vát 0.8, góc đứng R1.5, góc trong R3, đầu tấm R2. Trục bản lề dời ra x10.3 để tai không bị cắt phẳng sát tường; viền tai + đế liền một khối, vát đều mặt sau và hai bên. Biến thể mới `doi-khop-gai`: chốt Ø6 in liền giữa hai tai, khớp tay hở miệng 5.7 ép ngang vào chốt (ε 2%). `doi-ban-le` giữ hình học cũ (đã in thử), thêm chi tiết `chot` thay vít M3: trụ Ø5 mũ Ø9, đầu dưới xẻ rãnh có gai Ø5.8 bung giữ dưới tai (ε 0.54%); lỗ trục tai + khớp tay nới Ø3.3 → Ø5.4 cho chốt to chịu lực ngang (không lắp lẫn bản đã in: khoan lỗ cũ lên Ø5.4 thì dùng được). Biến thể mới `doi-noi`: ngàm ghế 2 mở miệng lên trên (nôi, ăn khớp 0.5/phía, ε 0.73%) để lực ấn/trọng lượng ép tay xuống gờ chặn. Doi-noi: tay lượn chữ S thuôn liền vào nôi, miệng nôi quay về phía xa bản lề. Mọi biến thể kẹp đôi: tâm 2 ống 76 → 86 mm (người dùng +1 cm). Bản gập xuống lưu `archive/v1.11_gap-xuong.forma`.
- (trước đó) `doi-ban-le`: bỏ lẫy theo ý người dùng → **bản lề gập xuống + gờ chặn**: trục dời ra ngoài ống 1 (x41, y22); ghế 2 đổ ra ép tay vào gờ chặn, không cần khóa; không dùng thì tay tự rủ xuống ôm dưới ống 1. Bản lẫy lưu `archive/v1.10_lay-khoa.forma`.
- Tổ chức lại theo biến thể: `src/don/`, `src/doi-ban-le/`, `work/<bien-the>/`.
- Ống ghế thực tế Ø18 (v1.0.0 thiết kế cho Ø22). Lỗ Ø18.3 (khe 0.15/phía), miệng 15.5, càng 2.2→1.9 để giữ lực vừa tay: ε 1.53%, lực rút ~77 N.
- Đế dán ngắn lại 60 → 44 mm (44 × 25, VHB ~1100 mm²).
- Thêm biến thể **kẹp đôi có bản lề** cho 2 ghế (`src/kep_doi.forma`): giá dán tường có ngàm 1 + tay bản lề có ngàm 2, tâm 2 ống cách 76 (khe 58). Gập tay dọc tường khi chỉ dùng 1 ghế.
- Gia cố kẹp đôi: giá thân đặc + tai bản lề 5–6 mm (ứng suất ~85 → ~12 MPa), khe bản lề 0.3 → 0.2, gờ chặn vị trí mở, chốt M3×25.
- Thử 3 phương án cho 2 ghế (PA1 kẹp nối rời, PA2 bản lề gập + chốt khóa, PA3 tay trượt rãnh đuôi én) → **người dùng chọn PA2** (chưa phát hành). `src/doi-ban-le/kep_doi.forma` chỉ còn PA2; 3 phương án lưu `archive/v1.9_ba-phuong-an.forma`.

## [1.0.0] — 2026-12-05 — bản phát hành đầu tiên

Ngàm chữ C ống Ø22 (lỗ Ø22.7), miệng 19, càng 2.2, đế VHB 60×25.

Quá trình:

**Đổi** (2026-12-05, v0.2)
- Lỗ ôm ống Ø22.4 → Ø22.7 (khe 0.35/phía) để bù sai số ống và in. ε 1.34%, lực rút ~72 N.

**Thêm** (2026-12-05, v0.1)
- Bản nháp đầu: ngàm chữ C cho ống Ø22, đế VHB 60×25, ε 1.41%, lực rút ~78 N.

## Các vòng lặp trước phát hành

| Bản | File | Đặc điểm | Lý do đổi |
|---|---|---|---|
| 0.1 | `archive/v0.1_khe-0.2.forma` | Lỗ Ø22.4 | Người dùng muốn thêm 0.2–0.3 tránh sai số |

Phản hồi in thử: _(chờ người dùng in thử)_
