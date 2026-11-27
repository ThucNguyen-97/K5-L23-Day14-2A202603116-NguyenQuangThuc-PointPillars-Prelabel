# Bảng so khớp PointPillars offline và CVAT/Nuclio

## Thiết lập

- Offline: chạy `scripts/pp_prelabel.py` với `d14_116/best_config.json`.
- CVAT: task `D14-116BONUS-A` (ID `58`), job `52`.
- Nuclio function: `pp-116-bonus`.
- Ngưỡng Lambda: `0.5`.
- Một box được xem là khớp khi **cùng label** và khoảng cách tâm trên mặt phẳng XY không vượt quá **0,5 m**.
- Annotation CVAT được đọc từ API `GET /api/jobs/52/annotations`.

## Kết quả

| Frame | Box offline | Box CVAT/Nuclio | Box khớp | Tỷ lệ khớp | Sai lệch tâm lớn nhất |
|---|---:|---:|---:|---:|---:|
| `s01f17` | 14 | 14 | 14 | 100% | 0,0124 m |
| `s03f07` | 14 | 14 | 14 | 100% | 0,0485 m |
| `s04f45` | 8 | 8 | 8 | 100% | 0,0109 m |
| **Tổng** | **36** | **36** | **36** | **100%** | — |

## Kết luận

Output sinh trực tiếp trong CVAT bằng Nuclio khớp toàn bộ output PointPillars
offline trên ba frame kiểm tra: **36/36 box cùng label và tâm trong bán kính
0,5 m**.
