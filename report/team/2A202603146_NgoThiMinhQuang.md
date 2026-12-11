# Báo cáo cá nhân Day25 · Quang · P2

- Họ tên: Ngô Thị Minh Quang.
- MSSV: 2A202603146. Nhóm N01, lớp K5-L23.
- Cập nhật: 12/12/2026 00:43 +0700.
- Phạm vi kết quả đã hoàn thành: T2, T4 vòng 1 lo3 và thao tác/ xuất bản vòng 2 lo1–lo2 do P2 chốt. Xác minh vòng 3, QC và đối chiếu đáp án chưa thực hiện; báo cáo này không xác nhận hoàn thành toàn bộ lab.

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
| T4 vòng 2 · lo1, lo2 | Đã kiểm 8 mẫu, chốt và xuất hai bản fixed | P3 nhận bản cuối và 4 mẫu vòng 3 ở mục bàn giao dưới |
| T4 vòng 3 · lo6 | P1 không batch fix; 2 mẫu mới đã đóng băng, chưa có kết quả P2 | Kiểm pre-label gốc: s01f43:p36 pp_id=738 và s03f57:p31 pp_id=980; seed 01:lo6 |
| Cờ script không được người kiểm xác nhận | Truck lo2 s05f28:p2: P2 xác nhận OK, giữ nguyên dù có ứng viên E7 | P3/QC kiểm độc lập theo mẫu đã chốt |
| Thao tác giữ/chỉnh cần phân biệt | Car lo2 s01f44:p7: ban đầu P2 báo khớp; bản xuất dịch 0,22388 m, P2 sau đó chốt giữ thay đổi | Không ghi bản cuối là hoàn toàn giữ nguyên; P3 kiểm lại |
| QC/T7 | Chưa thực hiện | Theo mẫu P4 giao; đối chiếu đáp án sau khóa |

P2 đã kiểm 8 box mẫu vòng 2 (4 lo1 + 4 lo2) theo lời xác nhận trực tiếp trong chat; số lượt này không bao gồm các lần mở lại nếu có. Chưa cung cấp giờ mở hay mức độ lỗi; P3 đối chiếu nhật ký để tránh trùng và ghi đúng tổng thực tế. P2 đã chốt giữ mọi thay đổi trong hai snapshot sau khi được thông báo các khác biệt. Chưa có kết quả vòng 3/QC/T7 và chưa quyết định Release/Hold/Rework cuối.

## Exit ticket

1. **Lỗi cả lô khác lỗi một box:** cần cùng kiểu sai trên nhiều box/class/frame, đủ tiêu chí theo kế hoạch. Ví dụ số thật của lo3: E7 có 109 Car bị cờ trong 116 Car đủ điểm, nhưng vector lệch trung vị chỉ 0,06816 m, thấp hơn 0,30 m; H3 không cảnh báo L-XY. Nhiều cờ từng box chưa chứng minh một phép dịch chung cho cả lô.
2. **Giữ hay hoàn tác phép sửa:** so cùng chỉ số trên đúng phiên bản trước/sau và để người khác kiểm ít nhất 2 box khác; chỉ số xấu đi hoặc xuất hiện lỗi mới thì hoàn tác. Số thật: lo1 Cyclist pp_id=823 có độ lệch tâm điểm khoảng 0,35108 → 0,14692 m và điểm trong box 158 → 452. Tuy nhiên Bus/Car lo2 có chỉ số lệch tâm điểm tăng sau chỉnh (chi tiết dưới); P2 vẫn chốt bản hiện tại để P3 xác minh độc lập, chưa coi phép sửa đạt chất lượng. Cần người vòng 3 kiểm ít nhất 2 box mới mỗi lô trước kết luận.
3. **Lô chỉ có 7 box đủ QC:** kiểm hết 7, giữ Hold và ghi qc_shortfall trong mục lô ở diagnosis.json, ghi số thực tế/lý do ở decision.md; chọn root_cause theo bằng chứng. Bù mẫu từ lô khác để đủ tổng 60 nếu có thể, không lặp box để đủ 8/lô và giữ Hold tới lúc nộp.

## Cách dùng hỗ trợ AI

AI hỗ trợ đối chiếu tài liệu/số liệu nhãn, đếm cờ, so snapshot và ghi nhận quan sát do P2 cung cấp trong chat. Kết quả trực quan là xác nhận của P2; AI không thay người kiểm xác nhận vật thể từ cờ tự động. Các bản làm việc, worksheet và dữ liệu nguồn giữ trong local/data; chỉ đưa báo cáo cá nhân quy định này lên Git. Không thay mẫu/đổi ngưỡng từ kết quả đã xem.

## Bàn giao chính thức vòng 2 → vòng 3 · lo1 và lo2

P2 xác nhận chốt hai bản xuất ngày 12/12/2026. [lo1_fixed.json](../../ket-qua/lo1_fixed.json): 217 box (gốc 220); [lo2_fixed.json](../../ket-qua/lo2_fixed.json): 144 box (gốc 145). Mỗi bản giữ đủ 6 frame, không thay đổi dữ liệu gốc; không áp dụng batch fix. Chỉ sửa/xóa từng box trong 8 mẫu đã chốt.

