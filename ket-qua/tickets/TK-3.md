# TK-3 · Tâm box Car lệch cụm LiDAR E7

- **Mã:** TK-3
- **Batch:** lo5
- **Mức:** chinh (đề xuất)
- **Trạng thái:** mở — cần người vòng 3 xác minh
- **Kiểu:** E7
- **Hiện tượng:** Tâm của một box Car lệch khỏi cụm điểm LiDAR; audit cũng ghi nhận lệch góc/đáy đơn lẻ.
- **Bằng chứng:** audit_log.csv, lượt P5 vòng 2: frame s04f13, p17, Car pp_id=440; script có cờ ứng viên E7. P5 ghi nhận lệch tâm so với cụm LiDAR.
- **Ví dụ:** lo5 s04f13/p17, pp_id=440.
- **Tác động:** Tọa độ box sai có thể làm giảm chất lượng định vị và ghép box với điểm/đối tượng thật. Hiện chỉ có một mẫu đã ghi nhận.
- **Đề nghị:** Đối chiếu thêm camera, vùng điểm LiDAR và box ở các frame khác; phân biệt lệch model với cụm điểm bị thiếu/che khuất trước khi đề xuất sửa toàn lô.
- **Đã làm:** P5 chưa sửa box và bàn giao để xác minh tiếp; chưa áp dụng phép dịch hàng loạt cho lo5.