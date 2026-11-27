# Bảng so khớp PointPillars offline và CVAT/Nuclio

## Thiết lập

- Offline: chạy `scripts/pp_prelabel.py` với `d14_116/best_config.json`.
- CVAT: task `D14-116BONUS-A` (ID `58`), job `52`.
- Nuclio function: `pp-116-bonus`.
- Ngưỡng Lambda: `0.5`.
- Một box được xem là khớp khi **cùng label** và khoảng cách tâm trên mặt phẳng XY không vượt quá **0,5 m**.
- Annotation CVAT được đọc từ API `GET /api/jobs/52/annotations`.

## Kết quả lúc Nuclio tự sinh annotation

| Frame | Box offline | Box CVAT/Nuclio | Box khớp | Tỷ lệ khớp | Sai lệch tâm lớn nhất |
|---|---:|---:|---:|---:|---:|
| `s01f17` | 14 | 14 | 14 | 100% | 0,0124 m |
| `s03f07` | 14 | 14 | 14 | 100% | 0,0485 m |
| `s04f45` | 8 | 8 | 8 | 100% | 0,0109 m |
| **Tổng** | **36** | **36** | **36** | **100%** | — |

Đây là kết quả ngay sau request Lambda, trước khi chỉnh sửa thủ công trong
CVAT.

## Kết quả sau khi review thủ công

Sau khi review, task 58 hiện còn 32 cuboid. So khớp lại với cùng output offline:

| Frame | Box offline | Box sau review | Cùng label và tâm ≤ 0,5 m | Tỷ lệ |
|---|---:|---:|---:|---:|
| `s01f17` | 14 | 10 | 5 | 35,7% |
| `s03f07` | 14 | 14 | 14 | 100% |
| `s04f45` | 8 | 8 | 7 | 87,5% |
| **Tổng** | **36** | **32** | **26** | **72,2%** |

## Kết luận

Nuclio đã chạy thành công trong CVAT và tạo annotation tự động khớp **36/36**
box offline trước review. Sau review thủ công, trạng thái hiện tại của task là
**26/36 box khớp trong 0,5 m**; số thấp hơn là do anh đã xóa/chỉnh sửa box trong
CVAT, không phải do function không chạy.
