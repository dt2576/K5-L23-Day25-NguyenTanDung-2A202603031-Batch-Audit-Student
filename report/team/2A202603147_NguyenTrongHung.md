# Báo cáo cá nhân Day 25 · Nguyễn Trọng Hùng · 2A202603147

Nhóm 01 · Lớp K5-L23 · Mã vai: **P5** (Đo công sửa Day 24 · T1, điều phối vòng T4, phản biện & tổng hợp slide/báo cáo nhóm T7–T8).
Các quan sát trực quan CVAT dưới đây do tôi trực tiếp thực hiện trên CVAT local (`D25-N01-T1-s05f45`, `D25-01-lo5`, `D25-01-lo4-fixed`); không tải ảnh camera hay dữ liệu LiDAR gốc lên GitHub.

## 1. Phần việc đã hoàn thành (T1 và T4)

- **T1 · Đo công sửa pre-label trên frame Day 24 (`s05f45`):** Hoàn thành và đã merge vào `main` (`PR #3`, `ket-qua/prelabel_report.md`). So sánh `pre-label → bản sửa` (Job 46): giữ 14, sửa 3, xóa 0, thêm 1, công sửa = `2,5` (tiết kiệm `86,1%` so với vẽ mới 18 box). Đối chiếu `Day 24 v1` (`r2_L5_T.csv`, 12 box): công sửa giảm từ `3,3` (tiết kiệm `72,5%`) xuống `2,8` (`thêm = 0`). Chạy `checks.py` Day 24 trên `local/t1_pre.csv`: bắt được `E2 (R_DAY)` ở `p8` (`pp_id=7`), bỏ sót sai class `E4` ở `p13` (`pp_id=12`) và xe bị thiếu `E5`.
- **T4 · Vòng 1 (`lo6`, 0 lượt mở):** Đọc `ket-qua/batch_report.json` và `ket-qua/flags.csv`, xác định ứng viên `L-Z` trên `Car` (`n=128`, lệch `+0,510 m`, `76,9%` lệch dương >`0,30 m`) và `Cyclist` (`n=59`, lệch `+0,670 m`, `71,4%` lệch dương >`0,30 m`), bàn giao P1 (`lo6_vong1.md`) cùng 4 mẫu đóng băng `seed="01:lo6"`.
- **T4 · Vòng 2 (`lo5`, 4 lượt mở `opened=Y`):** Mở đúng 4 mẫu theo `t4_candidates.json` (`seed="01:lo5"`): 3 box ma `E6` điểm thấp (`s01f18:p27`, `s02f33:p22`, `s05f19:p20`) và 1 box lệch tâm/góc đơn lẻ `E7` (`s04f13:p17`). Kết luận `L-NONE`, không sửa hàng loạt, không tạo `lo5_fixed.json`. Đã gửi `audit_log_p5_lo5.csv` (đã ghép vào `ket-qua/audit_log.csv`) và được P1 xác minh độc lập ở vòng 3 (`1 OK`, `1 E6`).
- **T4 · Vòng 3 (`lo4`, 2 lượt mở `opened=Y`):** Kiểm độc lập trên đúng `ket-qua/lo4_fixed.json` (168 box) bằng 2 mẫu mới khác frame (`seed="01:lo4"`, loại trừ 8 `pp_id` P4 đã mở): `s02f27:p5` (`pp_id=8`, Car — xe thật bị co nhỏ kích thước `E3`: `3,54×1,54×1,38 m` so với thân xe ~`3,85×1,74×1,80 m`) và `s03f52:p37` (`pp_id=677`, Car — box ma `E6`). Giữ nguyên `lo4_fixed.json`, gửi `audit_log_p5_lo4.csv` và `lo4_vong3.md` cho P3/P4 để theo dõi lỗi `E3` trên `lo4` ở bước QC T6.

