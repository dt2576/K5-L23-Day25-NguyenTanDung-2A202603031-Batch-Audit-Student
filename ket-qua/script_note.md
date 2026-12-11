# Ghi chú script T3 · P1 · Nhóm 01

## Phạm vi và trạng thái

Thực hiện trên nhánh feat/p1-t3, dùng audit_plan.md đã merge. Không sửa kế hoạch, dữ liệu gốc hay tệp P2–P5; không truy cập CVAT, không sửa lô và không ghi lượt mở. Mọi kết quả là sàng lọc, không phải lỗi đã xác nhận hoặc phán quyết Release/Hold/Rework. Không đổi ngưỡng sau khi xem baseline/kết quả.

Chỉ lấy box có hypot(x,y) <= 50 m. Giữ ID p<n> theo vị trí trong frame gốc, không đánh lại ID sau lọc. Báo cáo lưu danh sách {lot, flag, type, evidence}; một lô có thể có nhiều hàng cảnh báo. L-NONE chỉ nghĩa không có rule đạt đầy đủ điều kiện, không chứng minh lô sạch. Trong evidence.classes, mỗi rule có candidate / no_warning / insufficient_evidence và lý do cụ thể. Class ít mẫu không biến thành kết luận không lỗi.

## Công thức và điều kiện

- Mẫu đủ cho một class: >=20 box trên >=3 frame. Với phép đo cần ground/điểm/PCA, cũng yêu cầu >=20 mẫu hợp lệ trên >=3 frame để tránh suy cả lô từ vài box. Đây là cách triển khai bảo thủ của điều kiện đủ mẫu, không phải ngưỡng được suy từ dữ liệu. Báo cáo n, số frame hợp lệ, số bị loại và độ phủ riêng.
- H1 L-Z: base=z-h/2; d=median(base)-REF_BASE. Đồng thời |d|>0,30 m, tỷ lệ ground residual base-ground cùng dấu với d và có độ lớn >0,30 m >=60%, và |d|-median(|d_peer|)>=0,20 m. Ground dùng percentile 5 của vành footprint mở rộng 4 m; cần >=12 điểm trong vành và >=12 điểm quanh mức nền [-0,10;+0,15] m. Thiếu ground/đối chiếu đủ mẫu => insufficient_evidence. Các lô đối chiếu H1 cũng phải đủ ground; đó là bộ lọc độ tin cậy bảo thủ.
- H2 L-SIZE: tỷ lệ box có ít nhất một cạnh ngoài Bảng 4.3 >=60%; tồn tại cùng một cạnh có trung vị ngoài khoảng chuẩn và |median_edge/peer_edge-1|>0,15. Tất cả điều kiện phải đồng thời đạt. Không tự kết luận Bus/Truck khi ít mẫu/thiếu đối chiếu.
- H3 L-XY: chỉ box có >=20 điểm trong cuboid xoay. Vector v=mean(points_xy)-box_center_xy; tỷ lệ ||v||>0,30 m >=60%; V=(median(vx),median(vy)), ||V||>0,30 m và ||V||-median(||V_peer||)>=0,20 m. Dùng vector trung vị trước khi lấy norm, tránh coi các lệch ngược hướng triệt tiêu là cùng một phép dịch.
- H4 L-YAW: PCA trên covariance XY của điểm trong box, >=20 điểm. Trục đủ tin cậy khi lambda_max>=0,04 m² (độ trải chuẩn >=0,20 m) và lambda_max/max(lambda_min,1e-12)>=3. Sai lệch trục |((theta-yaw+pi/2) mod pi)-pi/2|; đề xuất mẫu nếu >30° ở >=60% mẫu đủ tin cậy, đủ số box/frame. Các ngưỡng chất lượng PCA được chọn trước chạy thực tế, không điều chỉnh theo lô. PCA không phân biệt đầu/đuôi, yaw và yaw+pi có cùng trục; không tự xoay box. Chỉ xác nhận L-YAW sau camera theo audit plan: >90° trên >=3 box ở >=3 frame, người vòng 3 kiểm lại.
- T3 bổ sung: Cyclist so Car gần nhất trong cùng frame, khoảng cách ngang <=8 m; báo tỷ lệ góc có hướng >135° trong số Cyclist có Car đối chiếu và số không có hàng xóm. Đây là ứng viên E1, không xác nhận xe đi sai hướng. Hướng dẫn T3 còn yêu cầu ít nhất hai lần xem camera; điều kiện xác nhận cuối theo audit plan nghiêm hơn.
- Phân bố yaw: histogram 8 khoảng cố định trên [0,2pi), so với trung vị histogram các lô khác rồi chuẩn hóa; ghi total variation = 0,5*sum(abs(p-q)). Kế hoạch không quy định ngưỡng số cho “khác rõ”, nên chỉ số này để người review, không tự thêm cutoff hoặc kích hoạt L-YAW từ histogram.

## Đối chiếu liên lô

