# Báo cáo cá nhân Day25 · Quang · P2

- Họ tên: Ngô Thị Minh Quang.
- MSSV: 2A202603146. Nhóm N01, lớp K5-L23.
- Cập nhật: 12/12/2026 12:05 +0700.
- Phạm vi kết quả đã hoàn thành: T2, T4 vòng 1 lo3, thao tác/xuất bản vòng 2 lo1–lo2 do P2 chốt và quan sát độc lập 2 mẫu lo6 vòng 3. Phần QC lo1–lo2 của P2 đã hoàn thành; đối chiếu đáp án và phán quyết chung chưa hoàn tất; báo cáo này không xác nhận hoàn thành toàn bộ lab.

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
| T4 vòng 3 · lo6 | Đã kiểm 2 mẫu: pp_id=738 E3, pp_id=980 E6; chưa xác nhận L-Z | P3 nhận 2 lượt vòng 3; P1/P4 quyết định giữ nguồn gốc hoặc yêu cầu bản chỉnh lẻ trước QC |
| Cờ script không được người kiểm xác nhận | Truck lo2 s05f28:p2: P2 xác nhận OK, giữ nguyên dù có ứng viên E7 | P3/QC kiểm độc lập theo mẫu đã chốt |
| Thao tác giữ/chỉnh cần phân biệt | Car lo2 s01f44:p7: ban đầu P2 báo khớp; bản xuất dịch 0,22388 m, P2 sau đó chốt giữ thay đổi | Không ghi bản cuối là hoàn toàn giữ nguyên; P3 kiểm lại |
| QC lo1–lo2 / T7 | Đã đánh giá đủ 20 mẫu QC: 11 OK, 9 lỗi nhẹ; chưa đối chiếu T7 | P4 tổng hợp qc.csv với các thành viên khác và chốt quyết định |

P2 đã kiểm 10 box mẫu theo xác nhận trực tiếp trong chat: 8 mẫu vòng 2 (4 lo1 + 4 lo2) và 2 mẫu lo6 vòng 3. Đây là số mẫu/lượt tối thiểu được ghi nhận, không bao gồm các lần mở lại nếu có. Chưa cung cấp giờ mở hay mức độ lỗi; P3 đối chiếu nhật ký để tránh trùng và ghi đúng tổng thực tế. P2 đã chốt giữ mọi thay đổi trong hai snapshot sau khi được thông báo các khác biệt. Đã có quan sát vòng 3 lo6 và đủ 20 đánh giá QC lo1–lo2 của P2; chưa đối chiếu T7 hoặc quyết định Release/Hold/Rework cuối của nhóm.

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

## Kết quả xác minh lo6 vòng 3 · P2

P1 bàn giao lo6 chưa batch fix, nguồn xác minh là `data/lo6/prelabel.json` gốc, 192 box/6 frame. P2 rút 2 mẫu mới trước mở CVAT bằng seed **`01:lo6`**, loại bốn mẫu P1 đã soi (`s02f34:p24`, `s05f41:p3`, `s01f43:p35`, `s02f34:p26`), chỉ lấy trong bán kính ngang 50 m. Sắp (frame,box_id), dùng random.Random(seed).choice; mẫu thứ hai ưu tiên frame khác. Nguồn gốc SHA256: `d6fad5f9c3fda093d0ee7e3ba692d807bfbf608ee360e1dae2778aa16a0d8fb9`.

| Frame/box gốc | Class / pp_id | Quan sát P2 cung cấp | Thao tác trên task local |
|---|---|---|---|
| s01f43:p36 | Cyclist / 738 | Kích thước chưa ôm đúng vật, E3; chưa cung cấp đo đáy-mặt đường để xác nhận E2/L-Z | P2 đã chỉnh kích thước; bản xuất xác nhận thay đổi L/H và tâm do thao tác chỉnh |
| s03f57:p31 | Car / 980 | Không có xe thật tương ứng, E6 | P2 đã xóa; bản xuất mới xác nhận box không còn |

Đối chiếu snapshot do P2 xuất từ CVAT task/job 55: **191 box, đủ 6 frame**; chỉ xóa pp_id=980, chỉ một box thay hình học là pp_id=738, không thêm box hoặc sửa các box khác. Snapshot đầu chưa phản ánh thay đổi; P2 đã Save và xuất lại. Bản dùng đối chiếu là snapshot mới `lo6-round3-20261212-092812`, SHA256 JSON `1843a72ace65a0924d95b17b925c3c7fdc50c095c2dcd7b17f481f094afe61c3`.