## 2. Phiếu cá nhân · Day 25

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy / bằng chứng | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu (`s05f45`) | Pre-label tiết kiệm `72,5%–86,1%` công vẽ mới; công sửa `2,5` (so vẽ mới 18), kéo độ lệch với Day 24 v1 từ `3,3` xuống `2,8`. | `Car` gần `<30 m`, `pp_score ≥ 0,85` khớp rất sát; ngược lại `p8` (`pp_id=7`, `score=0,60`) bay cao ~`0,9 m` (`E2`), `p13` (`pp_id=12`) gán nhầm xe lớn thành `Car` (`E4`), `p14` (`pp_id=13`) là box ma ngay tâm xe thu dữ liệu. | Đã hoàn tất `ket-qua/prelabel_report.md` (PR #3). |
| Lô của tôi ở vòng 1 (`lo6`) | Cảnh báo sàng lọc **`L-Z`** ở `Car` và `Cyclist`; các rule `L-SIZE`, `L-XY`, `L-YAW` là `no_warning`. | `Car`: `median_base = -1,230 m` (lệch `+0,510 m`, margin peer `+0,469 m`, `76,9%` dương >`0,30 m`); `Cyclist`: lệch `+0,670 m`, `71,4%` dương >`0,30 m`; `Pedestrian` (`n=5`): cùng chiều dương `+0,608 m`. | Đã bàn giao P1 mở 4 mẫu kiểm trực quan vòng 2 (lưu ý P1 soi gặp 3 `E6` + 1 chưa rõ nên đề xuất Hold). |
| Lô của tôi ở vòng 2 (`lo5`) | **`L-NONE`** — không có lỗi hệ thống cả lô, giữ nguyên `prelabel.json` gốc (không tạo `lo5_fixed.json`). | 4/4 mẫu đóng băng `seed="01:lo5"`: `s01f18:p27` (`pp_id=380`), `s02f33:p22` (`pp_id=717`), `s05f19:p20` (`pp_id=467`) là box ma `E6`; `s04f13:p17` (`pp_id=440`) là `E7` đơn lẻ; các xe thật xung quanh khớp bình thường. | Đã gửi 4 dòng `audit_log.csv` cho P3; P1 đã xác minh vòng 3 khớp (`1 OK`, `1 E6`). |
| Lô của tôi ở vòng 3 (`lo4`) | Giữ nguyên `lo4_fixed.json` (168 box); các phép sửa lẻ của P4 không làm xấu chỉ số lô, **nhưng phát hiện bằng chứng trực quan `E3` (co nhỏ kích thước) trên xe thật**. | 2 mẫu mới trên `lo4_fixed.json` (`seed="01:lo4"`): `s02f27:p5` (`pp_id=8`, Car) bị bó nhỏ `3,54×1,54×1,38 m` cắt vào thân xe thật (~`3,85×1,74×1,80 m`); `s03f52:p37` (`pp_id=677`, Car) là box ma `E6`. `batch_report_sau_sua.json` vẫn ghi `134/134` (`100%`) Car ngoài Bảng 4.3. | Gửi 2 dòng `pass=3` cho P3 ghép `audit_log.csv` & `rechecked` trong `fix_log.csv`; chuyển cảnh báo `E3` cho P4 kiểm kỹ trong QC T6. |
| Một cảnh báo của script mà tôi cho là nhầm | Các cờ `E2` / `E3` / `E7` trên 3 mẫu `lo5` (`s01f18:p27`, `s02f33:p22`, `s05f19:p20`) không phải lỗi dịch chuyển/kích thước của xe thật. | Mở CVAT cho thấy cả 3 đều là **box ma (`E6`)** điểm tin cậy thấp (`0,17–0,27`), nhưng vì dính ≥ 5 điểm nền/vật xung quanh nên script không cắm `E6` mà báo nhầm `E2`/`E3`/`E7`. | Đưa vào Slide 3 (giới hạn script) và nhắc không suy lỗi cả lô từ cờ đơn lẻ chưa kiểm bằng mắt. |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa *(đưa vào Slide 4)* | Ở T1 (`s05f45`), `p13` (`pp_id=12`, `Car`, `score=0,45`) có kích thước `4,80×2,01×1,99 m` nằm trong Bảng 4.3 và không bị `checks.py` báo cờ nên ban đầu định giữ nguyên; xem kỹ trên point cloud & camera thấy là xe cỡ lớn (`Truck`/`Bus`) nên phải đổi class và kéo kích thước lên `7,70×2,32×3,16 m`. | Quan sát 3 góc nhìn Top/Side/Front và camera trên CVAT. | Đưa vào Slide 4 phần quyết định thay đổi của P5 (cùng bài học không sửa hàng loạt `lo5` dù `Car E7 = 75,6%`). |

**Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu (sau T7):**
*(Chờ Coach công bố đáp án ở T7 để đối chiếu và bổ sung trước mốc `submit-d25`.)*

## 3. Tổng hợp 6 lượt audit thực tế của P5

| Lô / pass | Frame | box_id | Class | pp_id | Mã / Mức | Phạm vi | opened / fixed | Ghi chú |
|---|---|---|---|---|---|---|---|---|
| lo5 / 2 | `s01f18` | `p27` | Car | 380 | `E6` / `chinh` | box | Y / N | `score=0.17`, box ma không có xe thật |
| lo5 / 2 | `s02f33` | `p22` | Cyclist | 717 | `E6` / `chinh` | box | Y / N | `score=0.27`, `z=+0.44 m`, box ma bay cao |
| lo5 / 2 | `s04f13` | `p17` | Car | 440 | `E7` / `chinh` | box | Y / N | Tâm lệch cụm điểm LiDAR, lệch góc/đáy đơn lẻ |
| lo5 / 2 | `s05f19` | `p20` | Car | 467 | `E6` / `chinh` | box | Y / N | Box ma không khớp vật thể thật |
| lo4 / 3 | `s02f27` | `p5` | Car | 8 | `E3` / `chinh` | box | Y / N | Xe thật bị co nhỏ kích thước (`3.54×1.54×1.38 m` vs ~`3.85×1.74×1.80 m`) |
| lo4 / 3 | `s03f52` | `p37` | Car | 677 | `E6` / `chinh` | box | Y / N | `score=0.30`, box ma không có xe thật |

## 4. Exit ticket

1. **Lỗi cả lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.**
   - **Khác biệt:** Lỗi một box (`E1`–`E8`) xảy ra rời rạc trên từng vật thể cụ thể (ví dụ 3 box ma `E6` điểm thấp ở `lo5` hay 1 box `E6` ở `lo4` `s03f52:p37`), là nhiễu tự nhiên của model nên ghi vào phiếu lỗi (T5) và không áp phép sửa hàng loạt. Ngược lại, **lỗi cả lô (`L-*`)** là sai lệch hệ thống, cùng chiều, lặp trên phần lớn box của cùng một class hoặc cả lô trên nhiều frame và lệch nổi bật so với các lô đối chiếu khác.
   - **Ví dụ và số đo xác minh:** Mã **`L-Z`** trên **`lo6`** (nguồn `ket-qua/batch_report.json`): lớp `Car` (`n = 128`, 6 frame trong 50 m) có `median(z − h/2) = -1,230 m`, lệch **`+0,510 m`** so với `REF_BASE = -1,74 m` (peer chỉ lệch `0,041 m`, margin `+0,469 m`), `median_ground_delta = +0,518 m` với **`76,9%`** (`90/117`) box đủ nền lệch dương `> 0,30 m` (tương tự ở `Cyclist`: `n = 59`, lệch `+0,670 m`, `71,4%` lệch dương `> 0,30 m`). Người khác chạy lại `src/batch_checks.py` trên `data/lo6` hoặc xem Side view các xe thật ở `lo6` có thể xác minh độc lập (cần tách riêng box ma `E6` khỏi xe thật trước khi chốt phạm vi sửa).

2. **Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**
   - **Bằng chứng giữ hay hoàn tác:** Giữ phép sửa khi (1) chỉ số mục tiêu trên toàn lô trong `ket-qua/batch_report_sau_sua.json` cải thiện và không làm xấu các chỉ số khác, và (2) người vòng 3 kiểm độc lập trên ít nhất 2 box mới (khác mẫu vòng 2, ưu tiên khác frame) xác nhận không phát sinh lệch mới. Nếu chỉ số xấu đi hoặc sinh lỗi mới trên mẫu xác minh thì phải hoàn tác và bỏ bản thử khỏi `ket-qua/`.
   - **Chỉ số trước/sau và cách xác minh:** Trên **`lo4`** (`ket-qua/batch_report.json` → `ket-qua/batch_report_sau_sua.json` sau 3 phép sửa lẻ của P4 ở `ket-qua/fix_log.csv`): `Car E2` giảm từ **`0,267` xuống `0,261`** (`n: 135 → 134`), `Cyclist E2` giảm từ **`0,467` xuống `0,448`** (`n: 30 → 29`), và `Car median_offset_norm` giảm từ **`0,146 m` xuống `0,128 m`**. Ở vòng 3, P5 xác minh độc lập bằng cách nạp đúng `ket-qua/lo4_fixed.json` (168 box) lên CVAT và mở 2 box mới khác frame không trùng 8 `pp_id` của P4 (`seed="01:lo4"`: `s02f27:p5` `pp_id=8` và `s03f52:p37` `pp_id=677`): xác nhận phép sửa lẻ của P4 không gây lỗi mới nên giữ bản `lo4_fixed.json`, đồng thời phát hiện `pp_id=8` bị co nhỏ kích thước (`E3`) để chuyển sang QC T6 kiểm định kỹ.

3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**
   - Nhóm chọn quyết định **`Hold`**, kiểm toàn bộ 7 box đủ điều kiện của lô đó (không lặp lại box cho đủ 8; phần thiếu so với tổng 60 box được bù ngẫu nhiên từ các lô khác), và ghi lý do vào trường **`qc_shortfall`** của lô đó trong **`ket-qua/diagnosis.json`** (kèm ghi rõ số thực tế và lý do trong `ket-qua/decision.md`). Lô thiếu mẫu này phải **giữ nguyên `Hold` đến khi nộp (`submit-d25`)**, không được đổi sang phán quyết khác trong `verdict_revised.json`.