Leave-one-lot-out, cùng class: loại chính lô đang xét; chỉ dùng lô có >=20 box trên >=3 frame. Lấy trung vị các chỉ số từng lô, mỗi lô có trọng số bằng nhau, không gộp box khiến lô đông mẫu lấn át. H1 dùng lô đủ ground; H3 dùng lô đủ điểm; H2 dùng trung vị từng cạnh. Danh sách peer và giá trị/margin được lưu trong từng rule.

Peer không phải ground truth. Nếu đa số lô cùng lệch thì độ nổi bật giảm: không tự gán lỗi riêng cho một lô. shared_model_review đánh dấu tình huống Z tương tự ở nhóm đối chiếu để xem xét lỗi model chung; đó cũng chưa phải kết luận nguyên nhân gốc. Bias chung của LiDAR/PCA/ground có thể còn tồn tại dù không có cảnh báo.

## Cờ box và tỷ lệ theo mã E

E2: |base-ground|>0,30 m. E3: có cạnh ngoài Bảng 4.3 (đúng định nghĩa README; khác starter nới biên thêm 15%). E7: norm vector tâm điểm >0,30 m với >=20 điểm. E1: chỉ dấu Cyclist/Car >135°. E6: <5 điểm, chỉ ứng viên kiểm tra, không khẳng định box ma. E4/E5/E8 chưa được đo; số 0 trong e_counts không có nghĩa đã xác minh không lỗi. Một box có nhiều mã; tổng dòng flags.csv không phải số box lỗi duy nhất. axis_fraction và median_axis_error_deg được ghi riêng, không gán sai lệch trục 30° thành E1 đã xác nhận.

Tỷ lệ E dùng tổng box trong class làm mẫu số; luôn đọc cùng ground_coverage, points_coverage, car_neighbor_n và số mẫu bị loại. Báo cáo có trung vị LWH/base/ground residual/độ lệch trục, trung vị số điểm, vector XY, tỷ lệ ngoài bảng và tỷ lệ từng mã.

## Lấy mẫu T4 (chỉ local)

local/p1/t4_candidates.json chứa danh sách ứng viên xếp hạng, 4 box dự kiến mỗi lô và SHA256 nhãn nguồn/script. Không có tọa độ thô và không ghi lượt đã mở. Script từ chối ghi đè manifest khác nội dung để tránh chọn lại sau xem trực quan.

Điểm xếp hạng là max độ lệch chuẩn hóa: E2=|residual|/0,30; E7=norm/0,30; PCA=axis_error/30; E1=angle/135; E3=max(low/edge,edge/high); E6=5/max(1,npoints). Đây là thước ưu tiên lấy mẫu, không phải xác suất lỗi. Chọn box mạnh nhất, box mạnh thứ hai ưu tiên khác frame rồi khác class; phần còn lại lấy ngẫu nhiên không trùng. Sắp đầu vào (frame,box_id), random.Random("01:"+lot). Nếu không có cờ chọn 4 ngẫu nhiên, ưu tiên frame khác khi có thể. Nếu thiếu ứng viên lấy hết và ghi shortfall; không mở bù tự động.

## Kiểm thử và chạy

19 test tổng hợp trong local/p1/test_t3.py PASS trước phân tích thực tế: dữ liệu sạch, Z, LWH, XY, PCA lệch trục, yaw pi không đổi trục, thiếu ground, ít điểm, class hiếm, thiếu frame, nhiều lô cùng lệch, thiếu đối chiếu, vector triệt tiêu, biên ngưỡng/độ phủ, trọng số lô bằng nhau, lấy mẫu ổn định/không trùng, hình học PCA/centroid/hàng xóm, PCA đẳng hướng bị loại, pipeline BIN/JSON có nhiều cảnh báo và loại box >50 m. Test/fixtures và log chỉ trong local/p1. Không dùng VF làm fixture hoặc điều chỉnh test để ép lô thực tế đạt cờ.

Lệnh tái lập (dùng Python của .venv):

```powershell
python local/p1/test_t3.py
python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv --samples local/p1/t4_candidates.json
python -m labkit --checkpoint script
git diff --check
git status --short
```

## Tổng hợp chạy sáu lô

| Lô | Trong 50 m / gốc | Cảnh báo lô | E1 | E2 | E3 | E6 | E7 |
|---|---:|---|---:|---:|---:|---:|---:|
| lo1 | 219/220 | L-NONE | 9 | 90 | 68 | 18 | 130 |
| lo2 | 114/145 | L-XY | 0 | 15 | 45 | 1 | 68 |
| lo3 | 183/183 | L-NONE | 7 | 47 | 57 | 4 | 110 |
| lo4 | 170/170 | L-NONE | 3 | 52 | 138 | 9 | 101 |
| lo5 | 182/182 | L-NONE | 3 | 61 | 49 | 10 | 96 |
| lo6 | 192/192 | L-Z | 10 | 135 | 65 | 8 | 101 |

Tổng 1.060/1.092 box, loại 32 ngoài 50 m, 36 frame nguồn. 1.510 dòng ứng viên box-code (có thể trùng box giữa các mã). Mỗi lô chọn đủ 4 box dự kiến, tổng 24; chưa mở box nào.

