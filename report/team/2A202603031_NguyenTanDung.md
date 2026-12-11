# Báo cáo cá nhân Day25 · Nguyễn Tấn Dũng · 2A202603031

Nhóm 01 · P1 (Leader). Báo cáo tiến độ theo ngay-25/phieu-ca-nhan.md, chưa phải xác nhận hoàn tất lab. Kết quả trực quan dưới đây do Nguyễn Tấn Dũng trực tiếp quan sát CVAT local và cung cấp; AI hỗ trợ đối chiếu định danh, tổng hợp và viết báo cáo, không quan sát ảnh VF trên cloud. Chưa có thông tin thời điểm mở cụ thể hoặc đáp án T7.

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy / bằng chứng | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Chưa có kết quả T1 được cung cấp cho báo cáo cá nhân này; T1 đã chuyển P5 theo audit plan | Không dùng thống kê sáu lô T3 thay bằng chứng đo công T1 | Nhận bằng chứng T1 thực tế từ người phụ trách, không ghi đã thực hiện |
| Lô của tôi ở vòng 1 · lo1, lo2 | Đã phân tích báo cáo T3; lo1 không đạt đủ điều kiện cảnh báo lô, lo2 có ứng viên L-XY ở Car | lo1 Cyclist d_REF=+0,37705 m nhưng ground dương >0,30 m chỉ 31/67=46,27%; lo2 Car 53/53 mẫu đủ điểm lệch tâm >0,30 m, norm vector trung vị 0,46668 m, hơn peer 0,32025 m | Bàn giao P2 kiểm trực quan; không biến cờ thành lỗi đã xác nhận |
| Lô của tôi ở vòng 2 · lo6 | Đã kiểm đủ 4 mẫu đóng băng: 3 pre-label thừa E6, 1 pre-label nhầm chưa rõ E4/E6. Chưa đủ bằng chứng trực quan L-Z; đề xuất Hold, chưa sửa | ServerID 5873/5740/5807 được tôi xác nhận thừa; 5805 chưa rõ mã. Các mẫu chưa xác nhận cùng kiểu Z trên ≥3 box ở ≥3 frame | P2 xác minh độc lập vòng 3; làm rõ 5805 và vật thể thật trước khi kết luận phạm vi sửa; không chốt dz từ thống kê |
| Lô của tôi ở vòng 3 · lo5 | Kiểm độc lập 2 mẫu mới: 1 OK, 1 E6; chưa phát hiện thêm bằng chứng lỗi hệ thống từ hai mẫu | s01f18:p28, ServerID 5551: đúng; s05f19:p14, ServerID 5685: thừa | P3 đưa E6 vào báo cáo lỗi model và tổng hợp audit; T6 quyết định cuối, không tự Release |
| Một cảnh báo của script mà tôi cho là nhầm | Cảnh báo hệ thống L-Z lo6 chưa được xác nhận bằng lượt xem này; không coi đây là kết luận toàn bộ H1 sai | T3 cảnh báo Z trên Car/Cyclist, nhưng các mẫu xem chủ yếu là box thừa hoặc nhầm. Box ma có thể tạo residual Z/XY lớn mà không có vật thật để áp phép dịch | Phân biệt E6/E4 với dịch nhãn của vật thật; chưa gán từng cờ Z/XY là false positive nếu chưa đo đúng vật |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | Chưa có ghi nhận ý định giữ trước khi soi, nên không bịa diễn biến thay đổi quyết định | Lo5 ServerID 5685 được xác nhận pre-label thừa; chưa xóa hoặc sửa | Ghi đúng lịch sử nếu có bằng chứng bổ sung; không khẳng định đã sửa |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: không mặc định dz≈−0,52 m là phép sửa đúng cho lo6. Khi thấy nhiều pre-label thừa, cần kiểm tra đối tượng thật và phạm vi ảnh hưởng trước; ServerID 5805 vẫn chưa phân biệt E4/E6. Đề xuất Hold là ý kiến bàn giao, không thay quyết định T6 hoặc diagnosis.json.

