# CHANGELOG — yoyo-looping

## Nháp sau v1.1.1 — 2026-12-14 (nhánh `yoyo-looping/quay-lau`)
- Phản hồi in thử: thả xuống là giật lên ngay, không quay tại chỗ. Nguyên nhân: O-ring nhô 0.7 → khe giữa 2 O-ring 3.96 < vòng bi 4.76 → kẹp dây.
- Người dùng: chưa lắp O-ring đã giật lên + rung → mặt trong chỉ cách vành ngoài vòng bi 0.3/phía, bản in vênh là chạm → hãm vòng bi. **Gờ đệm cao 0.6** (cũ 0.3): mặt trong cách vòng bi 0.6/phía, yoyo rộng thêm 0.6; vít ăn đai ốc 3.0.
- Rãnh O-ring sâu 2.2 (cũ 1.7): O-ring chỉ nhô 0.2, khe 4.96 → dây không chạm khi quay; giật lên bằng động tác bind. Lắp lẫn vòng bi/vít/O-ring cũ.

## [1.1.1] — 2026-12-14
- Đổi vít đầu trụ lục giác chìm → **vít M4×25 đầu tròn chữ thập** (ISO 7045, đầu Ø8 × 3.1). Nửa B: hốc tròn Ø8.7 sâu 5 cho đầu vít; nửa A giữ hốc lục giác cho đai ốc → 2 nửa **không còn giống hệt**, in 2 file `nua_a`, `nua_b`.
- Vít M4×30 dài quá 5 mm → lòi 3.6 mm khỏi mặt nửa A; phải cắt còn 25 hoặc mua M4×25.

## [1.1.0] — 2026-12-14

- Bỏ khoét mặt ngoài (cả 2 biến thể): in úp mặt ngoài cần support → trần khoét bị sần. Mặt ngoài giờ phẳng.
- Biến thể `lon` Ø56 → **Ø60** (lõi r ≤ 11 giữ nguyên, linh kiện không đổi). Một nửa ~37 g (đặc), bản nhỏ ~22 g.

| Chỉ tiêu | Cách kiểm | Kết quả |
|---|---|---|
| Không cần support | mặt ngoài phẳng úp bàn; chỉ còn cầu nhỏ hốc lục giác/đầu vít (≤ 8 mm) | Đạt |
| Ø60 bản lớn | bbox ±30 | Đạt |
| Không va chạm | 2 nửa / O-ring / vít / dây = 0 (cả 2 biến thể) | Đạt |
| In được | kín, 1 khối | Đạt |

## [1.0.0] — 2026-12-14

Phát hành đầu tiên, 2 biến thể `nho` (Ø46) và `lon` (Ø56), chung linh kiện.

**Thêm**
- Đệm phản hồi O-ring 20×2.4 (rãnh r7.5–10.2 sâu 1.7, nhô 0.7) → giật lên được với vòng bi R188 rộng.
- Biến thể lớn Ø56: giãn vành ngoài r > 11, lõi giữ nguyên.
- Nguồn chuyển sang `src/<bien-the>/`.

## Trước phát hành

**Đổi** (2026-12-05, v0.4)
- Đổi sang vòng bi R188 (6.35×12.7×4.762). Sửa lỗi: v0.1–0.3 dùng số làm tròn trong PDF (13×6.1×3) — Size C nửa thật là 6.35×12.7×3.175 → trụ Ø6.0 lắc, khoảng gờ 3.0 kẹp lệch.
- Trụ định tâm Ø6.30 cao 2.0; gờ đệm r 3.15–4.0 cao 0.3; khoảng gờ 4.762.

**Đổi** (2026-12-05, v0.3)
- Khoét nhẹ mặt ngoài (vành khuyên sâu 1.0) dồn khối lượng ra vành.
- Bổ sung mô hình đầy đủ bộ phận: vòng bi (vòng trong/ngoài), vít đầu trụ, đai ốc, dây; bảng bộ phận. Rãnh mặt trong để trang trí, không cần đệm silicone.

**Đổi** (2026-12-05, v0.2)
- Tháo ra được: vít M4×25 + đai ốc trong hốc lục giác (thay chốt ép/keo).
- Trụ định tâm vòng bi, vành bo R3, mặt trong cong, rãnh đệm phản hồi.

**Thêm** (2026-12-05, v0.1)
- Bản nháp đầu: Ø46, gap hẹp, vòng bi Size C nửa, chốt ép.

## Các vòng lặp trước phát hành

| Bản | File | Đặc điểm | Lý do đổi |
|---|---|---|---|
| 0.3 | `archive/v0.3_size-c-nua.forma` | Size C nửa (số PDF sai) | Người dùng dùng R188; sửa kích thước vòng bi |
| 0.2 | `archive/v0.2_vit-m4.forma` | Vít M4, mặt ngoài phẳng | Khoét mặt ngoài, bổ sung bộ phận |
| 0.1 | `archive/v0.1_chot-ep.forma` | Chốt ép, profile gãy góc | Quá cơ bản; chỉ dán cứng, không tháo được |
