# Báo cáo nhóm · Day 25 · Nhóm 01

- **Mã nhóm:** `01` · **Lớp:** `K5-L23`
- **Phân công thành viên:** xem đầy đủ MSSV và vai trò tại [TEAM.md](../../TEAM.md)
  - `P1` (`2A202603031`): Thiết lập repo & máy chung, viết và chạy `src/batch_checks.py` (T3), chạy `batch_report_sau_sua.json`, T4 (`lo1/lo2` V1, `lo6` V2, `lo5` V3), QC `lo5`, quản lý các mốc Git (`lock-d25`, `submit-d25`).
  - `P2` (`2A202603146`): Lập kế hoạch kiểm định và ngân sách (`ket-qua/audit_plan.md`, T2), T4 (`lo3` V1, `lo1/lo2` V2, `lo6` V3), QC `lo1/lo2`.
  - `P3` (`2A202603176`): Quản lý nhật ký mở box (`audit_log.csv`), nhật ký sửa (`fix_log.csv`), ngân sách 40/40 lượt, báo cáo lỗi model và phiếu lỗi T5 (`model_defect_report.md`, `tickets/TK-1..3.md`), T4 (`lo4` V1, `lo3` V2, `lo1/lo2` V3).
  - `P4` (`2A202603143`): Tổ chức rút mẫu và tổng hợp QC độc lập 60 box (`qc.csv`), tổng hợp quyết định và chẩn đoán (`decision.md`, `diagnosis.json`), T4 (`lo5` V1, `lo4` V2, `lo3` V3), QC `lo3/lo4`.
  - `P5` (`2A202603147`): Đo công sửa pre-label Day 24 (`prelabel_report.md`, T1), T4 (`lo6` V1, `lo5` V2, `lo4` V3), QC `lo6`, tổng hợp slide (`ket-qua/present.pdf`) và báo cáo nhóm (`report/team/group_report.md`).

---

## 1. Bảng tổng hợp kiểm định 6 lô (`lo1`–`lo6`)

| Lô | Box ≤ 50 m (trước → sau) | Cảnh báo T3 (`batch_report.json`) | Chẩn đoán & Tệp cuối (`diagnosis.json`) | Lượt soi (`audit_log`) | Kết quả QC độc lập (`qc.csv`) | Phán quyết & `root_cause` |
|---|---:|---|---|---:|---|---|
| `lo1` | 219 → 216 | `L-NONE` | `L-NONE` · `lo1_fixed.json` (xóa 3 `E6`, sửa 1 `E7`, đổi 1 `E4` Car→Bus) | 6 (4+2) | 2/11 `OK`, 9 lỗi nhẹ (`5 E7, 3 E6, 1 E3`), 0 lỗi chính/nặng | **Release** (–) |
| `lo2` | 114 → 113 | `L-XY` (Car) | `L-XY` (Car) · `lo2_fixed.json` (xóa 1 `E6`, chỉnh 3 box) | 6 (4+2) | 9/9 `OK` *(nhưng `batch_report_sau_sua` vẫn `L-XY`)* | **Rework** (`model`) |
| `lo3` | 183 → 180 | `L-NONE` | `L-NONE` · `lo3_fixed.json` (xóa 3 `E6`, xoay 1 `E1` Cyclist) | 6 (4+2) | 6/13 `OK`, 4 `E6` nặng, 3 `E4` nặng | **Rework** (`model`) |
| `lo4` | 170 → 169 | `L-NONE` *(100% Car ngoài B4.3)* | `L-NONE` · `lo4_fixed.json` (xóa 1 `E6`, dịch 1 `E7`, hoàn tác `pp_id=268`) | 10 (8+2) | 4/8 `OK`, 4 `E4` nặng; V3 `P5` xác nhận `E3` trên xe thật | **Rework** (`model`) |
| `lo5` | 182 → 182 | `L-NONE` | `L-NONE` · giữ `prelabel.json` gốc (không sửa hàng loạt) | 6 (4+2) | 2/8 `OK`, 4 `E6` chính, 1 `E7` chính, 1 `E1` chính | **Rework** (`model`) |
| `lo6` | 192 → 192 | `L-Z` (Car, Cyclist) | `L-Z` (Car, Cyclist) · giữ `prelabel.json` gốc | 6 (4+2) | 1/11 `OK`, 4 `E2` (-0,38 đến -0,56 m), 5 `E6`, 1 `E4` nặng | **Rework** (`model`) |

- **Ngân sách kiểm định:** Đúng **40/40 lượt** (`opened=Y` trong [`ket-qua/audit_log.csv`](../../ket-qua/audit_log.csv)), không vượt trần (36 lượt chính + 4 lượt dự phòng chuyển sang `lo4` đã ghi thay đổi trong [`ket-qua/audit_plan.md`](../../ket-qua/audit_plan.md)).
- **QC độc lập:** Đủ **60/60 box** trên đúng tệp cuối (khớp `lot_sha256`, mỗi lô ≥ 8 box, `seed="01"`).

---

## 2. Dẫn chứng theo từng chặng trong [`ket-qua/`](../../ket-qua/)

