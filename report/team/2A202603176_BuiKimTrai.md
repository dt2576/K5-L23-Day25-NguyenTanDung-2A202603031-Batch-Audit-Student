# Báo cáo cá nhân Day 25 · Bùi Kim Trại · 2A202603176

Nhóm 01 · P3. Báo cáo này ghi lại phần việc đã có bằng chứng trong nhật ký và trao đổi của tôi. Tôi chưa ghi nhận kết quả T1 hoặc vòng 1 lo4; Hương đã gửi kết quả xác minh vòng 3 lo3 và tôi đã cập nhật nhật ký chung.

## Phần việc đã hoàn thành

- T4 vòng 2, lo3: mở bốn mẫu đã đóng băng, ghi vào `ket-qua/audit_log.csv`; ba box E6 không có đối tượng thật đã được xóa, một box Cyclist E1 được chỉnh yaw do hướng ngược với xe. Bản `lo3_fixed.json` được đối chiếu với pre-label: 183 box ban đầu, còn 180; chỉ ba box bị xóa và yaw của pp_id 212 thay đổi.
- T4 vòng 3, lo3: Hương xác minh hai mẫu trên task 50, khớp `lo3_fixed.json` có 180 box. pp_id 459 là box ma E6 mức chinh; pp_id 223 chưa đủ bằng chứng xác nhận E6 do chỉ có 17 điểm LiDAR ở khoảng 30,5 m. Hương đề xuất Hold vì lo3 vẫn còn box ma; ghi nhận đây là khuyến nghị, chưa phải quyết định cuối của nhóm.
- T4 vòng 3, lo4: Hùng xác minh đúng `lo4_fixed.json` 168 box trên hai mẫu đã đóng băng: pp_id 8 là xe thật nhưng box co nhỏ (E3 mức chinh); pp_id 677 là box ma (E6 mức chinh). Tôi đã ghép hai dòng P5 và cập nhật ba ghi chú `rechecked` trong `fix_log.csv`; không thay đổi JSON. Hùng chuyển E3 cho P4 kiểm tra trong QC T6 và lưu ý rủi ro pp_id 268 bị xóa nhầm cần xem ở QC.
- T4 vòng 3, lo1/lo2: đã mở các mẫu đã chốt. Ở lo1, pp_id 805 chưa đủ bằng chứng xác nhận lỗi nên giữ nguyên; pp_id 931 được đổi từ Car thành Bus và chỉnh box trong CVAT. Ở lo2, CVAT-8237 được chỉnh tâm Y và chiều rộng, sau đó tôi kiểm tra lại và xác nhận box bao hết vật thể, đáy sát mặt đường; CVAT-8170 đạt và không sửa. Kết quả đã ghi trong `audit_log.csv`, các thay đổi trong `fix_log.csv`, và JSON sau sửa cho lo1/lo2.
- T5: hoàn thành `ket-qua/model_defect_report.md` và ba defect ticket `TK-1` đến `TK-3`; báo cáo được cập nhật theo bằng chứng T4 mới nhất.
- Nhật ký sửa: đã điền yaw trước/sau cho pp_id 212 trong `ket-qua/fix_log.csv`.
- Tổng hợp nhật ký: đã ghép 2 lượt P5 vòng 3 lo4 vào `audit_log.csv` và ghi kết quả P5 kiểm vào ba dòng lo4 của `fix_log.csv`; giữ nguyên `lo4_fixed.json` 168 box. Báo cáo Quang cho biết P2 có 10 lượt mở chưa có dòng chi tiết trong CSV; cần xin dữ liệu để đối chiếu và chốt ngân sách, tạm dừng mở thêm box.

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy / bằng chứng | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Chưa ghi nhận | Chưa có ghi chú T1 cá nhân trong tài liệu hiện có | Bổ sung kết luận và số đo từ ghi chú T1 của tôi |
| Lô vòng 1 · lo4 | Chưa ghi nhận | Chưa có bằng chứng audit vòng 1 của tôi trong nhật ký hiện tại | Bổ sung kết quả từ lượt thực tế |
| Lô vòng 2 · lo3 | E6 ở pp_id 920, 548, 51; E1 hướng ở pp_id 212 | Không thấy xe tại các camera/point cloud với 920 và 51; 548 phủ lên cây và không thấy Cyclist; 212 có Cyclist thật, tâm/đáy/kích thước phù hợp nhưng yaw ngược | Hương đã xác minh bản 180 box ở vòng 3: pp_id 459 là E6 mức chinh; pp_id 223 chưa xác nhận E6 do mật độ điểm có thể bình thường. Đã ghi hai lượt vào audit log; Hương đề xuất Hold, chờ nhóm chốt quyết định |
| Lô vòng 3 · lo1, lo2 | Đã hoàn tất các mẫu đã đóng băng | lo1 s03f49/pp_id 805 chưa đủ bằng chứng nên không sửa; lo1 s05f39/pp_id 931 được đổi Car→Bus và chỉnh hình học; lo2 s04f12/CVAT-8237 được tăng rộng và dịch tâm Y, tôi kiểm tra lại xác nhận box bao vật thể; lo2 s01f44/CVAT-8170 đạt | Hương đã xác minh độc lập lo3 và kết quả đã vào nhật ký; tiếp tục cập nhật nhật ký chung khi nhận kết quả các lô khác |
| Một cảnh báo của script mà tôi cho là nhầm | Chưa kết luận | Tôi chưa ghi nhận một cảnh báo cụ thể là false positive trong phần việc này | Chọn một cảnh báo, đối chiếu camera và LiDAR rồi ghi bằng chứng |
| Một box định giữ nhưng xem kỹ phải sửa | pp_id 212 cần chỉnh yaw | Xe thật có mặt; các kích thước và vị trí phù hợp nhưng hướng box ngược chiều xe | Đã sửa yaw; vòng 3 cần xác nhận phiên bản sau sửa |

