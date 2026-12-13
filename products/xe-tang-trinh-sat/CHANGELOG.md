# CHANGELOG — xe-tang-robot

## v2.1.0 — 2026-12-13 (phát hành, có giảm xóc; gộp nhánh `xe-tang-trinh-sat/khoa-nap-pin`)

- Nắp pin đổi sang **nắp trượt** trong ray liền thành tháp (phẳng mặt ngoài, bo góc theo R6 tháp), khóa gờ tròn sập rãnh vách đuôi.
- ESP32-CAM dời ra trước 4 + lên 1.5, ống che sáng quanh cam/flash (người dùng: đèn lọt vào trong làm nhòe cam).
- Bản lề đầu tháp Ø5, trục ra ngoài thành (không khoét thủng); khe thông gió lên 4; cắt trụ khóa + gờ ESP lòi ra ngoài thân.
- Lỗ dây 10 × 10 sát đáy vách ngăn; hốc đầu vít trụ sau sâu hơn.
- Cần tay đòn: thép Ø2 × 15 + chụp cần in rời (`chup_can`, `chup_can_t`) — cần nhựa cao 16 dễ gãy.
- Khóa rời `khoa_nap_pin` (rộng 18) cho nắp pin v1.3.0 đã in: file trong `source/`, không thuộc bộ v2.1.0.

## v2.0.0 — 2026-12-13 (phát hành, có giảm xóc)

Bản thứ hai theo yêu cầu người dùng: giống v1.3.0 + **giảm xóc** 6 bánh tì (tay đòn `tay_don`/`tay_don_t` + lò xo nén). Thân riêng có chỗ gắn tay đòn; mọi chi tiết khác dùng chung v1.3.0. Không lắp lẫn với v1.2.0.

## v1.3.0 — 2026-12-13 (phát hành, không giảm xóc; gộp nhánh `xe-tang-trinh-sat/chong-lat`)

Bản đầu tiên của dòng mới (người dùng: "phiên bản 1 là có hết trừ phần giảm sốc"). Bánh tì gắn cứng trên trục Ø3 × 141.5 xuyên thân. Không lắp lẫn với v1.2.0.

- Tháp: khoang pin cao 28, loe cong 47 → 55; vách ngăn khoang pin/ESP ôm trụ vít; trụ trước dùng M3 × 20 (M3 × 25 đâm L298N).
- Đầu tháp dài thêm 12 ra trước, vát/bo kiểu tháp xe tăng; thành **nắp bản lề** hông trái + vít khóa.
- ESP32-CAM: rãnh U + sườn giữa + gờ trước, khe 4.8 (mạch dày 4.5).
- Đuôi chống lật (2 tay cong + con lăn), hộp tải mũi, bản lề nắp pin phẳng mặt trên.
- Cụm xích ra thêm 1.5/bên (tổng +5.5 so với v1.2.0): `truc_noi` 19.7, moay-ơ bánh tì 28.6, bánh dẫn 34, trục 141.5.

## Nháp v1.3 — 2026-12-12 (nhánh `xe-tang-trinh-sat/dia-hinh`): vượt địa hình

Giữ ESP32-CAM; đổi mạch motor L298N → TB6612FNG.

