# Báo cáo Day 14 — Nguyen Quang Thuc — 2A202603116

- Mã học viên dùng với `--student`: `116`
- `seed_tag` trong `frames_A.txt`: `393590736f`

## 1. Dự đoán trước sweep (bước 5b)

Tôi dự đoán tăng `score_thr` sẽ giảm công sửa nhiều nhất vì cả ba frame có số box dự đoán lớn hơn đáng kể so với nhãn sau review (66 box so với 31 box). Tôi ưu tiên giảm box thừa, nhưng chấp nhận rủi ro bỏ sót một số vật thể có score thấp.

## 2. Tập A: sửa tay và tune

| Cấu hình | Xóa | Thêm | Sửa | Chi phí |
|---|---:|---:|---:|---:|
| Gốc | 36 | 1 | 0 | 11.8 |
| `best_config.json` | 9 | 4 | 0 | 6.7 |

- Tham số đã đổi trong `best_config.json`: `score_thr=0.5`; `min_points=0`.
- Kết quả leave-one-out: `s01f17` chọn `score_thr=0.3, min_points=10` → 4.3; `s03f07` chọn `score_thr=0.5, min_points=0` → 3.9; `s04f45` chọn `score_thr=0.3, min_points=10` → 1.5.
- Cấu hình không hoàn toàn ổn định trên từng frame vì leave-one-out chọn hai cấu hình khác nhau. Cấu hình toàn tập vẫn là `score_thr=0.5, min_points=0`, với chi phí thấp nhất 6.7.

## 3. Trước/sau (bước 8)

![so sánh](../../d14_116/compare/s01f17.jpg)

- `scripts/pp_compare.py` báo giảm 43% công sửa trên tập A, từ 11.8 xuống 6.7.
- Hướng dự đoán tăng `score_thr` phù hợp với kết quả sweep. Đó là dự đoán đúng.

## 4. Tập B

Số đo từ `scripts/pp_prelabel.py --frames d14_116/frames_B.txt --config d14_116/best_config.json --gt d14_116/ref_B.json`:

| Xóa | Thêm | Sửa | Chi phí |
|---:|---:|---:|---:|
| 51 | 26 | 6 | 44.3 |

- Car là loại box tốn thời gian sửa nhiều nhất, do pre-label là 147 nhãn sau review chỉ còn 120 nhãn, tức chênh lệch dư 27.

## 5. Giới hạn

- Chỉ có 3 frame được dùng để tune nên cấu hình có thể bị overfit.
- PointPillars được huấn luyện trên KITTI, không phải dữ liệu VF; model có thể bỏ sót vật thể và không có class Truck/Bus trong đầu ra gốc.
- Chi phí `0.3·xóa + 1.0·thêm + 0.5·sửa` là công thức quy ước, không phải thời gian sửa thực tế.

## 6. Bonus: PointPillars chạy bên trong CVAT bằng Nuclio

- Function: `pp-116-bonus`, trạng thái `ready`.
- CVAT validation task: `D14-116BONUS-A`, task ID `58`, job ID `52`.
- Request Lambda hoàn tất với threshold `0.5`.
- Ngay sau khi Lambda chạy, CVAT tạo 36 cuboid và khớp `36/36` với output
  offline `best_config.json` theo cùng label và tâm trong `0.5 m`.
- Sau khi review thủ công, task còn 32 cuboid; so khớp hiện tại là `26/36`
  trong `0.5 m`. Đây là trạng thái sau chỉnh sửa, không phải lỗi triển khai.

| Frame | Offline | CVAT sau review | Khớp trong 0.5 m |
|---|---:|---:|---:|
| `s01f17` | 14 | 10 | 5 |
| `s03f07` | 14 | 14 | 14 |
| `s04f45` | 8 | 8 | 7 |
| **Tổng** | **36** | **32** | **26** |

Chi tiết triển khai và bảng so khớp: [`bonus/nuclio_pp_116/`](../../bonus/nuclio_pp_116/README.md).
