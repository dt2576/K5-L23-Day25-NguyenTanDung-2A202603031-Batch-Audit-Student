# Báo cáo lỗi model · Nhóm 01

## 1. Tóm tắt

T3 sàng lọc 1.060 box trong bán kính 50 m, trên 36 frame của sáu lô. flags.csv có 1.510 dòng cờ E trên 909 box khác nhau; đây là ứng viên để xem, không phải 1.510 lỗi đã xác nhận. Trong 8 mẫu T4 đã mở ở lo3 và lo5, nhật ký ghi 6 box E6, một E1 và một E7; mẫu có cả ứng viên mạnh lẫn ngẫu nhiên nên không dùng 6/8 để ước lượng tỷ lệ lỗi toàn batch. Ở lo3, nhóm đã xóa ba box E6 và chỉnh hướng một Cyclist E1; batch check sau sửa còn 1.507 dòng cờ trên 906 box và lo3 vẫn L-NONE. Không có bằng chứng đủ để áp dụng sửa hàng loạt cho lo3.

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
| E6 · box ma | P3 ghi ba mẫu lo3: s03f14/p18 (pp_id=920), s03f45/p5 (pp_id=548), s05f12/p12 (pp_id=51); P5 ghi ba mẫu lo5: s01f18/p27 (pp_id=380), s02f33/p22 (pp_id=717), s05f19/p20 (pp_id=467). | Có các false positive trong mẫu audit ở hai lô. Ghi chú lo3 s03f45 mô tả box phủ lên cây, không thấy Cyclist trên ảnh và đáy lơ lửng; ghi chú chưa nêu riêng kết quả point cloud/đủ mọi góc camera. Không suy ra tỷ lệ lỗi toàn lô. |
| E1 · hướng ngược | audit_log.csv: lo3 s05f24/p30, Cyclist pp_id=212; camera cho thấy hướng box ngược, trong khi tâm, đáy và kích thước phù hợp. Đã sửa yaw. Box này được lấy ngẫu nhiên và không có mã cờ trong flags.csv. | Một trường hợp hướng ngược được xác nhận; chưa đủ điều kiện kết luận lỗi L-YAW cả lô. PCA xác định trục không phân biệt được đầu và đuôi. |
| E7 · tâm lệch | audit_log.csv: lo5 s04f13/p17, Car pp_id=440; P5 ghi tâm lệch cụm LiDAR, kèm lệch góc/đáy đơn lẻ. Box có cờ ứng viên E7. | Một trường hợp được người review ghi nhận; chưa có căn cứ dịch toàn lô. Cần xem xét ảnh hưởng của điểm LiDAR thiếu, che khuất và hình dạng cụm điểm. |

Nguyên nhân gốc hiện là giả thuyết. E6 có thể phản ánh model phát hiện nhầm nền/đối tượng không thuộc class mục tiêu; cờ đếm điểm E6 của script không thay thế việc xem camera và LiDAR. E1 cho thấy góc nhìn PCA hoặc quan hệ Cyclist–Car không đủ để xác định đầu xe trong từng trường hợp. E7 có thể liên quan tới điểm phản xạ không phủ đều vật thể. Cần thêm mẫu độc lập trước khi quy lỗi cho một cơ chế của model hoặc một batch.

## 4. So với Day 24

Báo cáo Day 24 ghi một E2 mà checks.py phát hiện được (s05f45/p8, pp_id=7, đáy box cao hơn mặt đường khoảng 0,9 m), đồng thời ghi nhận lỗi E4 (p13, xe lớn thành Car) và một xe thật bị bỏ sót E5 mà script không phát hiện. Audit Day 25 đã xác nhận một số box ma E6 và một hướng Cyclist E1, cùng một mẫu E7. Hai ngày có mẫu và quy trình khác nhau; đây là ví dụ về nhiều kiểu lỗi/giới hạn sàng lọc, không phải phép so tỷ lệ lỗi giữa hai ngày.

## 5. Chưa xem / bước tiếp

- Phần lớn box có cờ trong sáu lô chưa được mở trực quan; ngân sách hiện ghi 8/40 lượt.
- Các cờ E1 Cyclist ngoài mẫu đã mở chưa được kiểm camera riêng. Cờ E1 là ứng viên, không xác nhận xe đi sai hướng.
- E4, E5 và E8 chưa được đo; cần QC độc lập để tìm sai class, box thiếu và occlusion sai.
- P3 còn vòng 3 xác minh lo1 và lo2 sau khi P2 hoàn tất sửa và đồng bộ đúng phiên bản. L-NONE chỉ có nghĩa không có rule lô nào vượt đủ điều kiện; không chứng minh lô sạch.