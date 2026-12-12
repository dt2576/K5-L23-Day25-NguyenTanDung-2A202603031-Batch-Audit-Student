# Kế hoạch kiểm định · Nhóm 01

Người lập: P2. Phân công theo bảng nhóm Day25: P1 điều phối/script; P2 lập kế hoạch/theo dõi tiêu chí audit; P3 nhật ký/lỗi model; P4 QC; P5 đo công sửa T1/điều phối vòng/báo cáo. Đây là kế hoạch trước phân tích sâu, chưa phải kết luận lỗi. P2 chịu trách nhiệm push kế hoạch trước 15:00 theo giờ Coach và báo P1 để bắt đầu T3; thời điểm push được đối chiếu trên GitHub.

## 1. Dữ liệu được xem trước kế hoạch

Chỉ đọc danh sách frame và đếm nhãn; chưa tính kích thước, tọa độ, yaw, score hoặc xem ảnh/point cloud. Đã kiểm cấu trúc đủ sáu lô. Mỗi lô có 6 frame, tổng 36 frame và 1.092 box (chưa lọc bán kính).

| Lô | Car | Cyclist | Pedestrian | Bus | Truck | Tổng |
|---|---:|---:|---:|---:|---:|---:|
| lo1 | 142 | 69 | 9 | 0 | 0 | 220 |
| lo2 | 82 | 34 | 14 | 4 | 11 | 145 |
| lo3 | 138 | 38 | 7 | 0 | 0 | 183 |
| lo4 | 135 | 30 | 5 | 0 | 0 | 170 |
| lo5 | 123 | 49 | 10 | 0 | 0 | 182 |
| lo6 | 128 | 59 | 5 | 0 | 0 | 192 |
| **Tổng** | **748** | **279** | **50** | **4** | **11** | **1092** |

Số liệu đã đối chiếu khớp bảng P1 cung cấp. Số đếm chưa chứng minh lô nào hỏng; ưu tiên đánh giá định lượng Car/Cyclist do đủ số lượng, các class hiếm vẫn phải ghi nhận khi kiểm mẫu.

## 2. Giả thuyết và cách bác bỏ

Không chỉ định trước lô hỏng từ số lượng box. Các giả thuyết áp cho từng lô/class trong phạm vi ngang ≤50 m; cần ≥20 box/class trên ≥3 frame để cảnh báo cả lô. Class ít hơn chỉ ghi quan sát, chưa kết luận.

- H1, L-Z: có lô/class bị dịch độ cao có hệ thống. Cảnh báo khi |trung vị đáy − đáy tham chiếu| >0,30 m, ≥60% box đủ nền có sai lệch đáy cùng dấu >0,30 m, và độ lệch trung vị rõ hơn các lô đối chiếu cùng class ≥0,20 m. Bác bỏ nếu không đạt đồng thời các điều kiện; không có đủ nền/đối chiếu thì giữ giả thuyết chưa kiểm chứng.
- H2, L-SIZE: có lô/class sai kích thước hàng loạt. Cảnh báo khi ≥60% box ra ngoài Bảng 4.3, ít nhất một trung vị cạnh nằm ngoài khoảng đó và lệch >15% so trung vị của các lô đối chiếu cùng class. Bác bỏ nếu không đạt đủ điều kiện. Riêng Bus/Truck ở lo2 không đủ số và không có đối chiếu giữa lô nên chưa kết luận hàng loạt.
- H3, L-XY: có lô/class lệch tâm trên mặt bằng. Chỉ dùng box có ≥20 điểm trong box; cảnh báo khi ≥60% box hợp lệ lệch tâm điểm >0,30 m và độ dài vector lệch trung vị >0,30 m, lớn hơn đối chiếu ≥0,20 m. Bác bỏ nếu vector triệt tiêu hoặc tỷ lệ dưới 60%. Cụm điểm chỉ phủ một mặt, vật che khuất và box ma có thể gây cờ nhầm; thiếu số box hợp lệ thì chưa kết luận.
- H4, L-YAW: có lô/class ngược đầu. Góc trục dài từ LiDAR chỉ xác định theo modulo π nên không chứng minh được đầu/đuôi. Script chỉ đề xuất mẫu khi hướng trục không khớp >30° ở ≥60% box đủ điểm, hoặc phân bố hướng khác rõ các lô đối chiếu. Bác bỏ kết luận ngược đầu nếu camera cho thấy hướng đúng trên mẫu. Chỉ xác nhận L-YAW khi bằng chứng đầu/đuôi cho thấy lệch >90° trên ≥3 box ở ≥3 frame, được người vòng 3 kiểm lại; không sửa yaw π từ PCA đơn thuần.

