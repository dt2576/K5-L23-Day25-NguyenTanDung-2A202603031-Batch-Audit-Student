# Báo cáo cá nhân Day 25 · Bùi Kim Trại · 2A202603176

Nhóm 01 · P3. Báo cáo này ghi lại phần việc đã có bằng chứng trong nhật ký và trao đổi của tôi. Tôi chưa ghi nhận kết quả T1 cá nhân; đã hoàn tất phân tích vòng 1 lo4 từ batch_report.json/flags.csv. Hương đã gửi kết quả xác minh vòng 3 lo3 và tôi đã cập nhật nhật ký chung.

## Phần việc đã hoàn thành

- T4 vòng 1, lo4: đã đọc `batch_report.json` và `flags.csv` (không mở CVAT). Kết luận `L-NONE`: Car có 135 box/6 frame, 100% ngoài Bảng 4.3 nhưng chênh lệch trung vị L/W/H so peer đều dưới 15%, nên L-SIZE không cảnh báo; median offset norm 0,146 m nên L-XY không cảnh báo. Flags lo4 có 303 dòng/155 box (E2=52, E3=138, E7=101, E6=9, E1=3); đây là ứng viên kiểm tra, không phải lỗi đã xác nhận. Cyclist có 3 cờ E1 nhưng L-YAW không cảnh báo; Pedestrian n=5 thiếu bằng chứng kết luận theo lô. Không đề xuất sửa hàng loạt.
- T4 vòng 2, lo3: mở bốn mẫu đã đóng băng, ghi vào `ket-qua/audit_log.csv`; ba box E6 không có đối tượng thật đã được xóa, một box Cyclist E1 được chỉnh yaw do hướng ngược với xe. Bản `lo3_fixed.json` được đối chiếu với pre-label: 183 box ban đầu, còn 180; chỉ ba box bị xóa và yaw của pp_id 212 thay đổi.
- T4 vòng 3, lo3: Hương xác minh hai mẫu trên task 50, khớp `lo3_fixed.json` có 180 box. pp_id 459 là box ma E6 mức chinh; pp_id 223 chưa đủ bằng chứng xác nhận E6 do chỉ có 17 điểm LiDAR ở khoảng 30,5 m. Hương đề xuất Hold vì lo3 vẫn còn box ma; ghi nhận đây là khuyến nghị, chưa phải quyết định cuối của nhóm.
- T4 vòng 3, lo4: Hùng xác minh đúng `lo4_fixed.json` 168 box trên hai mẫu đã đóng băng: pp_id 8 là xe thật nhưng box co nhỏ (E3 mức chinh); pp_id 677 là box ma (E6 mức chinh). Tôi đã ghép hai dòng P5 và cập nhật ba ghi chú `rechecked` trong `fix_log.csv`; không thay đổi JSON. Hùng chuyển E3 cho P4 kiểm tra trong QC T6. Sau đó Hương phục hồi pp_id 268 về pre-label vì E6 chưa đủ bằng chứng; hiện lo4_fixed.json có 169 box và fix_log.csv giữ cả lịch sử drop/restore.
- T4 vòng 3, lo1/lo2: đã mở các mẫu đã chốt. Ở lo1, pp_id 805 chưa đủ bằng chứng xác nhận lỗi nên giữ nguyên; pp_id 931 được đổi từ Car thành Bus và chỉnh box trong CVAT. Ở lo2, CVAT-8237 được chỉnh tâm Y và chiều rộng, sau đó tôi kiểm tra lại và xác nhận box bao hết vật thể, đáy sát mặt đường; CVAT-8170 đạt và không sửa. Kết quả đã ghi trong `audit_log.csv`, các thay đổi trong `fix_log.csv`, và JSON sau sửa cho lo1/lo2.
- T5: hoàn thành `ket-qua/model_defect_report.md` và ba defect ticket `TK-1` đến `TK-3`; báo cáo được cập nhật theo kết quả sau sửa 1510→1496 cờ và tình trạng lo4 sau khi pp_id 268 được phục hồi.
- Nhật ký sửa: đã điền yaw trước/sau cho pp_id 212 trong `ket-qua/fix_log.csv`.
- Tổng hợp nhật ký: đã ghép 2 lượt P5 vòng 3 lo4 vào `audit_log.csv`, cập nhật `rechecked` theo các lượt xác minh thực tế, và giữ cả lịch sử drop/restore pp_id 268; bản cuối `lo4_fixed.json` có 169 box. Đã tổng hợp thêm 10 lượt P2 theo báo cáo Quang; `audit_log.csv` hiện đủ 40/40, không mở thêm box T4. Batch report cuối ghi số cờ giảm 1510→1496; đây là thay đổi số cờ, không phải số lỗi được xác nhận.

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy / bằng chứng | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Phần nhóm do P5 thực hiện | Kết quả T1 nằm trong `ket-qua/prelabel_report.md`; tôi không trực tiếp đo công sửa | Không thuộc phân công T4/T5 của P3; không ghi nhận là công việc cá nhân đã làm |
| Lô vòng 1 · lo4 | L-NONE; không đề xuất sửa hàng loạt | 135 Car/6 frame, 100% ngoài Bảng 4.3 nhưng chênh L/W/H với peer dưới 15%; median offset norm 0,146 m. Có 303 dòng cờ/155 box, nhưng cờ không phải lỗi xác nhận. | Đã hoàn tất đọc script; không tốn lượt CVAT. QC T6 xem các lỗi box riêng lẻ theo kế hoạch |
| Lô vòng 2 · lo3 | E6 ở pp_id 920, 548, 51; E1 hướng ở pp_id 212 | Không thấy xe tại các camera/point cloud với 920 và 51; 548 phủ lên cây và không thấy Cyclist; 212 có Cyclist thật, tâm/đáy/kích thước phù hợp nhưng yaw ngược | Hương đã xác minh bản 180 box ở vòng 3: pp_id 459 là E6 mức chinh; pp_id 223 chưa xác nhận E6 do mật độ điểm có thể bình thường. Đã ghi hai lượt vào audit log; Hương đề xuất Hold, chờ nhóm chốt quyết định |
| Lô vòng 3 · lo1, lo2 | Đã hoàn tất các mẫu đã đóng băng | lo1 s03f49/pp_id 805 chưa đủ bằng chứng nên không sửa; lo1 s05f39/pp_id 931 được đổi Car→Bus và chỉnh hình học; lo2 s04f12/CVAT-8237 được tăng rộng và dịch tâm Y, tôi kiểm tra lại xác nhận box bao vật thể; lo2 s01f44/CVAT-8170 đạt | Hương đã xác minh độc lập lo3 và kết quả đã vào nhật ký; tiếp tục cập nhật nhật ký chung khi nhận kết quả các lô khác |
| Một cảnh báo của script mà tôi cho là nhầm | E7 candidate trên Truck lo2 s05f28:p2 là false positive ở mẫu này | Nhật ký P2 ghi box khớp vật thể và giữ nguyên dù có cờ E7; tôi dựa trên kết quả audit P2, không mở lại box | Không suy rộng thành cờ E7 luôn sai; mẫu đã ghi trong `audit_log.csv` |
| Một box định giữ nhưng xem kỹ phải sửa | pp_id 212 cần chỉnh yaw | Xe thật có mặt; các kích thước và vị trí phù hợp nhưng hướng box ngược chiều xe | Đã sửa yaw và ghi trước/sau trong `fix_log.csv`; Hương xác minh đúng snapshot 180 box nhưng hai mẫu vòng 3 không trùng pp_id 212, nên chưa coi đó là kiểm độc lập riêng cho yaw của pp_id 212 |

