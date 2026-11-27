# Bonus evidence — CVAT/Nuclio PointPillars

- Function: `pp-116-bonus`
- Nuclio state: `ready`, 1/1 replica
- CVAT validation task: `D14-116BONUS-A`, task ID `58`, job ID `52`
- Lambda request: `action=autoannotate&target=task&target_id=58`
- Request result: `finished`, progress `100%`, threshold `0.5`
- Output from CVAT API immediately after Lambda: 36 cuboids
- Current output after manual review: 32 cuboids

| Frame | Offline `best_config.json` | CVAT/Nuclio | Same-label centre match within 0.5 m | Max centre delta |
|---|---:|---:|---:|---:|
| s01f17 | 14 | 14 | 14/14 | 0.0124 m |
| s03f07 | 14 | 14 | 14/14 | 0.0485 m |
| s04f45 | 8 | 8 | 8/8 | 0.0109 m |
| **Total** | **36** | **36** | **36/36** | — |

The comparison uses the same label and nearest centre in the XY plane. The
CVAT annotations were obtained from `GET /api/jobs/52/annotations`; no export
file was used. The initial 36/36 result is the direct function-vs-offline
check. After manual edits, the current task state is 26/36 within 0.5 m.