## 3. Chỉ số và đối chiếu

| Chỉ số theo lô/class | Đối chiếu | Ngưỡng kế hoạch |
|---|---|---|
| Trung vị z−h/2, sai lệch nền, tỷ lệ sai cùng dấu | REF_BASE trong README, nền quanh box, các lô khác cùng class | H1 |
| Trung vị L/W/H, tỷ lệ ngoài Bảng 4.3 | Bảng 4.3 và trung vị các lô khác | H2 |
| Trung vị vector tâm điểm trừ tâm box, tỷ lệ lệch | Box đủ điểm, đối chiếu cùng class | H3 |
| Góc trục và hướng đầu theo camera | Góc modulo π và đầu/đuôi vật | H4 |

Ghi rõ n, số frame, số box bị loại, độ phủ nền/điểm và mẫu đối chiếu. Không dùng ít điểm để khẳng định E6. Nếu cùng class ở đa số lô lệch tương tự, xem xét yếu điểm model chung trước khi quy lỗi riêng một lô. Khi không có lô đối chiếu đáng tin, ghi thiếu đối chiếu và yêu cầu kiểm thêm.

## 4. Ngân sách 40 lượt mở

| Lô | T1 thuộc 6 lô | Vòng 2 | Vòng 3 | Dự phòng | Tổng |
|---|---:|---:|---:|---:|---:|
| lo1 | 0 | 4 | 2 | 2 | 8 |
| lo2 | 0 | 4 | 2 | 2 | 8 |
| lo3 | 0 | 4 | 2 | 0 | 6 |
| lo4 | 0 | 4 | 2 | 0 | 6 |
| lo5 | 0 | 4 | 2 | 0 | 6 |
| lo6 | 0 | 4 | 2 | 0 | 6 |
| **Cộng** | **0** | **24** | **12** | **4** | **40** |

T1 dùng frame Day24 riêng, hiện chưa mở box Day25. Nếu T1 mở một box trong sáu lô, trừ dự phòng và cập nhật số thực tế trước khi dùng lượt tiếp. Dự phòng ưu tiên lo1/lo2 do P2 sửa và lo2 có nhiều class; có thể chuyển lô kèm ghi thay đổi trước khi mở. Chỉ 36 lượt được lên lịch bắt buộc, không buộc tiêu hết dự phòng.

Seed đề xuất `01`; dùng cùng chuỗi này ở QC. Sau khi script chạy, mỗi lô chọn 2 box có mức lệch chuẩn hóa lớn nhất theo cảnh báo, ưu tiên khác frame/class; thêm 2 box ngẫu nhiên không trùng từ phần còn lại ≤50 m bằng `random.Random("01:" + lot)`, danh sách đầu vào sắp theo (frame, box_id). Nếu không có cờ, chọn 4 box ngẫu nhiên trên các frame khác nhau khi có thể. Lưu danh sách trước khi soi; không chọn lại vì mẫu không thuận kết luận. Thiếu ứng viên thì lấy hết và chuyển lượt còn lại sang dự phòng có ghi lý do.

