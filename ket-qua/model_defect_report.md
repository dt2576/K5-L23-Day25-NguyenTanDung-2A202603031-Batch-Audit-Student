# Báo cáo lỗi model · Nhóm 01

## 1. Tóm tắt

T3 sàng lọc 1.060 box trong bán kính 50 m, trên 36 frame của sáu lô. Trước sửa có 1.510 dòng cờ E trên 909 box; sau P1 chạy lại trên bản cuối còn 1.496 dòng, giảm 14 cờ. Đây là số cờ sàng lọc, không phải số lỗi đã xác nhận hoặc số lỗi đã sửa. `audit_log.csv` ghi đủ 40/40 lượt theo lô và reviewer, gồm 10 lượt P2 từ báo cáo Quang; ngân sách đã hết. Các trường level/code để trống khi reviewer chưa xác nhận. Ở lo3, nhóm đã xóa ba box E6 và chỉnh hướng một Cyclist E1; batch check sau lần sửa đó còn 1.507 dòng cờ trên 906 box và không kích hoạt rule lỗi cấp lô (`L-NONE`). Kết quả batch-level này không phủ định lỗi box được xác nhận sau đó: Hương xác minh thêm một box E6 mức chinh ở vòng 3. P3 đã hoàn tất các mẫu vòng 3 lo1/lo2; không có cơ sở sửa hàng loạt cho các lô từ các bằng chứng hiện tại.

## 2. Cờ box theo batch × class × khoảng cách

Mỗi ô là **số box có ít nhất một cờ / tổng box được phân tích** trong dải khoảng cách. Cờ lấy từ flags.csv T3 trước khi sửa; một box có thể mang nhiều mã E. Các số này mô tả lượng cần review, không phải số lỗi thực tế hay tỷ lệ lỗi đã xác nhận.

| Batch | Class | <15 m | 15–30 m | 30–50 m | Nguồn |
|---|---|---:|---:|---:|---|
| lo1 | Car | 29/29 | 53/55 | 50/57 | flags.csv; khoảng cách XY từ prelabel.json |
| lo1 | Cyclist | 9/9 | 33/35 | 12/25 | như trên |
| lo1 | Pedestrian | 1/1 | 3/3 | 5/5 | như trên |
| lo2 | Car | 17/17 | 16/17 | 23/27 | như trên |
| lo2 | Cyclist | 1/3 | 10/16 | 7/11 | như trên |
| lo2 | Pedestrian | 1/3 | 0/5 | 1/5 | như trên |
| lo2 | Truck | 2/3 | 3/3 | 2/2 | như trên |
| lo2 | Bus | — | — | 2/2 | như trên |
| lo3 | Car | 29/31 | 42/43 | 56/64 | như trên |
| lo3 | Cyclist | 4/9 | 9/15 | 9/14 | như trên |
| lo3 | Pedestrian | — | 1/3 | 2/4 | như trên |
| lo4 | Car | 28/28 | 51/51 | 56/56 | như trên |
| lo4 | Cyclist | 3/4 | 12/16 | 2/10 | như trên |
| lo4 | Pedestrian | — | 1/2 | 2/3 | như trên |
| lo5 | Car | 28/29 | 36/36 | 52/58 | như trên |
| lo5 | Cyclist | 4/4 | 12/24 | 7/21 | như trên |
| lo5 | Pedestrian | 2/2 | 5/6 | 2/2 | như trên |
| lo6 | Car | 31/32 | 49/51 | 45/45 | như trên |
| lo6 | Cyclist | 9/9 | 29/31 | 6/19 | như trên |
| lo6 | Pedestrian | — | 3/3 | 2/2 | như trên |

Tổng số dòng cờ theo mã: E1=32, E2=400, E3=422, E6=50, E7=606. Tổng dòng lớn hơn số box có cờ vì một box có thể có nhiều mã. E4, E5 và E8 chưa được đo trong T3; số 0 không có nghĩa các lỗi đó đã được loại trừ.

## 3. Lỗi được xác nhận và nguyên nhân cần điều tra