## Công việc T3 và bằng chứng định lượng

Đã nâng cấp src/batch_checks.py theo H1–H4 của audit plan, không đổi ngưỡng để ép phát hiện lô cụ thể. 19/19 test tổng hợp và checkpoint script đã PASS. Phân tích 1.060/1.092 box trong bán kính ngang 50 m; cảnh báo lô lo2 L-XY và lo6 L-Z. Chi tiết thuật toán, độ phủ và hạn chế tại ket-qua/script_note.md, batch_report.json, flags.csv. Không đồng nhất 1.510 dòng ứng viên box-code với số lỗi thực tế.

Lo6 Car: 128 box, ground hợp lệ 117, residual ground trung vị +0,51785 m, 90/117 lệch dương >0,30 m. Cyclist: 59 box, ground hợp lệ 56, residual trung vị +0,55467 m, 40/56 lệch dương >0,30 m. Pedestrian chỉ 5 box. Đây là chỉ số sàng lọc trước sửa, không phải phép đo trực quan chứng minh lỗi dịch Z.

## Sáu lượt audit thực tế của P1

Nguồn quan sát: tôi đã trực tiếp kiểm tra đủ sáu box trên CVAT local. AI không mở thêm box. Nhật ký P1 riêng bàn giao P3 để tổng hợp đúng một lần; không ghi đè nhật ký chung. Mức độ lỗi chưa được cung cấp nên để trống. Mã trống nghĩa chưa xác định, không phải OK. Chưa thay đổi annotation ở cả sáu mẫu.

| Lô / pass | Frame | Box ID | Class | pp_id | ServerID | Kết quả | opened / fixed |
| --- | --- | --- | --- | --- | --- | --- | --- |
| lo6 / 2 | s02f34 | p24 | Car | 348 | 5805 | Chưa rõ E4/E6 | Y / N |
| lo6 / 2 | s05f41 | p3 | Cyclist | 476 | 5873 | E6 | Y / N |
| lo6 / 2 | s01f43 | p35 | Cyclist | 34 | 5740 | E6 | Y / N |
| lo6 / 2 | s02f34 | p26 | Car | 868 | 5807 | E6 | Y / N |
| lo5 / 3 | s01f18 | p28 | Car | 375 | 5551 | OK | Y / N |
| lo5 / 3 | s05f19 | p14 | Cyclist | 472 | 5685 | E6 | Y / N |

Tổng P1: 4 lượt pass=2 lo6 + 2 lượt pass=3 lo5 = 6 lượt thực tế; 4 E6, 1 OK, 1 chưa xác định mã. Không dùng ngân sách dự phòng, không coi lần xem lại là miễn phí. Chưa có nhật ký P3 nên chưa đối chiếu được tổng nhóm ≤40; không suy tổng còn lại là 34 từ riêng sáu dòng này. Bốn lượt P5 lo5 do người dùng báo là lượt riêng; phải chống đếm trùng khi tổng hợp.

## Hạn chế script và lỗi model cần bàn giao

Centroid và ground residual không đủ xác nhận vật thật. Box ma có thể nằm xa nền hoặc chứa cụm điểm nền/vật khác, tạo E2/E7 hoặc lệch thống kê Z/XY; ít điểm cũng có thể do occlusion, nên không tự xác nhận E6 chỉ từ script. Đổi yaw 180° không đổi trục PCA và không được tự sửa yaw. Trong lượt này chưa có số đo trực quan định lượng về Z, XY, LWH hoặc yaw, chưa có mức độ lỗi và chưa xác định root_cause cuối.

Lo5: ServerID 5685, Cyclist, s05f19:p14, pp_id 472 là bằng chứng E6 mới do tôi xác nhận; bàn giao P3 đưa vào báo cáo lỗi model/ticket cùng các phát hiện của P5. Không khẳng định mức phổ biến toàn lô từ một box. Lo6: 3 E6 và 1 pre-label nhầm chưa đủ xác nhận L-Z; cũng cần P3 tổng hợp lỗi pre-label, không gán phạm vi sửa toàn bộ 192 box.

