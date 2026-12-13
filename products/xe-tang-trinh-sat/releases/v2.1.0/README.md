# xe-tang-trinh-sat v2.1.0 — xe tăng trinh sát có giảm xóc

Phát hành 2026-12-13. Như v2.0.0 (giảm xóc 6 bánh tì) + nắp pin trượt, cần tay đòn thép, ESP32-CAM sát vách trước.

## Điểm mới so với v2.0.0

| Nhóm | Thay đổi |
|---|---|
| Nắp pin | **Nắp trượt** (bỏ bản lề): ray liền thành tháp, phẳng mặt ngoài, rút ra phía đuôi; khóa bằng gờ tròn sập rãnh trên vách đuôi; gờ kéo ở đuôi nắp. |
| ESP32-CAM | Dời ra trước 4 mm + lên 1.5 mm, ống kính chạm vách trước; **ống che sáng** dày 1 quanh lỗ cam 9 × 9 và flash 4.5 × 4.5 → đèn flash không lọt vào trong làm nhòe ảnh. |
| Đầu tháp | Bản lề nhỏ Ø5, trục dời ra ngoài thành (không khoét thủng tháp); khe thông gió dời lên 4 mm; bỏ gờ thừa lòi ra ngoài. |
| Tháp | Lỗ đi dây 10 × 10 sát đáy vách ngăn; hốc đầu vít trụ sau sâu hơn (z 20). |
| Giảm xóc | Cần đứng tay đòn đổi sang **thép Ø2 dài 15** ép vào gốc nhựa + **chụp cần** in rời (giữ núm lò xo). |

Không lắp lẫn nắp pin / thân tháp / đầu tháp / tay đòn với v2.0.0; các chi tiết còn lại dùng chung.

Xe tăng xích dài ~20 cm (kể cả đuôi). Gồm 2 motor TT vàng 1:48, ESP32-CAM (camera nhìn thẳng phía trước), mạch L298N, pin 2 × 18650. Dây dupont, không cần hàn.

> **Không lắp lẫn với v1.2.0.** Thân, tháp, nắp pin, bánh và trục đều đổi kích thước. Thân v2.0.0 khác thân v1.3.0 (chỗ gắn tay đòn); các chi tiết còn lại dùng chung.

## Điểm mới so với v1.2.0

| Nhóm | Thay đổi |
|---|---|
| Tháp | Khoang pin cao 28, lòng rộng 51 (loe cong từ 47 lên 55); đầu tháp dài thêm 12 ra trước, vát kiểu tháp xe tăng, bo cong liền mạch. |
| ESP32-CAM | Giữ bằng rãnh U ở đáy + sườn giữa mặt sau + 2 gờ mép trước, khe 4.8 cho mạch dày 4.5; dây dupont có ~33 mm phía sau, không chạm pin. |
| Đầu tháp | Thành **nắp có bản lề** ở hông trái (chốt filament), khóa 1 vít M3 × 25 — mở ra lắp/chỉnh ESP. |
| Khoang pin | Vách ngăn giữa khoang pin và khoang ESP (ôm trụ vít), khe luồn dây 12 × 10. Bản lề nắp pin phẳng mặt trên, in không support. |
| Chống lật | **Đuôi chống lật**: 2 tay cong + con lăn Ø12 phía sau, chạm đất khi xe ngửa ~38°. |
| Cân bằng | **Hộp tải** ở mũi thân (~10 cm³): đổ bi thép (~50 g) hoặc chì (~100 g) dời trọng tâm ra trước. |
| Xích | Cụm xích dời ra +5.5 mm/bên so với v1.2.0 (thoáng lò xo / bánh sao). Bánh sao hõm răng mới, ổ khớp nối nới Ø9.0/7.5. |
| Thân | Nắp thân nâng 3.2 (chừa linh kiện L298N), vít nắp M3 × 12; khối chèn đuôi motor `chen_motor`. |
| Giảm xóc | 6 bánh tì trên tay đòn xoay (vít M3 × 6) + lò xo nén 0.5 × OD7.3 dài 18. Bánh nâng ~3.9 mm (bánh 3 ~2.5), hạ ~2 mm. |

## Chi tiết in