- **Giảm xóc lò xo** cho 6 bánh tì: mỗi bánh trên tay đòn xoay (`tay_don` phải, `tay_don_t` trái — số 15/16), trục xoay vít M3 × 6 bắt vào thành, bánh trên đoạn trục thép Ø3 dài 39 ép vào tay đòn + núm trục. Lò xo nén 0.5 × OD7.3 cắt dài 18, nằm ngang trên thành (giữa đỉnh cần và khối chặn). Bánh nâng được ~5 mm, hạ ~2.8 mm. Bỏ 3 trục thép xuyên thân của bánh tì.
- Kiểm tra hành trình (bánh nâng/hạ, xen kẽ): thêm **chặn trên** — bánh 1, 2 nâng tối đa ~3.9 mm, bánh 3 ~2.5 mm (không đụng khối chặn/cần tay đòn kế tiếp, không đụng bánh dẫn); chặn dưới cho hạ ~1.2 mm. Mặt bích ngoài bánh tì R13.4 → 12.3 (khe tới bánh dẫn).
- Ổ khớp nối trong bánh sao nới Ø8.8/7.3 → **Ø9.0/7.5** + vát miệng 0.8 (in thử: lắp quá chặt, không tháo được). Vẫn giữ vít M3 × 8 để giữ bánh.
- Mọi thứ ngoài thân (bánh, sao, dẫn, xích) dời ra +4 mm mỗi bên cho tay đòn: `truc_noi` dài 18.2, moay-ơ bánh dẫn 32.5, trục thép bánh dẫn 138.5. Đầu vít motor chìm 2.2 vào thành → vít **M3 × 25** (trước 29).
- Bánh sao: hõm răng mới — ổ tròn r3.1 (khe 0.6/phía quanh tai xích) + 2 sườn loe ra ngoài (6.2 → 9.6) để tai xích vào/ra tự do, hết chật.

## Nháp sau v1.2.0 — 2026-12-12 (nhánh `xe-tang-trinh-sat/lo-num-truc`)

- **Tháp cắt ngang z 23**: phần đầu cam nhô lên tách thành `thap_dau` (số 14), in mặt cắt xuống bàn, dán 502 lại — cả 2 in không support.
- **Chi tiết mới `chen_motor`** (số 13): khối đứng vuông 11.4 × 11.4 × 22 nhét giữa đuôi hộp số 2 motor (sau trục, phía đuôi xe), đứng trên sàn, ép đuôi motor áp thành (siết vít trên làm đuôi hở nhẹ). In đứng.
- **Nắp thân nâng 3.2 mm** (linh kiện L298N nhô cao hơn ~2+ mm): thêm gờ bao rộng 5 cao 3.2 ngồi lên mép thành, tấm nắp ở z 3.2..6.2, gân ép motor dài theo, hốc tán tháp dời lên mặt dưới tấm. Vít nắp M3 × 8 → **M3 × 12**. Tháp, nắp pin, pin, mạch cam nâng theo 3.2.
- Núm trục `nap_truc` và núm bánh sao `nap_sao`: giữ dáng nón lục giác, **đỉnh vát phẳng** (bỏ chóp nhọn), cao 6.6.
- Phản hồi in thử v1.2.0: lỗ núm trục `nap_truc` quá nhỏ, không ấn vào trục thép Ø3 được → lỗ mù Ø2.95 → **Ø3.15** (in ra ~Ø3.0, vẫn sâu 6.3). Dự kiến v1.2.1.

## Đổi tên — 2026-12-12

`xe-tang-robot` → `xe-tang-trinh-sat` (xe trinh sát; bản tấn công tách thành sản phẩm `xe-tang-tan-cong`). Hình học không đổi, tag cũ `xe-tang-robot/v*` giữ nguyên.

## v1.2.0 — 2026-12-12 (phát hành; gộp nháp nhánh `xe-tang-robot/lech-tam-motor`)

ESP32-CAM trong tháp, nắp pin bản lề, khớp nối trục + vít M3, núm nón ôm trục 6 mm (trục 130.5), tấm mái mũi tách rời. Không lắp lẫn với v1.1.0.

