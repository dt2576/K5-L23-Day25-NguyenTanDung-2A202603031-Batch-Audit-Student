# TK-1 · Box ma E6 trên nhiều lô

- **Mã:** TK-1
- **Batch:** lo3, lo5
- **Mức:** chinh (đề xuất)
- **Trạng thái:** mở — chờ Coach đánh giá
- **Kiểu:** E6
- **Hiện tượng:** Các mẫu được soi có box Car/Cyclist không tương ứng với xe thật; có mẫu đặt box lên cây hoặc vùng không có xe.
- **Bằng chứng:** audit_log.csv: P3 ghi E6 ở lo3 s03f14/p18 (pp_id=920), s03f45/p5 (pp_id=548), s05f12/p12 (pp_id=51); P5 ghi E6 ở lo5 s01f18/p27 (pp_id=380), s02f33/p22 (pp_id=717), s05f19/p20 (pp_id=467). Các mẫu thuộc T4 vòng 2; không dùng 6/8 làm ước lượng prevalence.
- **Ví dụ:** lo3 s03f14, Car pp_id=920; lo5 s01f18, Car pp_id=380.
- **Tác động:** False positive làm tăng công review và có thể đưa vật thể không tồn tại vào dữ liệu huấn luyện/đánh giá. Ba box lo3 đã bị xóa; ba box lo5 chưa sửa theo bàn giao P5.
- **Đề nghị:** Bổ sung hard negative cho nền/cây và đánh giá false-positive theo class, khoảng cách, độ tin cậy; dùng camera và LiDAR để xác nhận trước khi tự động giữ box. Không dùng riêng ngưỡng số điểm làm kết luận.
- **Đã làm:** Xóa ba box E6 trong lo3_fixed.json; không sửa hàng loạt. Chờ vòng xác minh cho các box lo5 theo phân công.