| # | Chi tiết | File | SL |
|---|---|---|---|
| 1 | Bánh sao 10 răng (gắn motor) | `banh_sao` | 2 |
| 2 | Bánh dẫn trước | `banh_dan` | 2 |
| 3 | Bánh tì | `banh_do` | 6 |
| 4 | Núm đầu trục thép | `nap_truc` | 10 |
| 5 | Núm che vít bánh sao | `nap_sao` | 2 |
| 6 | Khớp nối trục motor | `truc_noi` | 2 |
| 7 | Mắt xích | `mat_xich` | 72 (+4 dự phòng) |
| 8 | Thân xe | `khung` | 1 |
| 9 | Nắp thân | `mat_tren` | 1 |
| 10 | Thân tháp (khoang pin + đáy khoang ESP) | `thap` | 1 |
| 11 | Nắp đầu tháp (bản lề) | `thap_dau` | 1 |
| 12 | Nắp pin (trượt) | `nap_pin` | 1 |
| 13 | Tấm mái mũi (dán) | `nap_mui` | 1 |
| 14 | Tay đuôi phải | `tay_duoi` | 1 |
| 15 | Tay đuôi trái | `tay_duoi_t` | 1 |
| 16 | Con lăn đuôi | `con_lan_duoi` | 1 |
| 17 | Hộp tải mũi | `hop_tai` | 1 |
| 18 | Khối chèn đuôi motor | `chen_motor` | 1 |
| 19 | Tay đòn bánh tì phải | `tay_don` | 3 |
| 20 | Tay đòn bánh tì trái | `tay_don_t` | 3 |
| 21 | Chụp cần phải | `chup_can` | 3 |
| 22 | Chụp cần trái | `chup_can_t` | 3 |

Số thứ tự khớp ảnh `images/05_tach_roi.png`. File in đã xoay hướng in: `print/stl/`, `print/3mf/`. CAD từng chi tiết `cad/*.step`; cả xe `cad/xe_tang_trinh_sat_lap_rap.step/.glb/.obj`. Nguồn: `source/`.

## Vật tư

| Vít | SL | Chỗ dùng |
|---|---|---|
| M3 × 25 + tán | 4 + 4 | Motor vào thành thân (đầu vít chìm) |
| M3 × 12 | 4 | Nắp thân (4 lỗ giữa/trước) |
| M3 × 16 | 2 | Nắp thân 2 lỗ sau, xuyên luôn tay đuôi |
| M3 × 25 + tán | 1 + 1 | Tháp: trụ sau (x −6.5) |
| M3 × 20 + tán | 1 + 1 | Tháp: trụ trước (x 79.5) — **không dùng 25**, sẽ đâm L298N |
| M3 × 25 | 1 | Khóa nắp đầu tháp (tự ren vào trụ Ø2.7) |
| M3 × 6–8 | 4 | L298N lên trụ |
| M3 × 8 | 2 | Bánh sao vào khớp nối |
| M3 × 6 | 6 | Trục xoay tay đòn (bắt mồi vào thành) |

**Trục thép Ø3:** 1 × 141.5 (bánh dẫn), 6 × 40.4 (bánh tì, ép vào tay đòn), 1 × 70 (con lăn đuôi).

**Thép Ø2:** 6 × 15 (cần tay đòn — đinh/đinh tán/thép cắt).

**Lò xo:** 6 lò xo nén dây 0.5, OD 7.3, cắt dài 18.

**Filament 1.75 làm chốt:** 72 × 20 mm (xích), 1 × 42 mm (bản lề nắp đầu tháp).

**Tải mũi:** bi thép 4.5 mm (~50 g) hoặc chì câu (~100 g) + keo nóng.

**Điện tử:** 2 motor TT 1:48 hai trục, ESP32-CAM (AI Thinker), L298N, hộp pin 2 × 18650, công tắc vuông 12 × 12, TP4056, dây dupont.

## In

- PETG (nên cho xích) hoặc PLA, lớp 0.2, 3–4 vách, infill 30–40 %.
- Thân in đứng; nắp thân, nắp pin in úp; tay đòn nằm; chụp cần nằm mặt bên; thân tháp nằm nghiêng; nắp đầu tháp mặt cắt xuống bàn; tay đuôi nằm; con lăn, hộp tải đứng.
- In thử trước: vài mắt xích, 1 núm trục, 1 khớp nối, và **nắp đầu tháp + thân tháp** để thử khe giữ ESP (4.8).

## Lắp ráp