## Điều tôi đổi hoặc còn phân vân sau khi tự đối chiếu

Ban đầu tôi cho rằng pp_id 212 chỉ cần giữ nguyên vì tâm, đáy và kích thước phù hợp. Khi kiểm tra lại hướng xe, tôi phát hiện yaw ngược và đã chỉnh lại. Tôi chờ Hương xác minh độc lập để xác nhận bản sửa.

## Exit ticket

1. **Lỗi cả lô và lỗi một box:** lỗi một box chỉ có bằng chứng ở một đối tượng cụ thể; lỗi cả lô cần dấu hiệu lặp lại có hệ thống trên nhiều box/frame và số đo tương ứng. Với lo3, kết quả batch hiện là `L-NONE`; trong bốn mẫu vòng 2 có ba box E6 riêng lẻ và một E1, nhưng số mẫu này không đủ để kết luận lỗi hệ thống cho toàn lô. Bằng chứng sửa có thể kiểm lại: 183 box trước, 180 sau.
2. **Giữ hay hoàn tác sau phép sửa:** với pp_id 212, yaw đổi từ `5.1681 rad` sang `1.9917403289992308 rad`, còn tâm và ba kích thước giữ nguyên. Tôi giữ thay đổi hiện tại vì quan sát thấy hướng sau sửa khớp chiều xe; Hương đã kiểm tra độc lập đúng bản `lo3_fixed.json` (180 box) ở vòng 3; kết quả hai mẫu được ghi riêng trong nhật ký.
3. **Nếu còn 7 box đủ điều kiện QC:** chọn `Hold`, xem hết các box còn lại và ghi trường `qc_shortfall` trong `diagnosis.json` (ví dụ “Còn 7 box trong bán kính 50 m sau sửa”); ghi seed và lý do trong `decision.md`. Đây là quy tắc T6 của lab.

## Sau khi đối chiếu đáp án

Chưa điền: chờ đáp án/đối chiếu T7 để ghi điều tôi thay đổi hoặc tiếp tục giữ nguyên.