- Núm bánh sao `nap_sao` cùng dạng nón lục giác như núm trục (chân 11.2, cao 6.6), chốt giữ nguyên.
- Núm trục `nap_truc` ôm trục sâu hơn: thân lục giác hình nón (rộng 11.2 ở chân, thon 7.6 ở đỉnh), cao 2.8 → 6.6, lỗ mù Ø3.1 sâu 3 → Ø2.95 sâu 6.3 (ép chặt). **Trục thép Ø3 dài 124.5 → 130.5** (ló 6 mm mỗi đầu).
- Phản hồi in thử v1.1.0: trục motor lệch ~0.8 mm về phía trước so với lỗ moay-ơ. Lùi hốc đầu to (x 29.4..58.5), 2 lỗ vít M3 và rãnh tán xuống x 20.2 (trục giữ nguyên x 0). Dự kiến v1.1.1.
- Công tắc gắn chìm: bỏ hộp vuông bên trong, thân công tắc áp mặt trong vách đuôi (hốc định vị 12.4 sâu 1.5 + rãnh chân phía dưới), chỉ nút đỏ Ø5.5 lộ ra qua lỗ Ø6.0 (y 11.5, z 10.5); dán keo nóng/502.
- Bản lề bám chắc vào hộp: 2 khớp thân cũ nằm ở góc bo tròn nên gần như không dính vách → đổi thành 1 khớp thân giữa dài 18 liền khối vai đặc trên phần vách đuôi phẳng, 2 khớp nắp dài 7.5 hai bên.
- Giá ESP32-CAM làm lại: bỏ 4 gân mảnh treo từ nóc (đoạn gân dưới bị cắt rời thành mảnh thừa), thay bằng 2 khối đặc bám vách bên có rãnh 1.9 × 1 kẹp 2 mép mạch; khoét hở mép trước phía flash.
- Công tắc hạ xuống z 8.5 (xa bản lề). Thêm 2 lỗ đi dây trên nắp thân: sau mạch cam (16 × 8, x 88) và cạnh trụ đuôi (6 × 9). Khe thoát nhiệt dời ra khỏi khối giá.
- Lỗ mồi vít M3 ở khớp nối trục Ø2.5 → Ø2.7 (đồng bộ với trụ L298N).
- Lỗ 4 trụ L298N Ø2.5 → Ø2.7 (in ra ~Ø2.5, vít M3 tự tạo ren chặt), trụ Ø6 → Ø7.
- Tách **tấm mái xiên trên mũi** (`nap_mui`, x 110..138) khỏi thân: thân in đứng không cần support dưới mái; tấm in úp mặt ngoài xuống bàn, rộng ±26.6 ăn 1.5 vào gờ 2 vách bên, dán keo 502/epoxy.
- Đo 10 mắt xích kéo căng = 100 mm → bước thật ~10.0: R bước bánh sao 16.425 → **16.26** (bước 10.05), hõm răng r 2.9 → **3.0** (lỗi ăn 3 nấc chủ yếu do hõm in nhỏ lại, hết khe).
- Bánh sao ăn xích: in thử chỉ khớp đúng 3 nấc, nấc thứ 4 lệch (bước xích in thực tế > 10) → R bước 16.18 → 16.425 (bước 10.15), hõm răng r 2.75 → 2.9.
- Bản lề gọn lại: khớp Ø6 vát mép, vai đỡ vát xiên; nắp dày 3.
- File in `truc_noi` bị xuất trùng 2 khối chồng nhau → chỉ còn 1.
- **Khớp nối trục** (`truc_noi`, chi tiết mới, 2 cái): dán cứng lên trục D motor (lỗ D 5.7 × 4.0 sâu 7.5), ngoài 2 mặt vát Ø8.5/7 cài vào ổ Ø8.8/7.3 trong moay-ơ bánh sao, đầu ngoài lỗ mồi Ø2.5 cho **vít M3 × 8** (thay M2 × 8). Bánh sao: hốc đầu vít Ø6.2, lỗ Ø3.4. `nap_sao` chốt Ø6.15.
- Bản lề + nắp pin chắc hơn: nắp dày 3.5, khớp Ø7 (khớp nắp dài 24, 2 khớp thân dài 11 có vai đỡ).
- **Nắp hộp pin bản lề** (`nap_pin`, chi tiết mới): phần pin của tháp hở nóc, nắp lật ra sau trên 3 khớp Ø5, chốt bằng đoạn filament 1.75 dài 47 (lỗ Ø2.0); đóng thì mép trước lọt dưới gờ trên vách phần cam, khuyết ngón tay ở mép trước. Lấy pin không cần tháo vít.
- **Tháp 2 bậc, nằm trọn trên nắp** (người dùng: hổng dưới chỗ cam, dư trên pin): phần pin cao 23, phần cam (x 76..110) cao 44; mạch cam đứng trên mặt nắp, không còn chìa ra ngoài mũi. Trụ vít x −6.5 / 79.5, vít M3 × 25. Công tắc dời ra vách đuôi tháp (bấm từ sau). Tháp in nằm nghiêng.
- Lỗ D bánh sao thu lại 0.1 mỗi chiều: 5.7 × 4.0 (in thử lần 2: 5.8 × 4.1 hơi rộng).
- ESP32-CAM dựng **đứng** (cạnh 40.5 thẳng đứng), vách trước kín chỉ khoét lỗ cam 10 × 10 và lỗ flash 4.5 × 4.5 theo số đo người dùng (cam cách mép trái 10, mép trên cách đỉnh mạch 5; flash 3 × 3 sát mép phải, cách đáy mạch 9). Tháp cao 44 (vít M3 × 30 nằm sâu trong hốc Ø6.2), 3 khe thoát nhiệt mỗi bên.
- Chỗ gắn công tắc nguồn vuông 12 × 12 cao 6.5: ổ treo dưới nóc tháp (lòng 12.3, sâu 6.5) ở đuôi tháp x 22, bấm nút qua lỗ Ø8.5 trên nóc.
- **Đổi sang ESP32-CAM (AI Thinker), nằm TRONG tháp**: mạch dựng đứng sát vách trước, cài vào khe giữa 2 cặp gân, camera cố định + đèn flash nhìn ra cửa sổ 32 × 16; chừa ~22 phía sau cho dây dupont cắm thẳng; 2 khe thoát nhiệt mỗi bên. Tháp dài ra 126 (x 4..130, chìa 20 qua mũi nắp), cao 33; bỏ khay ESP32-C3 trên nóc. Tháp in úp (nóc xuống bàn). Trụ vít dời x 8 / 94.5, vít M3 × 30, pin dời x 13..90.
- Lấy pin ra sạc không cần mở nắp thân: 2 trụ tháp cao suốt, vít **M3 × 25 bắt từ nóc tháp** (lỗ Ø3.4, hốc đầu Ø6.2 sâu 3), tán M3 nằm trong hốc lục giác dưới nắp (lắp một lần). Thay 2 vít M3 × 10 từ dưới lên.
- Lỗ D bánh sao in ra nhỏ hơn trục TT (< 5.5 × < 4): nới từ 5.45 × 3.8 lên 5.8 × 4.1.
- Bỏ khối chặn giữa 2 motor (người dùng: không cần — motor đã được vít M3 × 29 + tán ép vào thành).