1. Xích: 36 mắt/bên, chốt filament 20 mm hơ bè 2 đầu.
2. Motor: cắt vấu thừa, cắt trục trong ≥ 2.5 mm; M3 × 25 từ ngoài thành + tán trong. Nhét `chen_motor` giữa 2 đuôi hộp số.
3. Khớp nối trục: dán 502/epoxy lên trục D; lồng bánh sao, vít M3 × 8, ấn `nap_sao`.
4. Tay đòn: ép thép Ø2 × 15 vào lỗ gốc cần, ép/dán 502 chụp cần lên đầu thép (núm quay về phía khối chặn). Bắt M3 × 6 vào thành (vòng đệm in sẵn); ép trục 40.4 vào tay đòn, lồng bánh tì, ấn `nap_truc`. Lắp lò xo giữa núm đỉnh cần và núm khối chặn.
5. Bánh dẫn: trục 141.5 qua mũi thân, lồng bánh, ấn `nap_truc`.
6. Dán `nap_mui`. Đổ tải vào `hop_tai`, phủ keo nóng, dán hộp xuống sàn mũi (trước L298N).
7. L298N lên trụ, đi dây motor. Đặt tán vào hốc dưới nắp, bắt nắp thân (M3 × 12; 2 lỗ sau dùng M3 × 16 xuyên tay đuôi).
8. Đuôi: xỏ trục 70 qua 2 tay đuôi + con lăn, ấn `nap_truc` 2 đầu.
9. Tháp: dán công tắc sau vách đuôi; đặt pin; chụp tháp lên nắp, vặn M3 × 25 (trụ sau) và **M3 × 20** (trụ trước).
10. ESP32-CAM: thả vào rãnh U, sau sườn giữa, mặt camera ra trước. Cắm dupont. Lắp nắp đầu tháp vào bản lề (chốt 42), đóng lại, khóa M3 × 25 từ nóc.
11. Nắp pin: luồn nắp vào ray từ phía đuôi, đẩy tới khi nghe "tách". Mở: kéo gờ đuôi nắp.

## Thông số

- Kích thước: dài ~205 (cả đuôi), rộng ~143 (cả núm), cao ~101.
- Cụm xích lệch ra +5.5 mm/bên so với v1.2.0.
- Đuôi chống lật chạm đất khi xe ngửa ~38° (mô phỏng: không đuôi lật ở ~49°).
- Kiểm tra va chạm (trạng thái đóng): không chi tiết in nào chồng nhau; nắp đầu tháp mở 110° không chạm thân/ESP/xích.

## Bảng tinh chỉnh

| Hiện tượng | Cách chỉnh |
|---|---|
| ESP không vào khe / quá lỏng | Báo số đo, chỉnh khe 4.8 ± 0.2 |
| Gờ trước cấn linh kiện mép mạch | Gọt gờ, hoặc báo để đổi gờ chỉ ở trên/dưới |
| Nắp đầu tháp kẹt bản lề | Khoan lỗ chốt mũi 2.0, gọt khe khớp |
| Núm trục chặt/lỏng | Khoan mũi 3.0 / thêm 502 |
| Trục thép không qua thân | Khoan mũi 3.2 |
| Xe vẫn dễ ngửa | Tăng tải mũi (chì) |
| Bánh tì nảy/cứng quá | Đổi lò xo dây 0.45–0.6 |

## Giới hạn đã biết

- Chưa in thử nguyên bộ; tháp, nắp đầu bản lề, đuôi, hộp tải chưa kiểm chứng in thật.
- Lỗ flash nằm một phần trên đoạn bo cong dưới mũi tháp (méo nhẹ).
- Gờ khóa nắp trượt (0.5) chưa in thử — cứng quá thì gọt gờ.
- Ống che sáng chưa thử với flash thật.
- Thành quanh lỗ thép ở gốc cần tay đòn chỉ 1 mm.
- Lò xo sau cách mặt bích bánh sao ~2 mm.

## Ảnh

| Ảnh | Nội dung |
|---|---|
| 01 | Lắp ráp 4 góc |
| 02 | Iso |
| 03 | Nhìn từ đuôi |
| 04 | Nắp đầu tháp mở 110° + nắp pin rút ra |
| 05 | Tách rời có đánh số |
| 06 | Hộp tải trong mũi (mặt cắt) |
| 07 | Chỗ giữ ESP32-CAM + ống che sáng (nhìn từ trên) |