Thông số pp_id=738 trước → sau: L **1,93190 → 1,13153 m**, W **0,77820 → 0,77820 m**, H **1,74080 → 1,24057 m**; tâm (x,y,z) từ **(-19,98250; -9,54650; -0,08660)** thành **(-19,83253; -9,54117; -0,33671) m**, yaw giữ 0,0355 rad. Đây là số thay đổi nhãn được kiểm từ file, không phải số đo chứng minh L-Z hoặc độ đúng sau sửa. L/H sau chỉnh nằm ngoài khoảng tham chiếu Cyclist; cần P1/P4 kiểm vật thật và quyết định phiên bản trước QC, không tự khẳng định bản chỉnh tốt hơn.

**Kết luận độc lập của P2:** hai mẫu cho thấy lỗi kích thước đơn lẻ và box ma; chưa cung cấp đủ bằng chứng trực quan để xác nhận lỗi độ cao hàng loạt L-Z. Không suy hai mẫu này chứng minh toàn lo6 không có L-Z; chưa có căn cứ từ lượt kiểm này để đổi đề xuất Hold của P1 thành Release. Quyết định cuối do P4 tổng hợp với QC, không ghi thay phán quyết nhóm.

**Bàn giao P3/P1/P4:** P3 ghi hai lượt `pass=3`, `reviewer=P2`, `opened=Y`, seed `01:lo6`, lần lượt E3 và E6; mức độ và giờ mở chưa được P2 cung cấp nên chưa tự điền. Không ghép trùng nếu đã ghi. Các thao tác local đã Save nhưng chưa thành bản `lo6_fixed.json` chính thức của nhóm: repo vẫn giữ nguồn gốc lo6 theo bàn giao P1; snapshot CSV/JSON và bản kiểm chứng chỉ lưu local/. P1/P4 cần thống nhất trước QC có tiếp nhận chỉnh lẻ này hay tiếp tục dùng bản gốc; nếu tiếp nhận phải công bố đúng phiên bản rồi rút QC theo hash mới. Không dùng ảnh chụp/point cloud trong bài nộp.

## QC chính thức · P2 · lo1 và lo2

Dùng đúng danh sách 60 mẫu từ main commit `326d910`, P2 nhận 20 mẫu (lo1=11, lo2=9). Các lot/frame/box_id/class/lot_sha256 giữ nguyên; chỉ điền reviewer, code, level, note ở 20 dòng lo1–lo2. QC trên task riêng đã nạp bản fixed đóng băng, chỉ đánh giá, không chỉnh sửa hoặc xóa annotation; không lấy lại kết luận T4 làm kết quả QC.

Kết quả do P2 quan sát và xác nhận trực tiếp trong chat:

| Lô | Số mẫu | OK | E3 kích thước | E6 không có xe thật | E7 lệch tâm | Mức của lỗi |
|---|---:|---:|---:|---:|---:|---|
| lo1 | 11 | 2 | 1 | 3 | 5 | Cả 9 lỗi là nhe theo xác nhận P2 |
| lo2 | 9 | 9 | 0 | 0 | 0 | OK để trống level |
| **Tổng P2** | **20** | **11** | **1** | **3** | **5** | **9 nhe; 0 chinh; 0 nang** |

Lo1 theo thứ tự qc.csv: E3 ở s01f29:p29; E7 ở s01f59:p29, s03f21:p16, s04f15:p24, s05f39:p34, s05f39:p41; E6 ở s03f21:p11, s04f15:p4, s04f15:p16; OK ở s03f49:p29 và s03f49:p34. P2 đã xác nhận mọi ghi chú “lệch” là lệch tâm, không phải lệch hướng, và tất cả chín lỗi đều mức nhẹ. Mức lỗi không được AI tự gán. Lo2 cả 9 mẫu đều được P2 xác nhận OK.

Đã đối chiếu 20/20 dòng P2 hợp lệ theo qc_contract và hash bản cuối. Không đổi 40 dòng thuộc lô khác, không tự rút mẫu mới hay thay lot_sha256. QC này là lượt riêng, không cộng vào 40 lượt T4. Chưa kết luận QC của cả nhóm đủ 60; P4 nhận kết quả P2, ghép phần những người khác, chạy summary và hoàn thiện decision.md/diagnosis.json.