## v1.1.0 — 2026-12-11 (phát hành)

- Phát hành gộp các nháp v1.1–v1.22 dưới đây: motor TT đo thật + vít M3 × 29 giữ motor, thân rộng 60.2, 4 trục thép Ø3 xuyên thân, bánh dẫn cố định, núm `nap_truc`/`nap_sao`, bỏ nắp bịt chốt, vát đuôi mặt ngoài. Chưa in thử.
- (Theo quy tắc đánh số mới: thay đổi cơ cấu nhưng người dùng không yêu cầu MAJOR → MINOR.)

## Nháp v1.22 — 2026-12-11 (nhánh xe-tang-robot/num-banh-sao)

- Thêm chi tiết in **`nap_sao`** (2 cái): núm cùng kiểu `nap_truc` (đầu lục giác + chóp) có chốt Ø4.45 dài 3.3 ép vào hốc vít M2 ở mặt ngoài bánh sao — che vít, cạy ra được khi cần tháo.

## Nháp v1.21 — 2026-12-11 (nhánh xe-tang-robot/num-hung-ho)

- Núm `nap_truc` kiểu hầm hố: đầu bu-lông lục giác 8 × 2.8 vát cạnh + chóp nhọn lục giác + vành răng 12 cạnh Ø8.8 ở chân; cao 4.8, lỗ Ø3.1 sâu 3 (không đổi lắp ráp).

