#!/usr/bin/env python3
"""Generate experiment summary assets for the QTK presentation."""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont


DATA_DIR = Path("/Users/hwangjeongmin/Desktop/Univ./4-1/물실1/0529 실습/제출용/EVK_data_files")
OUT_DIR = Path("results/evk_experiment")


def font(size: int) -> ImageFont.ImageFont:
    candidates = [
        "/System/Library/Fonts/AppleSDGothicNeo.ttc",
        "/System/Library/Fonts/Supplemental/Arial.ttf",
    ]
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size=size, index=0)
    return ImageFont.load_default()


def text(draw: ImageDraw.ImageDraw, xy, value: str, size=24, fill=(20, 30, 40), anchor=None):
    draw.text(xy, str(value), font=font(size), fill=fill, anchor=anchor)


def round_rect(draw: ImageDraw.ImageDraw, box, radius, fill, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def longest_run(bits: np.ndarray) -> int:
    best = cur = 1
    if len(bits) == 0:
        return 0
    for i in range(1, len(bits)):
        if bits[i] == bits[i - 1]:
            cur += 1
            best = max(best, cur)
        else:
            cur = 1
    return int(best)


def monobit_pvalue(bits: np.ndarray) -> float:
    n = len(bits)
    if n == 0:
        return 0.0
    ones = int(bits.sum())
    s = abs(ones - (n - ones))
    return float(math.erfc(s / math.sqrt(2 * n)))


def summarize_file(path: Path) -> dict:
    data = np.frombuffer(path.read_bytes(), dtype=np.uint8)
    bits = np.unpackbits(data)
    counts = np.bincount(data, minlength=256)
    probs = counts[counts > 0] / len(data)
    entropy = float(-np.sum(probs * np.log2(probs)))
    return {
        "file": path.name,
        "bytes": int(len(data)),
        "bits": int(len(bits)),
        "bit_mean": float(bits.mean()),
        "byte_mean": float(data.mean()),
        "entropy_bits_per_byte": entropy,
        "byte_count_min": int(counts.min()),
        "byte_count_max": int(counts.max()),
        "longest_run": longest_run(bits),
        "monobit_pvalue_educational": monobit_pvalue(bits),
    }


def load_bits(path: Path) -> np.ndarray:
    return np.unpackbits(np.frombuffer(path.read_bytes(), dtype=np.uint8))


def generate_summary():
    a = DATA_DIR / "evk_A_1MB.bin"
    c = DATA_DIR / "evk_C_1MB.bin"
    b_files = sorted(DATA_DIR.glob("evk_B_*.bin"))
    summaries = {
        "A": summarize_file(a),
        "C": summarize_file(c),
        "B": [summarize_file(p) for p in b_files],
    }

    b_bits = [load_bits(p) for p in b_files]
    b_p = np.array([bits.mean() for bits in b_bits])
    b_concat = np.concatenate(b_bits)
    summaries["B_concat"] = {
        "files": len(b_files),
        "bytes": int(sum(s["bytes"] for s in summaries["B"])),
        "bits": int(len(b_concat)),
        "bit_mean": float(b_concat.mean()),
        "p1_min": float(b_p.min()),
        "p1_max": float(b_p.max()),
        "p1_std": float(b_p.std(ddof=1)),
        "entropy_mean": float(np.mean([s["entropy_bits_per_byte"] for s in summaries["B"]])),
    }

    c_data = np.frombuffer(c.read_bytes(), dtype=np.uint8)
    chunks = c_data[: (len(c_data) // 1024) * 1024].reshape(-1, 1024)
    chunk_p = np.array([np.unpackbits(row).mean() for row in chunks])
    summaries["C_chunks"] = {
        "chunk_size_bytes": 1024,
        "chunks": int(len(chunk_p)),
        "p1_mean": float(chunk_p.mean()),
        "p1_std": float(chunk_p.std(ddof=1)),
        "p1_min": float(chunk_p.min()),
        "p1_max": float(chunk_p.max()),
        "min_chunk_index": int(chunk_p.argmin()),
        "max_chunk_index": int(chunk_p.argmax()),
        "theoretical_sigma": float(math.sqrt(0.25 / (1024 * 8))),
    }
    return summaries, b_p, chunk_p


def save_dashboard(summary: dict):
    w, h = 1280, 720
    img = Image.new("RGB", (w, h), "white")
    d = ImageDraw.Draw(img)
    text(d, (60, 48), "EVK QRNG experiment summary", 36, (11, 37, 69))
    text(d, (60, 94), "Actual A/B/C files from the EVK_data_files folder", 20, (90, 100, 112))
    cards = [
        ("A baseline", f"{summary['A']['bytes']:,} bytes", f"p(1)={summary['A']['bit_mean']:.5f}", (232, 242, 251)),
        ("B repeatability", "100 KiB x 10", f"p(1) range {summary['B_concat']['p1_min']:.5f}~{summary['B_concat']['p1_max']:.5f}", (234, 247, 239)),
        ("C chunks", f"{summary['C_chunks']['chunks']} chunks", f"1 KiB p(1) σ={summary['C_chunks']['p1_std']:.5f}", (255, 247, 230)),
        ("Demo input", "QRNG settings", "CHSH PASS/REJECT", (251, 236, 236)),
    ]
    x0s = [60, 365, 670, 975]
    for x, (title, value, sub, fill) in zip(x0s, cards):
        round_rect(d, (x, 160, x + 245, 330), 16, fill, (205, 215, 225), 2)
        text(d, (x + 24, 192), title, 24, (11, 37, 69))
        text(d, (x + 24, 242), value, 28, (46, 116, 181))
        text(d, (x + 24, 290), sub, 17, (70, 80, 90))
    rows = [
        ("A 1MiB p(1)", f"{summary['A']['bit_mean']:.6f}"),
        ("A entropy", f"{summary['A']['entropy_bits_per_byte']:.6f} bits/byte"),
        ("B concat p(1)", f"{summary['B_concat']['bit_mean']:.6f}"),
        ("C total p(1)", f"{summary['C']['bit_mean']:.6f}"),
        ("C chunk min/max", f"{summary['C_chunks']['p1_min']:.5f} / {summary['C_chunks']['p1_max']:.5f}"),
        ("Longest run A/C", f"{summary['A']['longest_run']} / {summary['C']['longest_run']} bits"),
    ]
    round_rect(d, (110, 405, 1170, 620), 16, (248, 250, 252), (215, 220, 225), 2)
    for i, (k, v) in enumerate(rows):
        y = 430 + i * 30
        text(d, (150, y), k, 19, (80, 90, 100))
        text(d, (500, y), v, 19, (11, 37, 69))
    img.save(OUT_DIR / "experiment_dashboard.png")


def save_b_stability(summary: dict, b_p: np.ndarray):
    w, h = 1280, 720
    img = Image.new("RGB", (w, h), "white")
    d = ImageDraw.Draw(img)
    text(d, (60, 48), "Condition B: repeat collection stability", 35, (11, 37, 69))
    text(d, (60, 92), "10 independent 100 KiB files from the same EVK workflow", 20, (90, 100, 112))
    left, top, right, bottom = 110, 160, 1190, 585
    d.rectangle((left, top, right, bottom), outline=(210, 215, 220), width=2)
    ymin, ymax = 0.4975, 0.5025
    def x(i):
        return left + (i / 9) * (right - left)
    def y(v):
        return bottom - ((v - ymin) / (ymax - ymin)) * (bottom - top)
    for val, color, label in [(0.5, (160, 70, 70), "ideal p(1)=0.5")]:
        yy = y(val)
        d.line((left, yy, right, yy), fill=color, width=3)
        text(d, (right - 180, yy - 28), label, 18, color)
    pts = []
    for i, p in enumerate(b_p):
        xx, yy = x(i), y(p)
        pts.append((xx, yy))
        d.ellipse((xx - 8, yy - 8, xx + 8, yy + 8), fill=(46, 116, 181))
        text(d, (xx - 16, bottom + 20), f"{i+1:02d}", 17, (80, 90, 100))
    d.line(pts, fill=(46, 116, 181), width=3)
    text(d, (left, bottom + 55), "B file index", 19, (70, 80, 90))
    text(d, (left, top - 38), f"mean={b_p.mean():.6f}, std={b_p.std(ddof=1):.6f}, range={b_p.min():.6f}~{b_p.max():.6f}", 20, (11, 37, 69))
    img.save(OUT_DIR / "b_repeatability.png")


def save_c_chunk_series(summary: dict, chunk_p: np.ndarray):
    w, h = 1280, 720
    img = Image.new("RGB", (w, h), "white")
    d = ImageDraw.Draw(img)
    text(d, (60, 48), "Condition C: 1 KiB chunk-level fluctuation", 35, (11, 37, 69))
    text(d, (60, 92), "The full 1 MiB file is stable, while short chunks naturally fluctuate more.", 20, (90, 100, 112))
    left, top, right, bottom = 110, 155, 1190, 590
    d.rectangle((left, top, right, bottom), outline=(210, 215, 220), width=2)
    ymin, ymax = 0.475, 0.525
    def x(i):
        return left + (i / (len(chunk_p) - 1)) * (right - left)
    def y(v):
        return bottom - ((v - ymin) / (ymax - ymin)) * (bottom - top)
    sigma = summary["C_chunks"]["theoretical_sigma"]
    for val, color, label in [
        (0.5, (160, 70, 70), "0.5"),
        (0.5 + 3 * sigma, (230, 170, 60), "+3σ expected band"),
        (0.5 - 3 * sigma, (230, 170, 60), "-3σ expected band"),
    ]:
        yy = y(val)
        d.line((left, yy, right, yy), fill=color, width=2)
        text(d, (right - 180, yy - 24), label, 17, color)
    pts = [(x(i), y(v)) for i, v in enumerate(chunk_p)]
    d.line(pts, fill=(46, 116, 181), width=2)
    text(d, (left, bottom + 26), "Chunk index, 1024 chunks total", 18, (70, 80, 90))
    text(d, (left, top - 34), f"min={chunk_p.min():.5f} at #{chunk_p.argmin()}, max={chunk_p.max():.5f} at #{chunk_p.argmax()}", 20, (11, 37, 69))
    img.save(OUT_DIR / "c_chunk_series.png")


def save_c_chunk_hist(summary: dict, chunk_p: np.ndarray):
    w, h = 1280, 720
    img = Image.new("RGB", (w, h), "white")
    d = ImageDraw.Draw(img)
    text(d, (60, 48), "Condition C: chunk p(1) distribution", 35, (11, 37, 69))
    bins = np.linspace(0.475, 0.525, 31)
    hist, edges = np.histogram(chunk_p, bins=bins)
    left, top, right, bottom = 130, 155, 1150, 585
    d.rectangle((left, top, right, bottom), outline=(210, 215, 220), width=2)
    max_h = hist.max()
    for i, count in enumerate(hist):
        x0 = left + i * (right - left) / len(hist)
        x1 = left + (i + 1) * (right - left) / len(hist)
        y = bottom - (count / max_h) * (bottom - top - 20)
        d.rectangle((x0, y, x1 - 2, bottom), fill=(46, 116, 181))
    text(d, (left, bottom + 34), "Chunk p(1)", 18, (70, 80, 90))
    text(d, (left, top - 34), f"mean={chunk_p.mean():.6f}, std={chunk_p.std(ddof=1):.6f}; this spread is expected for 8192-bit chunks", 20, (11, 37, 69))
    img.save(OUT_DIR / "c_chunk_histogram.png")


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    summary, b_p, chunk_p = generate_summary()
    (OUT_DIR / "experiment_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    save_dashboard(summary)
    save_b_stability(summary, b_p)
    save_c_chunk_series(summary, chunk_p)
    save_c_chunk_hist(summary, chunk_p)
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
