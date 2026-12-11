# Pre-label có tiết kiệm công không · Nhóm N01

Frame Day 24 đã đo: s05f45 · bản CSV sau khi sửa: `local/t1_final.csv` · lệnh: `python scripts/prelabel.py cost local/t1_pre.csv local/t1_final.csv --frame s05f45`

| So sánh | Giữ nguyên | Sửa | Xóa | Thêm | Công sửa (0,3·xóa + 1·thêm + 0,5·sửa) |
|---|---:|---:|---:|---:|---:|
| pre-label → bản bạn sửa | 14 | 3 | 0 | 1 | 2.5 |
| pre-label → Day 24 v1 | 10 | 1 | 6 | 1 | 3.3 |
| bản bạn sửa → Day 24 v1 | 10 | 2 | 6 | 0 | 2.8 |

Vẽ mới toàn bộ tốn 1 × số box (18 công với bản sau sửa; 12 công với bản Day 24 v1). Sửa pre-label tiết kiệm được: **15,5 công (86,1%)** trên bản bạn sửa (2,5 so với 18) và **8,7 công (72,5%)** khi đối chiếu với Day 24 v1 (3,3 so với 12). Sau lượt sửa, độ lệch so với Day 24 v1 giảm từ 3,3 xuống 2,8 và không còn bỏ sót vật thật trong bán kính 50 m (`thêm = 0`); 6 box còn chênh ở mục xóa chủ yếu là các box `pp_id ≥ 10` nằm ngoài phạm vi 10 box đầu ưu tiên kiểm.

Một lỗi `checks.py` bắt được: **E2 (`R_DAY`)** trên `p8` (`pp_id=7`, `Car`, `pp_score=0.60`) — đáy box gốc nằm ở `z − h/2 = −0,83 m`, bay cao hơn mặt đường khoảng 0,9 m (khớp thực tế phải hạ xuống `z = −0,51 m`, `h = 2,26 m`). · Một lỗi nó bỏ sót: **E4 (sai class)** trên `p13` (`pp_id=12`, `pp_score=0.45`) — xe cỡ lớn (Truck/Bus) bị model dự đoán thành `Car` với kích thước `4,80 × 2,01 × 1,99 m` vẫn nằm trong khoảng Bảng 4.3 nên `R_SIZE` không cảnh báo; ngoài ra script cũng bỏ sót lỗi **E5** (thiếu box cho xe thật tại `x = 2,95 m, y = 44,45 m`).

## 3 box tôi tin

| Frame | box_id | Class | pp_score | Vì sao tin |
|---|---|---|---|---|
| s05f45 | p1 (`pp_id=0`) | Car | 0.96 | Cách LiDAR 15,4 m, 728 điểm trong box, kích thước 4,29 × 1,75 × 1,43 m và đáy −1,82 m bám sát mặt đường; khớp trên cả 3 góc nhìn và giữ nguyên 100% ở bản sửa lẫn Day 24 v1. |
| s05f45 | p2 (`pp_id=1`) | Car | 0.94 | Cách LiDAR 11,9 m, mật độ điểm rất dày (1.125 điểm), kích thước 4,71 × 1,83 × 1,51 m và yaw 1,56 rad khớp đúng hướng xe trên camera; không cần chỉnh sửa. |
| s05f45 | p4 (`pp_id=3`) | Car | 0.92 | Cách 28,4 m, có 196 điểm LiDAR phủ đều thân xe, kích thước 4,60 × 1,77 × 1,57 m nằm gọn trong Bảng 4.3; giữ nguyên ở cả bản sửa lẫn Day 24 v1. |

## 3 box tôi không tin

| Frame | box_id | Class | pp_score | Vì sao không tin |
|---|---|---|---|---|
| s05f45 | p8 (`pp_id=7`) | Car | 0.60 | Đáy box gốc lệch cao hơn mặt đường rõ rệt (`z = +0,06 m`, đáy −0,83 m, bị `checks.py` cắm cờ `E2 / R_DAY`) và thiếu chiều rộng/cao so với xe van phía trước; phải chỉnh về `z = −0,51 m`, `w = 2,26 m`, `h = 2,26 m`. |
| s05f45 | p13 (`pp_id=12`) | Car | 0.45 | Xe cỡ lớn ở khoảng cách 34,7 m bị model nhận nhầm thành `Car` và bó hẹp kích thước (`4,80 × 2,01 × 1,99 m`); phải đổi class và mở rộng lên `7,70 × 2,32 × 3,16 m`. |
| s05f45 | p14 (`pp_id=13`) | Car | 0.41 | Box ma nằm ngay tâm xe thu dữ liệu (`x = −0,42 m`, `y = −0,09 m`), điểm tin cậy thấp (0,41) và bị `checks.py` cắm cờ `E2 / R_DAY`; bị xóa ở bản Day 24 v1. |

Tôi tin model ở **lớp `Car` trong bán kính < 30 m có `pp_score ≥ 0,85` và nhiều điểm LiDAR (`≥ 100` điểm)** vì các box nhóm này (`p1`, `p2`, `p4`, `pp_score` 0,92–0,96) đều ôm khít thân xe, bám sát mặt đường và giúp giữ nguyên 14/17 box (tiết kiệm 72,5%–86,1% công vẽ mới); ngược lại không tin các box có **`pp_score ≤ 0,60`**, **xe cỡ lớn (Truck/Bus/van)** và **vùng ngay sát xe thu dữ liệu** vì dễ xảy ra lệch độ cao đáy (`E2`), nhận nhầm class (`E4`) và box ma (`E6`).