## Nháp v1.20 — 2026-12-11 (nhánh xe-tang-robot/num-nho)

- Núm `nap_truc` nhỏ và gọn hơn: Ø9 × 5 → **Ø6.5 × 4.2**, đầu bo tròn R1.6, vát mép dưới 0.3; lỗ Ø3.1 sâu 3. Trục cắt 124.5.

## Nháp v1.19 — 2026-12-11 (nhánh xe-tang-robot/truc-tron-nap)

- Trục là **thép tròn trơn Ø3** (không ren), dài 126.5. Lỗ thân Ø3.1 → Ø3.2 cho dễ xỏ; lỗ bánh giữ Ø3.5.
- Thêm chi tiết in **`nap_truc`** (8 cái): núm Ø9 × 5 bo đầu, lỗ mù Ø3.1 sâu 4 ép chặt vào đầu trục (thêm keo 502 nếu lỏng), cách bánh 0.3. Thay 16 tán.

## Nháp v1.18 — 2026-12-11 (nhánh xe-tang-robot/lo-truc-khit)

- Lỗ trục trên thân Ø3.4 → Ø3.1 (in ra ~Ø3.0): thanh ren M3 xỏ khít, không lắc. Lỗ bánh Ø3.3 → Ø3.5: bánh quay nhẹ trên thanh ren.

## Nháp v1.17 — 2026-12-11 (nhánh xe-tang-robot/truc-xuyen-m3)

- **Trục xuyên** (người dùng): 4 thanh ren M3 dài 130 xuyên ngang thân, mỗi thanh mang 1 cặp bánh (3 cặp bánh tì, 1 cặp bánh dẫn). Bỏ vít M3 × 40 từng bánh, lỗ ren mù, hốc tán.
- Bánh tì hạ 19.5 → 17.5 để trục x 39 đi dưới motor; đáy thân 16.75 → 14.5 (sàn dày 5.25, trục cách mặt sàn 0.55).
- Bánh tì: bỏ hốc tán trong moay-ơ, moay-ơ 27.1 (khe 0.3 tới vấu). Bánh dẫn: moay-ơ 28.5 (khe 0.4 tới thành).
- Vòng xích tính lại (bước 10.04, bánh tì z 17.5): bánh dẫn x 128.57. Ngoài mỗi bánh: tán + tán khoá.

## Nháp v1.16 — 2026-12-11 (nhánh xe-tang-robot/khe-banh-dan)

- Bánh dẫn sát thân chỉ 0.08 mm (mặt bích trong + đầu moay-ơ) → không quay được khi in thật. Mặt bích trong R 19.68 → 18.88 (cao 6.3 → 5.5, vẫn 45°), moay-ơ 28.8 → 28: khe tới thân 0.8.

## Nháp v1.15 — 2026-12-11 (nhánh xe-tang-robot/vat-duoi-ngoai)

- Trả lại vát góc dưới phía sau nhưng **chỉ mặt ngoài**, 4 × 4 (45°); lòng thân giữ vuông, không lấn chỗ motor (góc mỏng nhất ~1.4).

## Nháp v1.14 — 2026-12-11 (nhánh xe-tang-robot/banh-dan-co-dinh)

- Bánh dẫn **cố định** (người dùng: rãnh căng sẽ trượt dần khi chạy): bỏ rãnh, lỗ tròn Ø3.4 tại x 129.18, z 35. Vị trí tính cho bước xích 10.04 (khe chốt ~0.2/khớp → xích vừa căng, còn dư chùng ~5 mm vòng). `src/gen_xich.py --buoc`.
- Hốc lục giác ngoài giữ tán không xoay; khoét Ø7.6 phía trong cho tán thứ 2 khỏi chạm trần mũi.

## Nháp v1.13 — 2026-12-11 (nhánh xe-tang-robot/mo-phong-truc-banh)