- **T1 · Đo mốc công sửa Day 24:** [`ket-qua/prelabel_report.md`](../../ket-qua/prelabel_report.md) — Frame `s05f45`: công sửa `2,5` so với vẽ mới `18` (**tiết kiệm 86,1%**); đối chiếu Day 24 v1 giảm từ `3,3` (**tiết kiệm 72,5%**) xuống `2,8` (`thêm = 0`).
- **T2 · Kế hoạch & ngân sách:** [`ket-qua/audit_plan.md`](../../ket-qua/audit_plan.md) — Giả thuyết bác bỏ được H1–H4, ngân sách 40 lượt, quy ước seed `"01"` và nhật ký thay đổi phân bổ 4 lượt dự phòng.
- **T3 · Script sàng lọc cả lô:** [`src/batch_checks.py`](../../src/batch_checks.py), [`ket-qua/batch_report.json`](../../ket-qua/batch_report.json), [`ket-qua/flags.csv`](../../ket-qua/flags.csv), [`ket-qua/script_note.md`](../../ket-qua/script_note.md) — Sàng lọc `1.060/1.092` box ≤ 50 m (36 frame), xuất `1.510` dòng cờ ứng viên trên `909` box; 19/19 kiểm thử tổng hợp PASS.
- **T4 · Nhật ký audit, sửa & đo lại sau sửa:** [`ket-qua/audit_log.csv`](../../ket-qua/audit_log.csv), [`ket-qua/fix_log.csv`](../../ket-qua/fix_log.csv), [`ket-qua/batch_report_sau_sua.json`](../../ket-qua/batch_report_sau_sua.json) (`1.496` dòng cờ, giảm 14 cờ) và 4 tệp bản sửa [`lo1_fixed.json`](../../ket-qua/lo1_fixed.json), [`lo2_fixed.json`](../../ket-qua/lo2_fixed.json), [`lo3_fixed.json`](../../ket-qua/lo3_fixed.json), [`lo4_fixed.json`](../../ket-qua/lo4_fixed.json).
- **T5 · Báo cáo lỗi model & phiếu lỗi:** [`ket-qua/model_defect_report.md`](../../ket-qua/model_defect_report.md) (bảng `batch × class × khoảng cách`, so sánh Day 24) và 3 phiếu lỗi [`TK-1.md`](../../ket-qua/tickets/TK-1.md), [`TK-2.md`](../../ket-qua/tickets/TK-2.md), [`TK-3.md`](../../ket-qua/tickets/TK-3.md).
- **T6 · QC độc lập & quyết định khóa `lock-d25`:** [`ket-qua/qc.csv`](../../ket-qua/qc.csv), [`ket-qua/decision.md`](../../ket-qua/decision.md), [`ket-qua/diagnosis.json`](../../ket-qua/diagnosis.json).
- **T7–T8 · Slide trình bày & báo cáo cá nhân:** [`ket-qua/present.pdf`](../../ket-qua/present.pdf) (5 slide chỉ dùng bảng, biểu đồ, sơ đồ) và 5 báo cáo cá nhân kèm đủ 3 câu Exit Ticket trong [`report/team/`](./).

---

## 3. Tự đối chiếu, điều nhóm bỏ sót và lý do giữ nguyên phán quyết

### Điều nhóm bỏ sót (tự rà soát từ số liệu T3–T4–T6)
1. **`lo4` lỗi co kích thước `Car` (`E3`):** `100%` (`135/135`) `Car` ở `lo4` nằm ngoài Bảng 4.3 (`median 3,54 × 1,49 × 1,27 m` so với chuẩn `3,8–5,3 × 1,7–2,1 × 1,4–2,1 m`), nhưng quy tắc H2 (`L-SIZE`) không kích hoạt vì độ lệch so với trung vị các lô đối chiếu nằm sát biên `15%`. Do đó nhóm chưa thử phép sửa hàng loạt `fix_lot.py --scale` ở T4; tới Vòng 3 `P5` mở `s02f27:p5` (`pp_id=8`) mới xác nhận rõ `E3` trên xe thật.
2. **`lo6` lỗi độ cao `L-Z` chưa được sửa hàng loạt ở T4:** Script T3 đã cảnh báo đúng `L-Z` (`Car` `+0,510 m`, `Cyclist` `+0,670 m`), nhưng ở Vòng 2 `P1` mở trúng `3/4` box ma `E6` nên thận trọng giữ nguyên gốc chưa chạy `fix_lot.py --dz`. Đến QC độc lập của `P5` (11 box) mới xác nhận `4/11` box vật thật bị lệch đáy `E2` (`dbase = -0,38` đến `-0,56 m` trên 3 frame) cùng `1` lỗi `E4` (`-0,76 m`).
3. **Giới hạn của script sàng lọc & thao tác CVAT:** Script T3 chưa đo tự động `E4` (sai class), `E5` (thiếu box) và `E8` (occlusion); PCA trên cụm điểm không phân biệt được đầu–đuôi (bỏ sót `Cyclist` ngược hướng `lo3 s05f24:p30`); và 4 lượt dự phòng đã phải dùng bù cho 4 box chạm nhầm ngoài mẫu ở `lo4`.

### Lý do giữ nguyên phán quyết đã khóa (`diagnosis.json`)
- Nhóm **giữ nguyên toàn bộ 6 phán quyết** trong [`ket-qua/diagnosis.json`](../../ket-qua/diagnosis.json) (không tạo `ket-qua/verdict_revised.json`, không chỉnh sửa bất kỳ tệp nào đã khóa ở `lock-d25`) vì mỗi phán quyết đều gắn trực tiếp với bằng chứng số liệu đã kiểm chứng:
  - `lo1` → **Release** (`batch_report_sau_sua` `L-NONE`, QC 11/11 không lỗi chính).
  - `lo2`, `lo6` → **Rework** (`model`) do cảnh báo cấp lô (`L-XY` ở `lo2`, `L-Z` kèm 10/11 box lỗi ở `lo6`) vẫn còn nguyên sau T4.
  - `lo3`, `lo4`, `lo5` → **Rework** (`model`) do tỷ lệ lỗi chính/nặng lặp lại trên mẫu QC độc lập đều vượt ngưỡng `30%` (`lo3`: `7/13`, `lo4`: `4/8` kèm `100%` Car ngoài Bảng 4.3, `lo5`: `6/8`), không đủ điều kiện phát hành ngay.