Vòng 3: người khác kiểm ít nhất 2 box chưa dùng để xác nhận phép sửa, ưu tiên khác frame; nếu không sửa, kiểm 2 box mới ngẫu nhiên. Nếu cần mở lại box cũ, dùng dự phòng và tính thêm một lượt cho mỗi lần mở. Mỗi lần mở ghi riêng `opened=Y`, mã reviewer; script không tốn lượt. QC T6 là mẫu độc lập, không trừ ngân sách này.

## 5. Luân chuyển và điều kiện dừng

| Vai | Vòng 1 đọc script | Vòng 2 soi/sửa | Vòng 3 xác minh |
|---|---|---|---|
| P1 | lo1, lo2 | lo6 | lo5 |
| P2 | lo3 | lo1, lo2 | lo6 |
| P3 | lo4 | lo3 | lo1, lo2 |
| P4 | lo5 | lo4 | lo3 |
| P5 | lo6 | lo5 | lo4 |

- Mỗi lô mở tối đa 4 lượt vòng 2 trước khi dùng dự phòng: 1 box khởi đầu và tối đa 3 box bổ sung khi nghi lỗi cả lô; đối chiếu cả mẫu có cờ và mẫu ngẫu nhiên theo mục 4. Cờ chỉ là ứng viên; xác nhận bằng tối thiểu 3 box khác frame có cùng dấu hiệu, rồi người vòng 3 kiểm độc lập. Không đủ bằng chứng thì Hold, không sửa hàng loạt để ép chỉ số đẹp.
- Chỉ áp dụng phép sửa có phạm vi/tham số giải thích được; ghi fix_log, chạy lại chỉ số và soi mẫu kiểm độc lập. Nếu chỉ số mục tiêu xấu đi hoặc phát sinh lỗi rõ trên mẫu, hoàn tác và đưa bản thử ra khỏi ket-qua.
- Không cờ chưa đủ để Release: vẫn kiểm mẫu ngẫu nhiên và QC cuối. Sau sửa còn lỗi cả lô rõ hơn đối chiếu thì Rework; bằng chứng mơ hồ thì Hold; chỉ còn lỗi lẻ hoặc yếu điểm model chung thì cân nhắc Release kèm ticket theo README.
- T6 rút ≥60 box, mỗi lô ≥8 trong 50 m, seed `01`, trên phiên bản cuối và giữ lot_sha256. Nếu lô chỉ có 7 box đủ điều kiện thì xem hết, Hold và ghi qc_shortfall vào diagnosis.json; không bù bằng việc lặp box của lô đó.
- P3 đếm audit_log trước khi mở lượt kế tiếp; dừng khi tổng opened=Y đạt 40. P2 kiểm checkpoint/push kế hoạch; P1 quản lý tag lock-d25 và submit-d25 theo thời gian thực, không ghi lùi giờ.

## 6. Kiểm lại quy tắc do AI hỗ trợ

P1 đối chiếu công thức/ngưỡng với README và thử ca có/không lệch; P2 kiểm mẫu phản ví dụ: box ít điểm, nền dốc, class hiếm và xe quay đầu. P3 lưu lý do cờ đúng/nhầm; P4 kiểm lại trên box khác sau sửa. Đây là các bước phải thực hiện ở T3–T6, chưa ghi nhận là đã hoàn tất.

## 7. Nguồn phân công và thay đổi sau khóa

Theo bảng nhóm đã cập nhật ngày 11/12/2026: https://nhom-1-day-25-batch-audit.kh-ng-gian-l-0136.chatgpt.site/. T1 chuyển sang P5; P2 lập và push T2. Sau khi có báo cáo đủ sáu lô từ P1 mới bắt đầu chọn box T4.

- Bổ sung 11/12/2026 12:30 +0700: đối chiếu thống kê với P1, thống nhất thứ tự cột Bus/Truck và thêm tổng theo class. Giữ nguyên H1–H4, ngưỡng và ngân sách 40 lượt của bản đã push. Chỉ cập nhật trình bày/số tổng để bàn giao T3; chưa phân tích sâu Day25. Bản gốc được giữ trong commit `431bf8e`.