- Mô phỏng lắp ráp thêm vít + tán trục 6 bánh tì và 2 bánh dẫn (trước chỉ có bánh).
- **Sửa lỗi lộ ra nhờ mô phỏng:** lỗ Ø3.3 của bánh tì/bánh dẫn chỉ khoan tới z 20, không xuyên hết moay-ơ 28.8 → vít không xỏ qua được. Nay xuyên hết.
- **Sửa:** rãnh căng bánh dẫn ở z 36, lệch 1 mm so với tâm bánh (z 35) → vít kẹt mép rãnh. Hạ rãnh + hốc tán về z 35.

## Nháp v1.12 — 2026-12-11 (nhánh xe-tang-robot/lo-truc-ti-kin)

- Lỗ trục 3 bánh tì (Ø2.8) trước xuyên lố vào lòng thân, lộ khe ở chân thành sát sàn. Nay lỗ kín phía trong: y 25.6..32.6 (vít cắt 33, đầu vít ~25.98).
- Bánh tì sau (x 39) nằm trong hốc đầu to motor nên lỗ vẫn lộ ở mặt hốc → lỗ này y 26.9..32.6, **vít bánh tì x 39 cắt còn 31.5**.

## Nháp v1.11 — 2026-12-11 (nhánh xe-tang-robot/khoi-giua-thap)

- Khối chặn giữa 2 motor rút ngắn chiều dài: x 25..57 → x 25..41 (giữ cao 22.5), chừa đoạn x 41..59 phía lon motor cho dây điện.

## Nháp v1.10 — 2026-12-11 (nhánh xe-tang-robot/doi-vit-nap)

- Hốc lõm đầu to motor (x 30.2..59.3) phá vào lỗ vít nắp giữa (x 50) → dời 2 vít nắp giữa sang x 66 (thân + nắp).

## Nháp v1.9 — 2026-12-11 (nhánh xe-tang-robot/hoc-dau-lon)

- Sửa chỗ khoét: phần to hơn 1 mm là **đầu phía lon motor** (x 30.5..59), không phải đoạn có trục. Hốc lõm thành sâu 1.3 dời sang x 30.2..59.3; đoạn có trục áp thẳng vách.
- Khối giữa 11.4 → 9.4 (khe 0.3 tới đầu to phía trong).

## Nháp v1.8 — 2026-12-11 (nhánh xe-tang-robot/khac-1mm)

- Người dùng cắt bỏ các vấu nhỏ thừa trên mặt hộp số; đoạn đầu 28.5 chỉ còn cao hơn mặt có trục 1 mm mỗi bên. Hốc lõm thành nông lại 2.35 → 1.3 (thành ở đó dày 3.7).
- Bánh sao: lỗ D sâu thêm 0.5 (đầu trục cách đáy 1.5, phòng trục thật dài hơn ~1) → vít M2 × 8 ăn ~5.0.

## Nháp v1.7 — 2026-12-11 (nhánh xe-tang-robot/khac-mat-motor)

- Sửa lại theo ảnh mặt motor: khối hộp số (đầu có trục) dày 18.8 là mặt ép vách; trên mặt có các khấc/vấu nhỏ nhô 2.5 ở đoạn đầu 28.5. Hốc lõm thành quay về đoạn đầu (x −11.3..17.8, sâu 2.35) — v1.6 đặt nhầm sang phía lon motor.
- Giữ trục ló 8 từ mặt hộp số và bánh sao của v1.6 (trục ăn ~7.5). Khối giữa trở lại 11.4.

## Nháp v1.6 — 2026-12-11 (nhánh xe-tang-robot/khac-duoi-motor)

