"""Nuclio adapter for the lab's CPU-only PointPillars detector.

CVAT sends a binary PCD in body['image'].  The lab writer stores grayscale
intensity in the PCD rgb field, so this module reverses the same log mapping
used by scripts/vf_common.py before calling vf_pp.
"""

from __future__ import annotations

import base64
import json
import math
import struct

import numpy as np

from vf_pp.core import Config, Detector, VF_NAMES


def _header_and_body(blob: bytes) -> tuple[dict[str, str], bytes]:
    marker = b"DATA binary\n"
    pos = blob.find(marker)
    if pos < 0:
        marker = b"DATA binary\r\n"
        pos = blob.find(marker)
    if pos < 0:
        raise ValueError("PCD must contain DATA binary")
    header = {}
    for raw in blob[:pos].decode("ascii").splitlines():
        parts = raw.split(maxsplit=1)
        if len(parts) == 2:
            header[parts[0].upper()] = parts[1].strip()
    return header, blob[pos + len(marker):]


def _gray_to_intensity(gray: np.ndarray) -> np.ndarray:
    # Exact inverse of vf_common.intensity_gray, up to its integer rounding.
    gray = gray.astype(np.float32)
    out = np.zeros_like(gray)
    mask = gray > 40.0
    out[mask] = np.expm1((gray[mask] - 40.0) / 215.0 * math.log1p(50.0))
    return out


def parse_pcd(blob: bytes) -> np.ndarray:
    header, body = _header_and_body(blob)
    fields = header.get("FIELDS", "x y z rgb").split()
    sizes = [int(v) for v in header.get("SIZE", "4 4 4 4").split()]
    types = header.get("TYPE", "F F F U").split()
    counts = [int(v) for v in header.get("COUNT", "1 " * len(fields)).split()]
    if len(fields) != 4 or fields[:3] != ["x", "y", "z"] or fields[3] != "rgb":
        raise ValueError(f"unsupported PCD fields: {fields}")
    if sizes != [4, 4, 4, 4] or types[:3] != ["F", "F", "F"] or counts != [1, 1, 1, 1]:
        raise ValueError("expected float32 x/y/z and uint32 rgb PCD")
    n = int(header.get("POINTS", header.get("WIDTH", "0")))
    record_size = sum(s * c for s, c in zip(sizes, counts))
    if record_size != 16 or len(body) < n * record_size:
        raise ValueError(f"invalid PCD body: points={n}, bytes={len(body)}")
    raw = np.frombuffer(body[: n * 16], dtype=np.dtype([("x", "<f4"), ("y", "<f4"),
                                                         ("z", "<f4"), ("rgb", "<u4")]))
    rgb = raw["rgb"]
    gray = ((rgb >> 16) & 255).astype(np.float32)
    return np.column_stack((raw["x"], raw["y"], raw["z"], _gray_to_intensity(gray))).astype(np.float32)


def init_context(context):
    context.user_data.detector = Detector(Config())


def _request_body(event) -> dict:
    body = event.body
    if isinstance(body, bytes):
        body = body.decode("utf-8")
    return body if isinstance(body, dict) else json.loads(body)


def handler(context, event):
    body = _request_body(event)
    points = parse_pcd(base64.b64decode(body["image"]))
    detector = context.user_data.detector
    threshold = body.get("threshold")
    cfg = detector.cfg
    if threshold is not None:
        cfg = Config.from_dict({**cfg.to_dict(), "score_thr": float(threshold)})
        detector.set_config(cfg)
    boxes = detector.detect(points)
    results = []
    for box in boxes:
        results.append({
            "type": "cuboid",
            "label": VF_NAMES[box["label"]],
            "confidence": f"{box['score']:.4f}",
            "points": [float(box["x"]), float(box["y"]), float(box["z"]),
                       0.0, 0.0, float(box["yaw"]), float(box["length"]),
                       float(box["width"]), float(box["height"]),
                       0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0],
        })
    return context.Response(body=json.dumps(results), content_type="application/json", status_code=200)
