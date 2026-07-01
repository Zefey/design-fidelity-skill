#!/usr/bin/env python3
"""Compare same-size screenshots and emit a red visual diff plus metrics."""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

try:
    from PIL import Image, ImageChops, ImageStat
except ImportError as exc:
    raise SystemExit(
        "Pillow is required. Use an existing environment with Pillow or a browser overlay."
    ) from exc


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path)
    parser.add_argument("actual", type=Path)
    parser.add_argument("--output", type=Path, default=Path("diff.png"))
    parser.add_argument("--json", dest="json_output", type=Path)
    parser.add_argument("--threshold", type=int, default=16)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if not 0 <= args.threshold <= 255:
        raise SystemExit("--threshold must be between 0 and 255")

    reference = Image.open(args.reference).convert("RGB")
    actual = Image.open(args.actual).convert("RGB")
    if reference.size != actual.size:
        raise SystemExit(
            f"Image dimensions differ: reference={reference.size}, actual={actual.size}"
        )

    difference = ImageChops.difference(reference, actual)
    red, green, blue = difference.split()
    max_channel = ImageChops.lighter(ImageChops.lighter(red, green), blue)
    histogram = max_channel.histogram()
    changed_pixels = sum(histogram[args.threshold + 1 :])
    total_pixels = reference.width * reference.height
    stats = ImageStat.Stat(difference)
    mean_rgb = sum(stats.mean[:3]) / 3
    rms_rgb = math.sqrt(sum(value * value for value in stats.rms[:3]) / 3)

    mask = max_channel.point(lambda value: 255 if value > args.threshold else 0)
    context = actual.convert("L").convert("RGB").point(lambda value: 160 + value // 3)
    heatmap = Image.new("RGB", actual.size, (255, 32, 32))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    Image.composite(heatmap, context, mask).save(args.output)

    metrics = {
        "width": reference.width,
        "height": reference.height,
        "threshold": args.threshold,
        "changed_pixels": changed_pixels,
        "total_pixels": total_pixels,
        "changed_ratio": changed_pixels / total_pixels,
        "mean_absolute_rgb_error": mean_rgb,
        "rms_rgb_error": rms_rgb,
    }
    if args.json_output:
        args.json_output.parent.mkdir(parents=True, exist_ok=True)
        args.json_output.write_text(json.dumps(metrics, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(metrics, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