- Sửa hướng motor: **đầu to 22.5 (khấc 2.5) nằm ở phía lon motor**, không phải đầu có trục. Hốc lõm ở thành dời sang x 30.2..59.3; đoạn có trục dày 18.8 áp sát thành.
- Trục ló 8 tính từ mặt thân 18.8. Bánh sao: moay-ơ dài 33.68, lỗ D + hốc vít M2 dời lại → trục ăn ~7.5, vít M2 × 8 ăn ~5.5.
- Khối giữa thu 11.4 → 7.7 để không chạm khấc phía trong. Trục trong chồng nhau ~4 → cắt mỗi trục trong ≥ 2.5 mm.

## Nháp v1.5 — 2026-12-11 (nhánh xe-tang-robot/truc-8)

- Sửa chiều dài trục motor: trục ló **8 tính từ đỉnh khấc** (khấc lún vào hốc thành nên không mất 2.5), tức 10.5 từ mặt hộp số. Trước đó (v1.3) mô hình chỉ cho 8 từ mặt hộp số.
- Bánh sao: lỗ D + hốc vít M2 dời ra ngoài 2.5 → trục ăn vào bánh sao ~7.2 (trước ~4.7), vít M2 × 8 vẫn ăn ~5.5.
- Trục phía trong 2 motor chồng nhau ~7.7 → cắt trục trong mỗi motor ≥ 4.5 mm.

## Nháp v1.4 — 2026-12-11 (nhánh xe-tang-robot/bo-vat-duoi)

- Bỏ vát góc dưới phía sau (v1.1): đuôi là chỗ đặt motor, vát ở đó chỉ ăn vào ngăn motor. Chỉ đầu xe vát (mũi vát trên 18° + vát dưới x 110..138, có từ v0.3).

## Nháp v1.3 — 2026-12-11 (nhánh xe-tang-robot/kich-thuoc-motor)

- Motor TT đo thật (ảnh người dùng): dài 70, cao 22.5, thân 18.8; hộp số 17.5 + khấc 2.5 mỗi mặt ở đoạn đầu dài 28.5; 2 trục, trục ra 8; 2 lỗ M3 cách nhau 17.5, cách trục 21.
- **Cố định motor bằng vít M3 × 29** (trước đây chỉ có gân nắp ép): vít từ mặt ngoài thành qua motor, tán M3 áp mặt trong motor; 2 đầu vít đối diện cách nhau 2.2. Sàn có rãnh dưới tán lỗ dưới.
- Thân rộng 52.6 → 60.2 (thành 4.3 → 5.0), xe rộng ~110 → ~118. Thành có hốc sâu 1.85 cho đoạn đầu hộp số (có khấc) lún vào, lỗ Ø14 xuyên cho moay-ơ bánh sao. Gân giữa 3 mm → khối giữa 11.4 (x 25..57). Nắp rộng theo.
- Bánh sao: moay-ơ dài thêm 0.35, lỗ D + hốc vít M2 dời sâu 2.13 (trục lọt ~4.7, vít M2 × 8 vẫn ăn ~5.5).
- Bánh tì 1 dời x 32 → 39 (tránh đầu vít dưới), bánh tì giữa 65 → 68.5; bánh dẫn 128.35 → 128.43 (tính lại vòng xích 36 mắt, `src/gen_xich.py`).
- **Trục phía trong 2 motor chồng nhau ~2.7 mm → cắt trục trong mỗi motor ≥ 2 mm** khi lắp.

## Nháp v1.2 — 2026-12-11 (nhánh xe-tang-robot/vit-m3x40)

- Trục bánh tì/bánh dẫn: vít M3 × 40 ren lửng (trơn 25, ren 15) người dùng đã mua. Lỗ moay-ơ Ø3.3 ôm đoạn trơn, 4 mm cuối mở Ø3.9 để bánh không chạm ren. Vít cắt còn 33 để không lọt vào ngăn motor.
- Sửa lỗi bánh bị kẹp chết khi siết vít: vít khoá vào thân bằng tán M3 (vấu 1.48 ngoài thân cho bánh tì, hốc Ø8.6 phía trong bánh chứa tán), đầu vít không còn ép bánh → bánh quay tự do, rơ dọc ~0.3.

## Nháp v1.1 — 2026-12-11

