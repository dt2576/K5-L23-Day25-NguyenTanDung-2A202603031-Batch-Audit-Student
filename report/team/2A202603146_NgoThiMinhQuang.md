# Báo cáo cá nhân Day25 · Quang · P2

- Họ tên: Ngô Thị Minh Quang.
- MSSV: 2A202603146. Nhóm 01, lớp K5-L23.
- Cập nhật: 11/12/2026 21:44 +0700.
- Phạm vi kết quả đã hoàn thành: T2 và T4 vòng 1 lo3. Vòng 2/3, QC và đối chiếu đáp án chưa thực hiện; báo cáo này không xác nhận hoàn thành toàn bộ lab.

## Phần việc đã hoàn thành

**T2:** lập [kế hoạch audit](../../ket-qua/audit_plan.md) từ thống kê được phép xem: 6 lô, 36 frame, 1.092 box. Có H1–H4, ngưỡng và cách bác bỏ, cách chọn mẫu, điều kiện sửa/hoàn tác, tổng 40 lượt = 24 vòng 2 + 12 vòng 3 + 4 dự phòng. Checkpoint plan đạt. Kế hoạch đã được leader merge vào main qua PR #1 (merge commit `f1f1076`). Bổ sung giải thích tiêu chí lo4 nằm ở mục 8 kế hoạch trên nhánh quang; không đổi ngưỡng hoặc tự sửa lo4.

**T4 vòng 1:** đã đọc và đối chiếu [batch_report.json](../../ket-qua/batch_report.json), [flags.csv](../../ket-qua/flags.csv), [script_note.md](../../ket-qua/script_note.md) của P1 cho lo3. Bản triển khai T3: `3d7808d`; báo cáo nguồn được kiểm bằng SHA256 `a91369915a92429d213cb0aa62e719056bddf7f02771f40287552b57f8b51258`.

## Phân tích lo3 để bàn giao vòng 2

183/183 box trong 50 m, 6 frame; 138 Car, 38 Cyclist, 7 Pedestrian. L-NONE nghĩa không rule nào đủ điều kiện cảnh báo cả lô, không phải xác nhận lô sạch.

| Tiêu chí | Car | Cyclist | Diễn giải |
|---|---:|---:|---|
| Lệch đáy so REF_BASE (m) | +0,02075 | +0,01405 | Nhỏ hơn ngưỡng 0,30 m; H1 không cảnh báo |
| Tỷ lệ ngoài Bảng 4.3 | 39,13% (54/138) | 2,63% (1/38) | Dưới 60%; H2 không cảnh báo |
| Độ lớn vector lệch trung vị (m) | 0,06816 | 0,01165 | Dưới 0,30 m; margin so peer âm; H3 không cảnh báo |
| Box lệch tâm >0,30 m / box đủ điểm | 109/116 = 93,97% | 1/37 = 2,70% | Car có nhiều cờ lệch tâm nhưng vector trung vị nhỏ; chưa đủ bằng chứng về cùng một phép dịch cả lô |
| PCA lệch trục >30 độ / PCA tin cậy | 13/90 = 14,44% | 0/36 = 0% | Dưới 60%; không xác nhận được đầu/đuôi |

Pedestrian 7 box/4 frame: thiếu tối thiểu 20 box nên cả bốn rule insufficient_evidence; 4 box đủ điểm và 1 PCA tin cậy. Không gọi class này sạch.

Tổng cờ từng mã: E1=7, E2=47, E3=57, E6=4, E7=110; các mã có thể trùng trên một box, không cộng thành số box lỗi. 7 ứng viên E1 là Cyclist ngược hướng Car gần nhất trong 17 Cyclist có hàng xóm; cần camera để phân biệt lưu thông thật/đầu đuôi. E4/E5/E8 chưa đo.

Đối chiếu trực tiếp flags.csv: **225 dòng box-code trên 152 box duy nhất**. Một box có thể mang nhiều cờ; đây là số ứng viên, không phải số lỗi người kiểm xác nhận. Ground Car có 130/138 box hợp lệ; điểm Car có 116/138 box hợp lệ. Vì vậy tỷ lệ 109/116 ở bảng trên khác tỷ lệ E7 Car 109/138 = 78,99% trên toàn class; cần giữ đúng mẫu số khi bàn giao.

**Kết luận vòng 1:** lo3 chưa có rule đạt đủ điều kiện cảnh báo cả lô. Chưa có bằng chứng định lượng để đề xuất phép sửa hàng loạt, chưa xác nhận Release. Pedestrian thiếu mẫu; E4/E5/E8 chưa đo. Không suy rằng lo3 sạch từ L-NONE.