## Bàn giao lo6 cho P2 Quang · vòng 3

Phiên bản cuối hiện tại vẫn là pre-label gốc của lo6; không có lo6_fixed.json, không có tham số sửa hoặc fix_log mới. Đề xuất Hold vì thiếu bằng chứng xác nhận hệ thống Z, chưa kết luận nguyên nhân gốc.

P2 kiểm độc lập tối thiểu hai box mới theo audit plan và đối chiếu ngân sách với P3 trước khi mở; không mở lại bốn mẫu P1 như lượt miễn phí. Bốn mẫu đã dùng cần loại trừ: s02f34:p24, s05f41:p3, s01f43:p35, s02f34:p26. Dùng pp_id/metadata để tìm đúng box, không coi p<n> là Object ID UI. Làm rõ tồn tại vật thật, E4 hay E6 cho trường hợp 5805 nếu cần bằng lượt được ghi nhận; không suy dz≈−0,52 m là tham số đã duyệt. Chưa có bằng chứng sửa thì không tạo JSON fixed cho đủ checklist.

## Bàn giao lo5 cho P3 Trại

Hai mẫu P1 độc lập với bốn mẫu P5 đã dùng: s01f18:p28 (Car, pp_id 375, ServerID 5551) OK; s05f19:p14 (Cyclist, pp_id 472, ServerID 5685) E6. Không sửa hàng loạt hoặc xóa cuboid; không tạo lo5_fixed.json. Chưa thấy thêm bằng chứng hệ thống trong hai mẫu, không phải xác nhận toàn lô sạch hoặc quyết định Release.

P3 ghép sáu dòng CSV P1 riêng vào audit_log.csv một lần, giữ nguyên dữ liệu thành viên khác; code dòng 5805 để trống kèm ghi chú, mức độ chưa rõ để trống. Không tạo dòng fix_log khi chưa có phép sửa. P3 đưa E6 lo5 và các lỗi pre-label lo6 vào báo cáo lỗi model/tickets bằng chứng thực tế.

## Exit ticket

1. Lỗi một box là lỗi cục bộ; lỗi cả lô cần cùng kiểu sai trên đủ mẫu/class/frame và rõ hơn đối chiếu. Ví dụ ứng viên L-Z lo6 Car có residual ground trung vị +0,51785 m, 90/117 mẫu >+0,30 m, nhưng chỉ số này chưa xác nhận lỗi dịch hệ thống: lượt xem thực tế có box thừa/nhầm, chưa đủ ≥3 box ở ≥3 frame xác nhận cùng kiểu Z. Cần tách quan sát thật khỏi cảnh báo thống kê.
2. Chưa thực hiện phép sửa nên chưa có chỉ số trước/sau hoặc bằng chứng giữ/hoàn tác. Trước sửa lo6 Car có residual +0,51785 m và 90/117 dương >0,30 m; không bịa giá trị sau sửa. Nếu có phép sửa hợp lệ, so residual/E2 và chỉ số liên quan trước/sau, kiểm không đổi ID/số box/LWH/XY/yaw ngoài phạm vi, rồi người vòng 3 kiểm box khác; xấu đi hoặc phát sinh lỗi thì hoàn tác. Hiện chưa đủ bằng chứng để áp dz.
3. Nếu lô cuối chỉ có 7 box đủ QC: xem hết 7, chọn Hold, ghi qc_shortfall trong diagnosis.json và số thực tế/lý do trong decision.md; lấy thêm ở lô khác để đủ tổng 60 nếu có thể, không lặp box cho đủ 8. Hold/Rework cần root_cause có căn cứ theo quy định; giữ Hold đến lúc nộp cho trường hợp thiếu mẫu này.

## Sau T7

Chưa nhận đáp án Coach; chưa ghi điều bỏ sót hoặc thay đổi kết luận sau công bố. Báo cáo cần bổ sung bằng chứng thực còn thiếu, kết quả xác minh của P2 và quyết định T6/T7 đúng thời điểm. Không dùng đề xuất Hold ở đây thay quyết định nhóm cuối.