| Lô/frame/box gốc | Xác nhận/thao tác của P2 | Khác biệt được kiểm từ bản xuất |
|---|---|---|
| lo1 s03f21:p9, pp_id 766 | Không có vật thật, E6, đã xóa | Không còn trong bản cuối |
| lo1 s03f49:p4, pp_id 457 | Không có vật thật, E6, đã xóa | Không còn trong bản cuối |
| lo1 s03f49:p7, pp_id 823 | Lệch tâm E7, đã chỉnh; P2 chốt cả thay đổi z và L | dx=-0,24629; dy=+0,33541; dz=-0,08986 m; L 2,08240 → 1,66305 m; yaw/W/H giữ nguyên |
| lo1 s04f15:p16, pp_id 113 | Không có xe thật, E6, đã xóa | Không còn trong bản cuối; không đổi cờ E3/E7 thành lỗi đã xác nhận |
| lo2 s04f12:p15, Bus | P2 đã chỉnh và chốt | dx=-0,69281; dy=+0,04472 m; yaw 3,11110 → 3,02955 rad; L/W/H giữ nguyên. Mã lỗi/mức cần P3 đối chiếu xác nhận, chưa tự gán E1 từ mức quay nhỏ |
| lo2 s05f28:p2, Truck | OK, giữ nguyên | Hình học giữ nguyên |
| lo2 s03f33:p6, Cyclist | Không có vật thật, E6, đã xóa | Không còn trong bản cuối |
| lo2 s01f44:p7, Car | P2 ban đầu báo khớp; sau đối chiếu chốt giữ vị trí đã dịch | dx=+0,21890; dy=+0,04692 m, độ dịch 0,22388 m; L/W/H/z/yaw giữ nguyên |

### Kiểm tra lại chỉ số · chưa thay kết quả chạy chung của P1

Đã chạy lại script T3 nguyên trạng với các bản fixed hiện có của lo1–lo4, giữ pre-label gốc lo5–lo6; kết quả kiểm cục bộ giữ trong local/. lo1 vẫn L-NONE, lo2 vẫn L-XY đối với Car. Cảnh báo không phải phán quyết QC.

- Cyclist lo1 pp_id=823: lệch tâm điểm 0,35108 → khoảng 0,14692 m, số điểm 158 → 452, cờ E7 không còn trên box này.
- Bus lo2 s04f12:p15: lệch tâm điểm 2,46693 → 3,32284 m, số điểm 339 → 407; cờ E7 vẫn còn. Chỉ số xấu đi; cần P3 đối chiếu vật thật/che khuất/góc quét trước khi giữ hoặc hoàn tác.
- Car lo2 s01f44:p7: lệch tâm điểm 1,00815 → 1,10933 m, số điểm 94 → 80; cờ E7 vẫn còn. P2 đã chốt giữ snapshot hiện tại; người vòng 3 chưa xác minh. Không tự gọi đây là sửa E7 thành công.

Tâm điểm LiDAR chịu ảnh hưởng của che khuất/góc quét; các chỉ số trên không tự xác định box đúng/sai. Chưa có bằng chứng độc lập để xác nhận lo2 hết lỗi hệ thống hoặc Release. P1 cập nhật batch_report_sau_sua chung sau khi nhận phiên bản này; P3 tổng hợp audit_log/fix_log (không sửa đè các file chung trong nhánh Quang).

### Hai mẫu mới mỗi lô cho P3 · chốt trước khi mở CVAT

Seed dùng lại `01:lo1` và `01:lo2` theo kế hoạch. Lấy trên bản fixed cuối trong bán kính ngang ≤50 m, loại toàn bộ 4 mẫu vòng 2 theo định danh gốc, sắp (frame, box_id của bản cuối) rồi random.Random(seed).choice; mẫu thứ hai ưu tiên frame khác. Không xếp lại theo cờ và không chọn lại sau khi xem. P2 chưa mở các mẫu vòng 3 này.

| Lô | Frame | Box ID trong fixed | Box ID trong gốc | Class | pp_id/định danh xuất | L/W/H (m) |
|---|---|---|---|---|---|---|
| lo1 | s03f49 | p8 | p9 | Car | 805 | 3.9755/1.7113/1.4718 |
| lo1 | s05f39 | p32 | p32 | Car | 931 | 4.9044/1.8746/1.8656 |
| lo2 | s04f12 | p10 | p10 | Car | CVAT-8237 | 4.1810/1.9141/1.6218 |
| lo2 | s01f44 | p8 | p8 | Cyclist | CVAT-8170 | 1.3697/0.7450/1.6382 |

Phiên bản nhãn phải khớp SHA256 trước khi P3 kiểm:

- `lo1_fixed.json`: `300f7f739f40561a0a96a5f700760608faa36a684e3060b104926f009b5b1b5d`.
- `lo2_fixed.json`: `9dec43cf903c9f4f83de5b6ba4870fc2152489e9900de148471b1723dfeb5b3a`.

`p<n>` là vị trí trong JSON của phiên bản ghi ở cột tương ứng, không phải số hiển thị sidebar CVAT. lo1 tìm bằng pp_id; lo2 có pp_id tổng hợp dạng CVAT-<server ID> do nhãn gốc không có pp_id, cần đối chiếu frame/class/LWH/tâm trên task đã nhập đúng bản fixed. Nếu chưa xác định được đúng box thì chưa mở, không đoán từ số sidebar. Trại nhận đủ hai bản fixed và bảng mẫu này rồi mới thực hiện vòng 3.