- Thân: vát góc dưới phía sau 5 × 5 (45°) tránh chạm đường khi lên dốc; thành vát song song dày 2.5.
- Bỏ nắp bịt chốt và hốc Ø3.6 trên mắt xích (người dùng: chưa cần che). Mắt xích quay về như v0.6; chốt filament 20 mm hơ bè 2 đầu. Bản v1.0.0 đã phát hành giữ nguyên.

## Đổi tên — 2026-12-10

- `banh-xich-robot` → `xe-tang-robot` (thư mục sản phẩm + firmware). Nội dung bản phát hành v1.0.0 giữ nguyên (bất biến), chỉ đổi đường dẫn.

## v1.0.0 — 2026-12-10 (phát hành)

- Phát hành bản nháp v0.7: xe xích 36 mắt/bên, bánh sao vít M2 × 8, chốt filament 18.7 + nắp bịt dán keo, thân/nắp/tháp cho ESP32-C3 mini + L298N + 2 × 18650. Chưa in thử.

## Nháp v0.7 — 2026-12-10

- Mắt xích: khoét hốc Ø3.6 sâu 0.65 ở 2 mặt ngoài tai ngoài; thêm chi tiết **nắp bịt chốt** `nap_chot` Ø3.3 × 0.6 dán keo bịt 2 đầu chốt filament (chốt cắt 18.7, không hơ đầu). Nắp nằm phẳng mặt → khe mặt bích bánh vẫn 0.5/phía.

## Nháp v0.6 — 2026-12-10

- Bánh sao: thêm hốc đầu vít Ø4.5 sâu 22.2 từ mặt ngoài, đáy 1.5 có lỗ Ø2.4; lỗ trục D chỉ từ z 23.7 → dùng vít **M2 × 8** (trước cần ~M2 × 30).

## [Chưa phát hành]

### 0.5 — 2026-12-10 — bản không camera
Người dùng: làm bản không camera trước, vẫn ESP32-C3 mini (C3 không đọc được OV2640). Quay về thân/tháp của 0.3 (không súng); đầu camera 2 trục lưu `archive/v0.4_dau-camera-2-truc.forma`.

### 0.4 — 2026-12-10 — đầu camera xoay 2 trục
Bỏ nòng súng. Thêm hộp servo SG90 trên nóc tháp (trục x 88), `xoay_ngang` (mâm + tấm đứng mang servo nghiêng + tấm chốt M3), `dau_cam` (hộp OV2640/OV5640, cáp dẹt).
Khay ESP32 dời ra sau nóc. Quét nghiêng ±60°: không chạm. Bản trước: `archive/v0.3_thap-sung.forma`.

### 0.3 — 2026-12-10 — kiểu xe tăng leo địa hình
Người dùng: đầu xe không thò ra, kiểu xe tăng leo được địa hình. Bánh dẫn trước nâng cao (x 128.35, z 35), 3 bánh tì dưới gầm, gầm 16.75, gai 2.5;
thân nằm trong vòng xích, mũi vát; pin lên tháp pháo, ESP32-C3 trên nóc tháp, L298N trong thân. Vòng 36 mắt/bên. Bỏ `dai_motor` (gân ép trên nắp).
Bản trước: `archive/v0.2_khung-hop.forma`.

### 0.2 — 2026-12-10 — khung xe
Thêm `khung`, `dai_motor`, `mat_tren`. Mạch người dùng: ESP32-C3 mini + L298N, pin 2 × 18650. Lắp cả xe: lint 0 (có khối giả motor, pin, mạch).
Bản trước: `archive/v0.1_chi-banh-xich.forma`.

### 0.1 — 2026-12-10 — nháp đầu
Người dùng: xe robot/RC chạy motor, mắt xích rời + chốt, xe ~15 cm; motor chọn giúp → TT vàng.
Tai xích đặt cách lưng 2 mm (chân tai đặc) để răng sao cao tới R17, ăn khớp ~3.3 mm. Mặt bích trên vát 45°.
