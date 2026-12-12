# Báo cáo cá nhân Day25 · Hoàng Thu Hương · 2A202603143

Nhóm N01 · P4 (QC). Báo cáo tiến độ theo `ngay-25/phieu-ca-nhan.md`, chưa phải xác nhận hoàn tất lab. Kết quả trực quan do Hoàng Thu Hương trực tiếp quan sát CVAT local (task 48 `D25-N01-lo4`) và cung cấp; AI hỗ trợ đối chiếu số liệu tổng hợp, dựng tệp JSON/CSV và viết báo cáo, không quan sát point cloud, ảnh camera hay dữ liệu VF. Chưa có thông tin đáp án T7.

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy / bằng chứng | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Không phải phần của P4 (T1 do P5 thực hiện, đã merge qua PR #3) | Không dùng số liệu T3 thay bằng chứng đo công T1 | Dùng `prelabel_report.md` khi QC để đối chiếu công sửa |
| Lô của tôi ở vòng 1 · lo5 | Đã phân tích báo cáo T3: lo5 không đạt đủ điều kiện cảnh báo cả lô (L-NONE); điều này chưa chứng minh lo5 sạch | 182/182 box trong 50 m, 6 frame; Car E7 93/99 box đủ điểm nhưng vector trung vị chỉ 0,0136 m (các hướng triệt tiêu); Cyclist E2 36,7% nhưng lệch dương/âm 18,4%/18,4%; Pedestrian 10 box, không đủ mẫu | Bàn giao P5 theo `local/huong/lo5_vong1.md`; Pedestrian lệch nền lo5 0,49 m, lo6 0,87 m, các lô khác ≤0,17 m — chưa đều giữa các lô để kết luận lỗi model chung, P3 xem cho T5 |
| Lô của tôi ở vòng 2 · lo4 | Sửa từng box theo audit_plan mục 8, không sửa cả lô: xóa 2 box ma (pp_id 268, 633), dịch 1 box trượt (pp_id 739, 0,38 m); pp_id 889 xác nhận trượt nhưng chưa sửa | 4 box mẫu soi trong CVAT task 48: box 268 không xác định được vật lẫn mặt đường ở ~38 m, 35 điểm trong box, đáy cao hơn nền 0,88 m; box 633 lơ lửng, đáy cao hơn nền 1,73 m; box 739 trượt khỏi xe, lệch tâm 1,08 m với 184 điểm; box 889 lệch 0,59 m. Sau sửa lo4 vẫn L-NONE; Car E2 0,267→0,261, lệch tâm trung vị 0,146→0,128 m | P5 xác minh ≥2 box khác trên task 49 (bản sửa 168 box); box 889 và 9 ứng viên box ma còn lại chuyển vòng 3/QC và phiếu T5 |
| Lô của tôi ở vòng 3 · lo3 | Chưa làm, chờ P3 xong vòng 2 lo3 | 4 box P3 đã mở: s03f14:p18, s03f45:p5, s05f12:p12, s05f24:p30 | Chọn ≥2 box khác 4 box đó, soi trên task lo3 gốc ở máy giữ task, đối chiếu ngân sách với P3 trước khi mở |
| Một cảnh báo của script mà tôi cho là nhầm | H2 (L-SIZE) lo4 Car không bật dù 100% Car ngoài Bảng 4.3 — đây là chỗ script bỏ sót, không phải cảnh báo nhầm; tôi cho cần ghi nhận như ca bỏ sót | Trung vị L/W/H lo4 = 3,54/1,49/1,27 m so peer 4,04/1,74/1,50 m (lệch 12,4/14,4/14,8%, cạnh cao nhất 14,81% dưới ngưỡng 15% của H2); hai điều kiện khác của H2 đều đạt | P1 ghi vào script_note mục 3; P4 cân nhắc Hold lo4 ở T6; không nới ngưỡng theo audit_plan mục 8 của P2 |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | s02f06:p28 (pp_id 268): ban đầu nghiêng giữ vì "không xác định được vật"; soi kỹ thấy 35 điểm trong box là bất thường cho box trống, đáy cao hơn nền 0,88 m → đánh E6 nang và xóa trong bản sửa | Camera frame 0 chưa xem — chưa chắc chắn 100% | Vòng 3/QC xem lại camera frame 0; nếu hóa ra có người đạp xe thì đây là lỗi xóa nhầm (E5) do tôi |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: chưa đối chiếu đáp án (chưa tới T7). Trong phiên, tôi đã đổi cách xác nhận box ma: từ "ít điểm / nhìn lạ" sang yêu cầu đủ hai dấu — không xác định được vật bằng điểm LiDAR lẫn camera — vì một box xóa nhầm tạo ra lỗi E5 nặng hơn box ma để nguyên. Box 268 vẫn nằm trong mức rủi ro này vì camera chưa xem.

## Công việc T4 vòng 2 lo4 và bằng chứng định lượng

Nguyên tắc sửa theo audit_plan mục 8 (P2): lo4 Car không đủ điều kiện scale hàng loạt (H2 định lượng chưa đạt, tối đa 14,81% < 15%); Car nhỏ thật là phản chứng cho việc scale; chỉ sửa box có bằng chứng soi trực tiếp. Không sửa `data/lo4/prelabel.json` (mốc đối chiếu); bản sửa dựng từ pre-label gốc, chỉ áp các sửa đã soi.

Số liệu trước/sau chạy `src/batch_checks.py --fixed` (output trong `local/`, chưa tạo `batch_report_sau_sua.json` vì còn các lô khác):

| Chỉ số lo4 | Trước sửa | Sau sửa |
| --- | ---: | ---: |
| Số box (≤50 m) | 170 | 168 |
| Cờ lô | L-NONE | L-NONE |
| Car E2 rate | 0,267 | 0,261 |
| Car lệch tâm trung vị | 0,146 m | 0,128 m |
| Cyclist E2 rate | 0,467 | 0,448 |

Không chỉ số nào xấu đi. Ba phép sửa ghi trong `ket-qua/fix_log.csv`, cột `rechecked` = "chờ P5 vòng 3" vì chưa có xác minh độc lập.

## Lượt audit thực tế của P4

Nguồn quan sát: tôi trực tiếp kiểm tra trên CVAT local, task 48, job 48. AI không mở box. Nhật ký đã ghi vào `ket-qua/audit_log.csv` (commit `223ce1c`, PR #7 chờ merge). Một box mở nhầm vẫn là một lượt — 4 dòng "ngoài mẫu" ghi trung thực trong audit_log, không đưa vào `lo4_fixed.json`.

| Lô / pass | Frame | box_id | Class | pp_id | Kết quả | opened / fixed |
| --- | --- | --- | --- | --- | --- | --- |
| lo4 / 2 | s02f06 | p28 | Cyclist | 268 | E6 nang | Y / Y (xóa) |
| lo4 / 2 | s02f27 | p7 | Car | 739 | E7 chinh | Y / Y (dịch 0,38 m) |
| lo4 / 2 | s04f07 | p8 | Car | 633 | E6 nang | Y / Y (xóa) |
| lo4 / 2 | s05f09 | p20 | Car | 889 | E7 chinh | Y / N (chưa sửa) |
| lo4 / 2 | s02f06 | p27 | Car | 777 | chạm nhầm, không đưa vào bản sửa | Y / N |
| lo4 / 2 | s02f06 | p5 | Car | 976 | chạm nhầm, không đưa vào bản sửa | Y / N |
| lo4 / 2 | s02f06 | p23 | Car | 988 | chạm nhầm, không đưa vào bản sửa | Y / N |
| lo4 / 2 | s05f09 | p10 | Car | 775 | chạm nhầm, không đưa vào bản sửa | Y / N |

Tổng P4: 8 lượt pass=2 lo4; 2 E6 nang, 2 E7 chinh, 4 lượt chạm nhầm ngoài kế hoạch. lo4 vượt mức kế hoạch 6 lượt (4 vòng 2 + 2 vòng 3): đang 8, sẽ 10 sau vòng 3 của P5 — đã đề nghị P3 + P2 ghi "thay đổi" và chuyển dự phòng theo audit_plan mục 4. Tìm box bằng pp_id, không dùng p<n> làm Object ID trong CVAT (p<n> đổi sau xóa box).

## Bàn giao lo5 cho P5 (vòng 2)

Theo `local/huong/lo5_vong1.md`: không có cảnh báo cả lô đủ điều kiện; không có căn cứ sửa hàng loạt. 4 box mẫu lo5 đã chốt trong manifest T4 (seed `01:lo5`, đã đối chiếu 24/24 với P1). P5 soi trên task lo5 gốc ở máy giữ task; mỗi lần mở báo P3 ghi `opened=Y`, reviewer P5. Không tạo `lo5_fixed.json` khi chưa đủ bằng chứng.

## Bàn giao lo4 cho P5 (vòng 3)

Xác minh ≥2 box khác 8 box đã mở, trên task 49 `D25-N01-lo4-fixed` (nạp đúng `ket-qua/lo4_fixed.json`, 168 box). Không dùng task 48 (còn chỉnh sửa nhầm chưa hoàn tác trong CVAT). Kiểm riêng: box 889 (pp_id 889) chưa sửa; camera frame 0 cho box 268 nếu còn nghi; cột `rechecked` trong fix_log điền sau khi xác minh. Nếu số chỉ số xấu đi hoặc phát sinh lỗi mới → hoàn tác theo quy trình (bản thử ở `local/`).

## Hạn chế script và lỗi model cần bàn giao (cho T5 của P3)

- 155/170 box lo4 có ít nhất một mã ứng viên; E7 101 box trên 6 frame nhưng vector trung vị 0,146 m — lỗi rải rác nhiều hướng, không phải một phép dịch chung. E6 lo4: 9 ứng viên trên 4 frame (~5%), frame 0 đông nhất (3 box).
- Car lo4 nhỏ đều cả 3 cạnh so peer (12,4/14,4/14,8%) — nghi lỗi model riêng của lo4, cần đưa vào phiếu lỗi/báo cáo model; chưa đủ điều kiện H2 nên không sửa hàng loạt.
- Pedestrian mọi lô thiếu mẫu (5–13 box); lệch nền trung vị lo5 0,49 m, lo6 0,87 m, các lô khác ≤0,17 m — chưa đều để kết luận lỗi model chung.
- E4/E5/E8 chưa được đo trong T3; các cờ E1/E6 là ứng viên, không phải lỗi đã xác nhận.

## Exit ticket

1. Lỗi một box là lỗi cục bộ; lỗi cả lô cần cùng kiểu sai trên đủ mẫu/class/frame và rõ hơn đối chiếu liên lô. Ví dụ từ lo4: 98/135 Car có cờ E7 nhưng vector lệch trung vị chỉ 0,146 m (so peer 0,167 m) — nhiều box lệch nhưng không cùng một hướng, nên H3 không cảnh báo L-XY; trong khi Car lo4 nhỏ đều cả 3 cạnh (peer lệch 12,4/14,4/14,8%) mới là dấu hiệu hệ thống, dù vẫn dưới ngưỡng 15% của H2. Số đo xác minh: so trung vị chỉ số của lô với trung vị 5 lô còn lại cùng class (leave-one-lot-out, trọng số lô bằng nhau), kèm n ≥ 20 box trên ≥ 3 frame.
2. Sau một phép sửa, bằng chứng giữ hay hoàn tác là: (a) chỉ số mục tiêu không xấu đi — ví dụ lo4 sau xóa 2 box ma và dịch 1 box: Car E2 0,267 → 0,261, lệch tâm trung vị 0,146 → 0,128 m, lo vẫn L-NONE; (b) không có thay đổi ngoài phạm vi khai báo — dựng `lo4_fixed.json` từ pre-label gốc và kiểm từng pp_id, chỉ 3 box thay đổi đúng ý; (c) người vòng 3 xác minh ≥ 2 box khác các box đã dùng để sửa — cột `rechecked` trong fix_log chỉ điền sau bước này. Xấu đi hoặc phát sinh lỗi mới trên mẫu → hoàn tác, bản thử đưa ra khỏi ket-qua.
3. Xem hết 7 box đủ điều kiện, chọn **Hold** cho lô đó, ghi `qc_shortfall` vào mục lô trong `ket-qua/diagnosis.json` kèm số thực tế và lý do trong `decision.md`; không bù bằng cách lặp box của lô đó; có thể lấy thêm mẫu ở lô khác để đủ tổng 60 nếu có thể. Hold/Rework cần `root_cause` hợp lệ (nhãn / model / cảm biến / quy trình). Sau sửa, `qc_sample.py` được rút lại ra tệp khác nếu lô thay đổi, xem lại rồi mới thay `qc.csv`.

## Sau T7

Chưa nhận đáp án Coach; chưa ghi điều bỏ sót hoặc thay đổi kết luận sau công bố. Các kết luận trên là sàng lọc và quan sát vòng 2, chưa phải quyết định T6. Quyết định lo4 (Release/Hold/Rework) thuộc `diagnosis.json` do P4 điền sau khi đủ dữ liệu QC.