| Kiểu | Bằng chứng audit | Nhận định có giới hạn |
|---|---|---|
| E6 · box ma | P3 ghi ba mẫu lo3: s03f14/p18 (pp_id=920), s03f45/p5 (pp_id=548), s05f12/p12 (pp_id=51); P2 ghi lo1 s03f21/p9 (pp_id=766), s03f49/p4 (pp_id=457), lo2 s03f33/p6 và lo6 s03f57/p31 (pp_id=980); P5 ghi ba mẫu lo5: s01f18/p27 (pp_id=380), s02f33/p22 (pp_id=717), s05f19/p20 (pp_id=467), cùng lo4 s03f52/p37 (pp_id=677); P4 xác minh vòng 3 lo3 s03f45/p36 (pp_id=459) là E6 mức chinh, box nằm trên bụi cây và không có Cyclist; P5 xác minh lo4 s03f52/p37 (pp_id=677) là E6 mức chinh. Mẫu lo3 s05f12/p12 (pp_id=223) chưa xác nhận E6: vật thể không rõ ở khoảng 30,5 m và 17 điểm LiDAR được P4 nhận định vẫn có thể bình thường. | Có box ma được xác nhận trong các mẫu audit ở nhiều lô. Ghi chú lo3 s03f45 mô tả box phủ lên cây, không thấy Cyclist trên ảnh và đáy lơ lửng; ghi chú chưa nêu riêng kết quả point cloud/đủ mọi góc camera. Không suy ra tỷ lệ lỗi toàn lô. |
| E1 · hướng ngược | audit_log.csv: lo3 s05f24/p30, Cyclist pp_id=212; camera cho thấy hướng box ngược, trong khi tâm, đáy và kích thước phù hợp. Đã sửa yaw. Box này được lấy ngẫu nhiên và không có mã cờ trong flags.csv. | Một trường hợp hướng ngược được xác nhận; chưa đủ điều kiện kết luận lỗi L-YAW cả lô. PCA xác định trục không phân biệt được đầu và đuôi. |
| E7 · tâm lệch | audit_log.csv: P2 xác nhận lo1 s03f49/p7 (pp_id=823) là mẫu lệch tâm đã chỉnh; P5 ghi lo5 s04f13/p17 (pp_id=440) lệch tâm cụm LiDAR kèm lệch góc/đáy đơn lẻ. | Các mẫu lẻ được người review ghi nhận ở lo1 và lo5; chưa có căn cứ dịch toàn lô. Cần xem xét ảnh hưởng của điểm LiDAR thiếu, che khuất và hình dạng cụm điểm. |
| E3 · kích thước box thiếu | audit_log.csv: P5 xác nhận lo4 s02f27/p5 (pp_id=8), Car thật nhưng box 3,54×1,54×1,38 m co nhỏ so với thân xe LiDAR khoảng 3,85×1,74×1,80 m; P2 cũng ghi một chỉnh sửa E3 ở lo6 s01f43/p36 (pp_id=738). | Hai mẫu đơn lẻ không đủ kết luận lỗi kích thước cả lô. P5 chuyển lo4 cho P4 xem xét trong QC T6; bản sửa thử lo6 chưa có lo6_fixed.json được chốt và cần P1/P4 đánh giá trước QC. |
| E4 · sai class | audit_log.csv: lo1 s05f39/p32, pp_id=931; P3 nhận diện vật thể là Bus trong khi pre-label là Car. Box đã được sửa class và hình học trong CVAT; bản xuất có L=12.5146, W=2.9714, H=2.8898 m. | Mẫu xác nhận nhãn Car không đúng với vật thể. Chiều cao bản sửa còn thấp hơn giới hạn Bus 3.0 m trong B4.3 khoảng 0.11 m; cần giữ lưu ý này khi nghiệm thu kích thước. Một mẫu không chứng minh lỗi có hệ thống ở lo1. |

Nguyên nhân gốc hiện là giả thuyết. E6 có thể phản ánh model phát hiện nhầm nền/đối tượng không thuộc class mục tiêu; cờ đếm điểm E6 của script không thay thế việc xem camera và LiDAR. E1 cho thấy góc nhìn PCA hoặc quan hệ Cyclist–Car không đủ để xác định đầu xe trong từng trường hợp. E7 có thể liên quan tới điểm phản xạ không phủ đều vật thể. Cần thêm mẫu độc lập trước khi quy lỗi cho một cơ chế của model hoặc một batch.

## 4. So với Day 24

Báo cáo Day 24 ghi một E2 mà checks.py phát hiện được (s05f45/p8, pp_id=7, đáy box cao hơn mặt đường khoảng 0,9 m), đồng thời ghi nhận lỗi E4 (p13, xe lớn thành Car) và một xe thật bị bỏ sót E5 mà script không phát hiện. Audit Day 25 đã xác nhận một số box ma E6 và một hướng Cyclist E1, cùng một mẫu E7. Hai ngày có mẫu và quy trình khác nhau; đây là ví dụ về nhiều kiểu lỗi/giới hạn sàng lọc, không phải phép so tỷ lệ lỗi giữa hai ngày.

## 5. Chưa xem / bước tiếp

- Phần lớn box có cờ trong sáu lô chưa được mở trực quan. Ngân sách 40/40 đã dùng; không mở thêm lượt T4.
- Các cờ E1 Cyclist ngoài mẫu đã mở chưa được kiểm camera riêng. Cờ E1 là ứng viên, không xác nhận xe đi sai hướng.
- E5 và E8 chưa được đo; cần QC độc lập để tìm box thiếu và lỗi occlusion.
- Các dòng P2 đã được tổng hợp từ báo cáo cá nhân Quang; lo2 s04f12/p15 (Bus) và s01f44/p7 (Car) đã chỉnh nhưng cờ E7 còn, chưa được P3 soi trực tiếp. Đưa hai box này vào QC T6 nếu quy trình/mẫu cho phép; không mở thêm lượt audit T4.
- P5 đã xác minh lo4_fixed.json 168 box tại thời điểm mở: s02f27/p5 (pp_id=8) E3 và s03f52/p37 (pp_id=677) E6; không sửa JSON. Sau đó P4 phục hồi pp_id=268 về pre-label vì E6 chưa đủ bằng chứng; hiện lo4_fixed.json có 169 box. Nhật ký giữ cả thao tác drop và restore. P4 tiếp tục kiểm E3 ở QC T6.
- P3 hoàn tất các mẫu vòng 3 đã chốt cho lo1/lo2: lo1 s03f49 chưa đủ bằng chứng và không sửa; lo1 s05f39 đổi Car thành Bus (còn lưu ý chiều cao); lo2 s04f12 đã chỉnh và P3 kiểm tra xác nhận box bao đủ vật thể; lo2 s01f44 đạt. Hương đã xác minh hai mẫu lo3 vòng 3 trên task 50 khớp lo3_fixed.json (180 box): một E6 mức chinh ở pp_id=459 và một trường hợp pp_id=223 chưa xác nhận. Hương đề xuất Hold vì còn box ma; đây là khuyến nghị QC, quyết định cuối của nhóm còn chờ tổng hợp. L-NONE chỉ có nghĩa không có rule lô nào vượt đủ điều kiện; không chứng minh lô sạch.