## Điều tôi đổi hoặc còn phân vân sau khi tự đối chiếu

Ban đầu tôi cho rằng pp_id 212 chỉ cần giữ nguyên vì tâm, đáy và kích thước phù hợp. Khi kiểm tra lại hướng xe, tôi phát hiện yaw ngược và đã chỉnh lại. Tôi chờ Hương xác minh độc lập để xác nhận bản sửa.

## Exit ticket

1. **Lỗi cả lô và lỗi một box:** lỗi một box chỉ có bằng chứng ở một đối tượng cụ thể; lỗi cả lô cần dấu hiệu lặp lại có hệ thống trên nhiều box/frame và số đo tương ứng. Với lo3, kết quả batch hiện là `L-NONE`; trong bốn mẫu vòng 2 có ba box E6 riêng lẻ và một E1, nhưng số mẫu này không đủ để kết luận lỗi hệ thống cho toàn lô. Bằng chứng sửa có thể kiểm lại: 183 box trước, 180 sau.
2. **Giữ hay hoàn tác sau phép sửa:** với pp_id 212, yaw đổi từ `5.1681 rad` sang `1.9917403289992308 rad`, còn tâm và ba kích thước giữ nguyên. Tôi giữ thay đổi hiện tại vì quan sát thấy hướng sau sửa khớp chiều xe; Hương đã kiểm tra độc lập đúng bản `lo3_fixed.json` (180 box) ở vòng 3; kết quả hai mẫu được ghi riêng trong nhật ký.
3. **Nếu còn 7 box đủ điều kiện QC:** chọn `Hold`, xem hết các box còn lại và ghi trường `qc_shortfall` trong `diagnosis.json` (ví dụ “Còn 7 box trong bán kính 50 m sau sửa”); ghi seed và lý do trong `decision.md`. Đây là quy tắc T6 của lab.

## Sau khi đối chiếu đáp án

Chưa điền: chờ đáp án/đối chiếu T7 để ghi điều tôi thay đổi hoặc tiếp tục giữ nguyên.
