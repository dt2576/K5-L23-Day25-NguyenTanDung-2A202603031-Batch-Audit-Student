# TK-2 · Hướng Cyclist bị đảo E1

- **Mã:** TK-2
- **Batch:** lo3
- **Mức:** chinh (đề xuất)
- **Trạng thái:** mở — chờ Coach đánh giá
- **Kiểu:** E1
- **Hiện tượng:** Hướng yaw của box Cyclist bị đảo trên 90° so với hướng xe nhìn được từ camera, dù vị trí và kích thước box phù hợp.
- **Bằng chứng:** audit_log.csv, lượt P3 vòng 2: frame s05f24, p30, Cyclist pp_id=212. Đây là mẫu ngẫu nhiên; box không có mã ứng viên trong flags.csv T3.
- **Ví dụ:** lo3 s05f24/p30, pp_id=212.
- **Tác động:** Hướng sai có thể làm hỏng các phân tích hướng/di chuyển và nhãn 3D dùng cho huấn luyện.
- **Đề nghị:** Đánh giá hướng đầu xe bằng thông tin camera hoặc ngữ cảnh chuỗi frame; không suy đầu/đuôi chỉ từ trục PCA vì yaw và yaw+π có cùng trục.
- **Đã làm:** Đã chỉnh yaw của box trong lo3_fixed.json và ghi fix_log.csv. Một mẫu chưa đủ bằng chứng kết luận L-YAW cho cả lô.