Mọi thay đổi tiếp theo phải thêm thời gian thực, nội dung và lý do; giữ bản kế hoạch gốc trong Git.

## 8. Bổ sung giải thích tiêu chí · P2 trả lời lo4 Car

Ghi lúc 11/12/2026 21:39 +0700, sau khi đọc kết quả T3 để trả lời câu hỏi điều phối. Đây là giải thích cách áp dụng H2 đã chốt, không đổi ngưỡng, ngân sách hay kết luận script; không thay thế quan sát CVAT. Kế hoạch trước T3 vẫn được giữ nguyên ở các mục 1–6 và trong lịch sử Git.

**Car nhỏ thật có scale không?** Không. Nếu quan sát cho thấy vật thực sự nhỏ và box khớp tâm, đáy, biên thân và hướng thì giữ hình học. Bảng 4.3 là tham chiếu sàng lọc; không phóng box để ép đạt khoảng kích thước. Nếu box cắt thân vật hoặc bao dư thì xem xét sửa đúng lỗi quan sát được, không suy scale cả lô từ một box.

**Vì sao lo4 đang sát ngưỡng?** Theo `batch_report.json` T3, có 135 Car trên 6 frame, 100% ngoài Bảng 4.3. Trung vị L/W/H = 3,5398 / 1,4863 / 1,2741 m; peer = 4,0383 / 1,7367 / 1,49555 m. Chênh lệch tương đối của cả ba cạnh vẫn dưới 15% (cạnh cao gần nhất, khoảng 14,81%), nên không có cạnh nào đồng thời đạt điều kiện H2. Trạng thái `L-SIZE=no_warning` không chứng minh toàn bộ box đúng. Không nới ngưỡng để ép lo4 có cờ sau khi đã xem kết quả.

**Cần bao nhiêu box làm bằng chứng?** Đối với đề xuất scale hàng loạt theo kế hoạch: đủ điều kiện định lượng H2 (ít nhất 20 box/class trên ít nhất 3 frame; ít nhất 60% ngoài bảng; một cạnh trung vị ngoài khoảng chuẩn và lệch trên 15% so peer), đồng thời kiểm thấy ít nhất **3 box Car sai kích thước cùng kiểu ở 3 frame khác nhau**. Bốn mẫu P1 gửi chỉ đủ cho phần kiểm trực quan nếu trong đó có ít nhất ba Car ở ba frame và quan sát thực sự xác nhận lỗi cùng kiểu. Nếu thấy Car nhỏ thật thì đó là phản chứng cho việc scale, không phải bằng chứng sửa. Không có đủ điều kiện thì chưa scale hàng loạt; nếu chỉ có lỗi lẻ thì xử lý từng box có bằng chứng và ghi log.

**Xác minh sau sửa:** giữ bản gốc, ghi tham số và phạm vi vào fix_log, chạy lại chỉ số; người vòng 3 xem ít nhất **2 box khác** với mẫu dùng sửa. Hoàn tác nếu chỉ số xấu đi hoặc phát sinh lỗi mới. Mỗi lần mở, kể cả mở lại, phải được P3 ghi và tính trong ngân sách 40. Đối chiếu số thực tế với P3 trước khi mở; chưa có lượt mở lo4 nào được P2 thực hiện trong phiên này.

**Phạm vi trách nhiệm:** P2 giải thích tiêu chí audit; P1 gửi box_id mẫu lo4 theo điều phối, P3 tạo audit_log và xác nhận ngân sách; P4 soi/sửa lo4, P5 xác minh lo4 theo bảng vòng. Bổ sung này không ghi nhận người nào đã soi, sửa hoặc QC xong.

## 9. Đề xuất điều phối dự phòng lo4 · P2 phối hợp P3

