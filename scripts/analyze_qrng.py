#!/usr/bin/env python3
"""Analyze EVK QRNG binary output for the Q-Token demo."""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont


def load_font(size: int) -> ImageFont.ImageFont:
    candidates = [
        "/System/Library/Fonts/AppleSDGothicNeo.ttc",
        "/System/Library/Fonts/Supplemental/Arial.ttf",
    ]
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size=size, index=0)
    return ImageFont.load_default()


def text(draw: ImageDraw.ImageDraw, xy, value: str, size=24, fill=(20, 30, 40)):
    draw.text(xy, value, font=load_font(size), fill=fill)


def longest_run(bits: np.ndarray) -> int:
    if len(bits) == 0:
        return 0
    best = cur = 1
    for i in range(1, len(bits)):
        if bits[i] == bits[i - 1]:
            cur += 1
            best = max(best, cur)
        else:
            cur = 1
    return int(best)


def monobit_pvalue(bits: np.ndarray) -> float:
    """Educational normal-approximation monobit p-value."""
    n = len(bits)
    if n == 0:
        return 0.0
    s = abs(int(bits.sum()) - (n - int(bits.sum())))
    return float(math.erfc(s / math.sqrt(2 * n)))


def summarize(path: Path) -> tuple[np.ndarray, np.ndarray, np.ndarray, dict]:
    data = np.frombuffer(path.read_bytes(), dtype=np.uint8)
    bits = np.unpackbits(data)
    counts = np.bincount(data, minlength=256)
    p = counts[counts > 0] / len(data)
    entropy = float(-np.sum(p * np.log2(p)))
    summary = {
        "file": str(path),
        "bytes": int(len(data)),
        "bits": int(len(bits)),
        "bit_mean": float(bits.mean()),
        "byte_mean": float(data.mean()),
        "shannon_entropy_bits_per_byte": entropy,
        "byte_count_min": int(counts.min()),
        "byte_count_max": int(counts.max()),
        "longest_run_bits": longest_run(bits),
        "monobit_pvalue_educational": monobit_pvalue(bits),
    }
    return data, bits, counts, summary


def save_histogram(counts: np.ndarray, summary: dict, out: Path):
    w, h = 1200, 720
    img = Image.new("RGB", (w, h), "white")
    d = ImageDraw.Draw(img)
    text(d, (60, 42), "EVK QRNG byte-value histogram", 34, (11, 37, 69))
    text(
        d,
        (60, 86),
        f"{Path(summary['file']).name} | {summary['bytes']:,} bytes | entropy {summary['shannon_entropy_bits_per_byte']:.6f}",
        21,
        (80, 85, 92),
    )
    left, top, right, bottom = 80, 150, 1120, 610
    d.rectangle((left, top, right, bottom), outline=(210, 215, 220), width=2)
    max_v = int(counts.max())
    for i, c in enumerate(counts):
        x0 = left + i * (right - left) / 256
        x1 = left + (i + 1) * (right - left) / 256
        y = bottom - (c / max_v) * (bottom - top - 20)
        d.rectangle((x0, y, x1 + 1, bottom), fill=(46, 116, 181))
    text(d, (left, bottom + 45), "Byte value 0~255", 20, (50, 60, 70))
    text(
        d,
        (left, top - 32),
        f"count min/max: {summary['byte_count_min']:,} / {summary['byte_count_max']:,}",
        20,
        (50, 60, 70),
    )
    img.save(out)


def save_bit_plot(bits: np.ndarray, summary: dict, out: Path):
    w, h = 1200, 420
    img = Image.new("RGB", (w, h), "white")
    d = ImageDraw.Draw(img)
    text(d, (60, 42), "First 256 QRNG bits", 34, (11, 37, 69))
    text(d, (60, 86), f"bit mean {summary['bit_mean']:.6f} | longest run {summary['longest_run_bits']}", 21, (80, 85, 92))
    left, top, right, bottom = 70, 130, 1130, 340
    d.rectangle((left, top, right, bottom), outline=(210, 215, 220), width=2)
    y0, y1 = bottom - 45, top + 45
    xstep = (right - left) / 255
    prev_x = left
    prev_y = y1 if bits[0] else y0
    for i, b in enumerate(bits[:256]):
        x = left + i * xstep
        y = y1 if b else y0
        d.line((prev_x, prev_y, x, prev_y), fill=(31, 58, 95), width=3)
        d.line((x, prev_y, x, y), fill=(31, 58, 95), width=3)
        prev_x, prev_y = x, y
    text(d, (28, y1 - 12), "1", 18, (80, 85, 92))
    text(d, (28, y0 - 12), "0", 18, (80, 85, 92))
    img.save(out)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("bin_file", type=Path)
    parser.add_argument("--out", type=Path, default=Path("results/qrng"))
    args = parser.parse_args()

    args.out.mkdir(parents=True, exist_ok=True)
    data, bits, counts, summary = summarize(args.bin_file)
    (args.out / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    save_histogram(counts, summary, args.out / "byte_histogram.png")
    save_bit_plot(bits, summary, args.out / "bit_plot_256.png")

    print(json.dumps(summary, ensure_ascii=False, indent=2))
    print(f"Saved: {args.out}")


if __name__ == "__main__":
    main()
