# Báo cáo Day 14 — Nguyen Quang Thuc — 2A202603116

- Mã học viên dùng với `--student`: `116`
- `seed_tag` trong `frames_A.txt`: `393590736f`

## 1. Dự đoán trước sweep (bước 5b)

Tôi dự đoán tăng `score_thr` sẽ giảm công sửa nhiều nhất vì cả ba frame có số box dự đoán lớn hơn đáng kể so với nhãn sau review (66 box so với 31 box). Tôi ưu tiên giảm box thừa, nhưng chấp nhận rủi ro bỏ sót một số vật thể có score thấp.

## 2. Tập A: sửa tay và tune

| Cấu hình | Xóa | Thêm | Sửa | Chi phí |
|---|---:|---:|---:|---:|
| Gốc | 36 | 1 | 0 | 11.8 |
| `best_config.json` | | | | |

- Tham số đã đổi trong `best_config.json`: ...
- Kết quả leave-one-out: ...
- Cấu hình có ổn định trên từng frame không? Vì sao tôi vẫn chọn (hoặc không chọn) nó: ...

## 3. Trước/sau (bước 8)

![so sánh](../../d14_116/compare/<frame>.jpg)

- `scripts/pp_compare.py` báo giảm (hoặc tăng) ...% công sửa trên tập A.
- Dự đoán ở mục 1 đúng hay sai? Giải thích bằng số box xóa/thêm/sửa: ...

## 4. Tập B

Số đo từ `scripts/pp_prelabel.py --frames d14_116/frames_B.txt --config d14_116/best_config.json --gt d14_116/ref_B.json`:

| Xóa | Thêm | Sửa | Chi phí |
|---:|---:|---:|---:|
| | | | |

- Loại box tốn công sửa nhất ở tập B: ...

## 5. Giới hạn

- ...
- ...