| Lô/class | Ground hợp lệ/n | >=20 điểm/n | PCA tin cậy/n |
|---|---:|---:|---:|
| lo1/Car | 131/141 | 103/141 | 83/141 |
| lo1/Cyclist | 67/69 | 58/69 | 49/69 |
| lo1/Pedestrian | 9/9 | 3/9 | 1/9 |
| lo2/Car | 55/61 | 53/61 | 34/61 |
| lo2/Truck | 6/8 | 8/8 | 6/8 |
| lo2/Bus | 2/2 | 2/2 | 2/2 |
| lo2/Cyclist | 28/30 | 25/30 | 22/30 |
| lo2/Pedestrian | 13/13 | 8/13 | 0/13 |
| lo3/Car | 130/138 | 116/138 | 90/138 |
| lo3/Cyclist | 37/38 | 37/38 | 36/38 |
| lo3/Pedestrian | 7/7 | 4/7 | 1/7 |
| lo4/Car | 128/135 | 107/135 | 79/135 |
| lo4/Cyclist | 30/30 | 29/30 | 27/30 |
| lo4/Pedestrian | 5/5 | 2/5 | 1/5 |
| lo5/Car | 114/123 | 99/123 | 75/123 |
| lo5/Cyclist | 49/49 | 47/49 | 47/49 |
| lo5/Pedestrian | 10/10 | 7/10 | 2/10 |
| lo6/Car | 117/128 | 108/128 | 81/128 |
| lo6/Cyclist | 56/59 | 54/59 | 47/59 |
| lo6/Pedestrian | 5/5 | 3/5 | 0/5 |

lo2 L-XY do Car; lo6 L-Z do Car và Cyclist. Pedestrian tất cả lô, Bus/Truck lo2 thiếu số mẫu để kết luận cả lô. Chi tiết tỷ lệ và margin nằm trong batch_report.json; không loại các class hiếm khỏi báo cáo.

## So với baseline và việc cần kiểm tra trực quan

Baseline chỉ H1 placeholder >0,25 m, tối thiểu 5 box: L-Z ở lo1/lo3/lo4/lo6, không cờ ở lo2/lo5. Bản mới chỉ còn L-Z lo6, thêm L-XY lo2; lo1/lo3/lo4/lo5 không có cảnh báo cả lô đủ điều kiện. Đây là thay đổi phép sàng lọc, chưa chứng minh precision/recall hoặc xác nhận baseline sai.

Baseline có 516 dòng cờ; bản mới 1.510 do thêm E1/E7 và đổi E3 sang biên Bảng 4.3 theo README. Không so hai con số như số lỗi đã xác nhận. lo1/lo4 Cyclist có độ lệch REF_BASE nhưng tỷ lệ ground cùng dấu chỉ khoảng 46,3%/43,3%, dưới 60%. lo3 Pedestrian ít mẫu. lo4 Car 100% ngoài bảng nhưng không cạnh trung vị nào đồng thời lệch >15% so peer, nên H2 không kích hoạt; giữ nguyên ngưỡng, không nới để ép phát hiện.

Cần kiểm CVAT: xác nhận dấu/độ lệch XY ở lo2 và độ cao lo6; xem các Car lo4 ngoài bảng, các Cyclist nghi ngược hướng và ứng viên ít điểm. Camera cần để phân biệt đầu/đuôi, xe quay đầu thật và hướng lưu thông khác nhau. Cụm điểm chỉ phủ một mặt, occlusion, góc quét/mật độ, nền dốc/đồ vật trong vành nền có thể gây cờ nhầm. PCA trục dài không bảo đảm trục thân xe thật và có thể bỏ sót yaw pi. Chưa ghi bất kỳ trường hợp cờ đúng/nhầm đã được người kiểm.

Chỉ dự kiến commit src/batch_checks.py, ket-qua/batch_report.json, ket-qua/flags.csv, ket-qua/script_note.md. Không commit local/p1; không tự commit/push/merge.

## Kết quả kiểm tra cuối

- Python compile PASS; bytecode kiểm tra lưu local/p1/batch_checks.syntax.pyc.
- 19/19 test tổng hợp PASS (local/p1/synthetic_tests.txt).
- Phân tích đủ lo1–lo6 PASS; 909 box có ít nhất một ứng viên E, tổng 1.510 dòng box-code. Đây không phải số lỗi thực tế.
- Manifest lấy mẫu: 24 box, không trùng trong từng lô, opened_count=0; SHA256 nhãn nguồn và script khớp.
- 80 đánh giá class × rule: 45 no_warning, 32 insufficient_evidence, 3 candidate (lo2 Car L-XY; lo6 Car/Cyclist L-Z).
- python -m labkit --checkpoint script PASS, exit 0. Lần đầu terminal cp1258 không in được tiếng Việt; chạy lại với PYTHONIOENCODING=utf-8 đạt, không sửa labkit.
- git diff --check PASS. git status --short chỉ có 4 đầu ra P1 dự kiến; chưa stage/commit/push/merge.