**Bàn giao P3 (Trại), vòng 2:** soi đúng danh sách mẫu nhóm đã chốt. Khi mẫu có cờ E7 Car thì kiểm xem tâm box có lệch vật thật hay chỉ lệch tâm điểm do góc quét/che khuất; khi mẫu có E1/E6 thì kiểm đầu/đuôi và vật thật bằng các góc nhìn/camera có sẵn. Không xóa vì ít điểm hoặc xoay đầu chỉ vì PCA. Nếu mẫu chưa bao phủ nghi vấn thì báo điều phối; không tự thêm box hoặc thay mẫu. Gửi từng lượt mở cho P3 quản lý ngân sách. Nội dung này là bàn giao bằng tài liệu; chưa gửi tin nhắn riêng cho thành viên khác từ phiên hỗ trợ.

## Phiếu cá nhân và phần còn chờ

| Phần | Kết quả hoặc trạng thái | Bước tiếp theo |
|---|---|---|
| T1 | P5 phụ trách theo phân công mới | Dùng kết quả nhóm; không nhận là phần T1 P2 thực hiện |
| T2 | Hoàn thành kế hoạch và checkpoint plan | Theo dõi tiêu chí, giữ ngưỡng đã chốt |
| T4 vòng 1 · lo3 | Hoàn tất đọc số liệu; chưa có cảnh báo cả lô đủ điều kiện | P3 nhận để soi vòng 2 theo mẫu đã chốt |
| T4 vòng 2 · lo1, lo2 | Chờ P1 bàn giao nhận xét/danh sách mẫu và thông báo chuyển vòng | P2 soi/sửa khi đủ bằng chứng; ghi lượt mở và phép sửa gửi P3 |
| T4 vòng 3 · lo6 | Chờ P1 bàn giao phiên bản sau sửa và mẫu dùng sửa | P2 xác minh ít nhất 2 box khác trên đúng phiên bản cuối |
| Cờ script được xác nhận nhầm | Chưa có quan sát thực tế để kết luận | Ghi sau khi kiểm CVAT |
| Box định giữ nhưng phải sửa | Chưa có quan sát thực tế để kết luận | Ghi ID, dấu hiệu và tham số sau khi kiểm |
| QC/T7 | Chưa thực hiện | Theo mẫu P4 giao; đối chiếu đáp án sau khóa |

Trong phần việc được ghi nhận tại báo cáo này, P2 chưa mở CVAT, chưa thực hiện phép sửa và chưa tạo dòng opened=Y. Không suy số lượt đã dùng của cả nhóm từ trạng thái riêng P2; số nhóm do P3 xác nhận. Chưa có quyết định đã đổi sau kiểm trực quan hoặc điều bỏ sót sau T7 để đưa vào slide 4.

## Exit ticket

1. **Lỗi cả lô khác lỗi một box:** cần cùng kiểu sai trên nhiều box/class/frame, đủ tiêu chí theo kế hoạch. Ví dụ số thật của lo3: E7 có 109 Car bị cờ trong 116 Car đủ điểm, nhưng vector lệch trung vị chỉ 0,06816 m, thấp hơn 0,30 m; H3 không cảnh báo L-XY. Nhiều cờ từng box chưa chứng minh một phép dịch chung cho cả lô.
2. **Giữ hay hoàn tác phép sửa:** so cùng chỉ số trên đúng phiên bản trước/sau và để người khác kiểm ít nhất 2 box khác; chỉ số xấu đi hoặc xuất hiện lỗi mới thì hoàn tác. P2 chưa sửa lo1/lo2 nên chưa có số trước/sau thực tế; sẽ bổ sung sau vòng 2/3, không dùng số sàng lọc gốc làm số sau sửa.
3. **Lô chỉ có 7 box đủ QC:** kiểm hết 7, giữ Hold và ghi qc_shortfall trong mục lô ở diagnosis.json, ghi số thực tế/lý do ở decision.md; chọn root_cause theo bằng chứng. Bù mẫu từ lô khác để đủ tổng 60 nếu có thể, không lặp box để đủ 8/lô và giữ Hold tới lúc nộp.

## Cách dùng hỗ trợ AI

AI hỗ trợ đối chiếu tài liệu/số liệu nhãn, đếm cờ và viết phân tích vòng 1. Chưa có quan sát CVAT hoặc kết quả kiểm người thật được AI ghi thay. Các bản làm việc, worksheet và dữ liệu nguồn giữ trong local/data; chỉ đưa báo cáo cá nhân quy định này lên Git. Không thay mẫu/đổi ngưỡng từ kết quả đã xem.
