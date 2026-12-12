# Quyết định cho 6 batch · Nhóm 01

Seed QC: `random.seed("01")` · lệnh: `python3 scripts/qc_sample.py draw data --group 01 --fixed ket-qua --out ket-qua/qc.csv` · số box: **60**

| Batch | Quyết định | Lỗi hàng loạt | Số lỗi `chinh` trong mẫu | Số lỗi `nang` | Nguyên nhân gốc | Số liệu |
|---|---|---|---:|---:|---|---|
| lo1 | Release | Không | 0 | 0 | – | QC 11 box, 11/11 không lỗi chính; batch report L-NONE |
| lo2 | Rework | L-XY Car | 0 | 0 | model | QC 9 box không lỗi; batch_report_sau_sua vẫn L-XY |
| lo3 | Rework | E6 lặp lại trong mẫu | 0 | 7 | model | QC 13 box, E6 4/13; batch report L-NONE nhưng lỗi box ma lặp lại |
| lo4 | Rework | E3/E4 lặp lại trong mẫu | 0 | 4 | model | QC 8 box, E4 4/8; 100% Car sau sửa vẫn ngoài Bảng 4.3 |
| lo5 | Rework | E6 lặp lại trong mẫu | 6 | 0 | model | QC 8 box, E6 4/8; batch report L-NONE |
| lo6 | Rework | L-Z Car/Cyclist | 8 | 2 | model | QC 11 box, lỗi chính 10/11; batch_report_sau_sua vẫn L-Z |

## Quy tắc quyết định

Giữ luật trong README và `qc_sample.py`: lô có cảnh báo cả lô còn lại sau sửa hoặc một lỗi chính lặp trên hơn 30% mẫu thì chọn Rework; lỗi lẻ và không có cảnh báo hệ thống thì Release. Không đổi ngưỡng H1–H4. Các verdict này là quyết định ban đầu trước T7; nếu Coach công bố bằng chứng mới, thay đổi phải ghi ở `verdict_revised.json`, không sửa hồ sơ đã khóa.

## Ghi chú

- `lo1`: Release vì batch report sau sửa là L-NONE và mẫu QC 11/11 không có lỗi chính.
- `lo2`: dù mẫu QC không ghi lỗi, batch report sau sửa vẫn cảnh báo L-XY trên Car đủ mẫu; cần Rework, không dùng QC nhỏ để phủ nhận cảnh báo cả lô.
- `lo3`: batch report là L-NONE nhưng QC xác nhận E6 lặp 4/13 mẫu và vòng 3 đã xác nhận thêm box ma; chọn Rework.
- `lo4`: batch report là L-NONE nhưng QC có E4 lặp 4/8, đồng thời vòng 3 xác nhận E3 trên xe thật và thống kê kích thước Car còn lệch; chọn Rework.
- `lo5`: QC có E6 lặp 4/8, vượt 30%; chọn Rework và chuyển lỗi model vào tickets.
- `lo6`: batch report sau sửa vẫn L-Z, QC có lỗi chính 10/11; chọn Rework.
