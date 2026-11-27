# Day 14 bonus — PointPillars in CVAT/Nuclio

This folder is a self-contained Nuclio detector function for the Day 14 3D
bonus. `main.py` parses the binary `x y z rgb` PCD sent by CVAT, reverses the
lab's grayscale/log intensity encoding, runs the same `vf_pp.Detector`, and
returns CVAT cuboid shapes.

## Local deployment

From this folder's parent, with CVAT serverless enabled:

```powershell
nuctl create project cvat --platform local
nuctl deploy --project-name cvat --path .\bonus\nuclio_pp_116 --file .\bonus\nuclio_pp_116\function.yaml --platform local
nuctl get functions --platform local
```

The function needs the sibling `vf_pp/` and `third_party/PointPillars/` copies
provided in this directory. The dashboard should remain bound to localhost.

## Validation result

The function was deployed as `pp-116-bonus` and reached `ready` state. CVAT
task 58 was auto-annotated at threshold `0.5`; immediately after Lambda, all
36 cuboids matched the offline `best_config.json` output by label and centre
within `0.5 m`. The task was then manually reviewed; the current state has 32
cuboids, of which 26/36 remain within that comparison criterion.
Detailed evidence is in [evidence.md](evidence.md). Open task 58 in CVAT for
the required visual review and screen recording.