Ghi lúc **12/12/2026 09:45 +0700** theo bàn giao P4 → P5: lo4 đã mở 8 lượt vòng 2 (4 mẫu chính + 4 lần ngoài mẫu được P4 khai báo), cần thêm 2 mẫu mới vòng 3. Giữ nguyên bảng ngân sách gốc ở mục 4 và ngưỡng H1–H4. Đây là đề xuất phân bổ lại hạn mức sau khi phát sinh, không ghi lùi giờ và không coi 4 lượt ngoài mẫu trước đó là đã được duyệt trước khi mở.

**Phương án P2 đề xuất:** chuyển 2 lượt dự phòng của lo1 và 2 lượt của lo2 sang lo4. Các lô lo1/lo2 vẫn đủ 4 lượt vòng 2 + 2 lượt vòng 3. Sau chuyển không còn dự phòng chung.

| Lô | Vòng 2 dự kiến/đã khai báo | Vòng 3 | Dự phòng chưa phân bổ | Tổng hạn mức đề xuất |
|---|---:|---:|---:|---:|
| lo1 | 4 | 2 | 0 | 6 |
| lo2 | 4 | 2 | 0 | 6 |
| lo3 | 4 | 2 | 0 | 6 |
| lo4 | 8 | 2 | 0 | 10 |
| lo5 | 4 | 2 | 0 | 6 |
| lo6 | 4 | 2 | 0 | 6 |
| **Cộng** | **28** | **12** | **0** | **40** |

### Đối chiếu trước lượt tiếp theo

Nhật ký chính thức `audit_log.csv` tại main `9509a04` có 22 dòng opened=Y: lo3=4, lo4=8, lo5=6, lo6=4; chưa có dòng P2. Báo cáo cá nhân P2 đã ghi nhận 10 mẫu/lượt tối thiểu (lo1=4, lo2=4, lo6=2). Cộng phần P2 chưa ghép vào log, hiện biết **32 lượt**: lo1=4, lo2=4, lo3=4, lo4=8, lo5=6, lo6=6. Không tự xóa dòng lặp: một box mở lại vẫn là một lượt; các nguồn được đối chiếu để tránh cộng hai lần cùng hồ sơ bàn giao.

Theo số hiện biết, còn 2 lượt mỗi lo1/lo2/lo3/lo4, tổng 8 lượt; lo5/lo6 không còn lượt audit trong phương án này. Đây là phép đối chiếu hồ sơ, **chưa phải xác nhận tổng thực tế cuối của P3**. P2 chưa cung cấp đầy đủ giờ mở/mức lỗi; P3 ghép phần P2 và kiểm cả lượt mở lại/chưa báo trước khi cho phép lượt tiếp theo.

**Điều kiện áp dụng:** P3 xác nhận 4 lượt dự phòng chưa được dùng/chuyển cho nơi khác và tổng thực tế cộng 8 lượt còn cần không vượt 40; P1 tiếp nhận điều phối. Nếu phát hiện lượt chưa ghi khiến vượt 40, báo điều phối để giảm lượt chưa mở, không xóa/đổi opened của lượt đã xảy ra. Hùng chỉ mở đúng 2 mẫu lo4 đã đóng băng sau khi P3 xác nhận ngân sách; không mở lại 8 pp_id P4 đã khai báo (268, 739, 633, 889, 777, 976, 988, 775).

### Phạm vi của Quang và rủi ro bàn giao

P2 xử lý tiêu chí/ngân sách, không tự chọn thay mẫu hay soi lo4 vòng 3 của P5; không chỉnh audit_log/fix_log chung của P3. P5 kiểm đúng lo4_fixed.json, đủ 168 box, và đúng task fixed trên máy P4 theo bàn giao; task/job ID là cục bộ từng máy, không áp sang máy khác. Rủi ro xóa nhầm pp_id=268 được P4 báo cần chuyển P4/P3 xử lý ở QC; không tự mở lại ngoài hai mẫu vòng 3. QC T6 là lượt kiểm riêng, không dùng để sửa số audit đã phát sinh.
