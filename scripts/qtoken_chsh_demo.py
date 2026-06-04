#!/usr/bin/env python3
"""Bell-CHSH Q-Token authentication demo using QRNG bits as settings."""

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


def text(draw, xy, value, size=24, fill=(20, 30, 40), anchor=None):
    draw.text(xy, value, font=load_font(size), fill=fill, anchor=anchor)


def corr(a: np.ndarray, b: np.ndarray) -> float:
    av = np.where(a == 0, 1, -1)
    bv = np.where(b == 0, 1, -1)
    return float(np.mean(av * bv))


def chsh(records: dict[tuple[int, int], tuple[np.ndarray, np.ndarray]]) -> tuple[float, dict]:
    e00 = corr(*records[(0, 0)])
    e01 = corr(*records[(0, 1)])
    e10 = corr(*records[(1, 0)])
    e11 = corr(*records[(1, 1)])
    return e00 + e01 + e10 - e11, {"E00": e00, "E01": e01, "E10": e10, "E11": e11}


def make_records(settings: np.ndarray, mode: str, seed=7) -> dict[tuple[int, int], tuple[np.ndarray, np.ndarray]]:
    rng = np.random.default_rng(seed)
    # Target correlations for a CHSH demonstration.
    # Genuine model: quantum-like educational simulator near S=2.7.
    # Fake model: classical-bound simulator, kept below S=2.
    if mode == "genuine":
        targets = {(0, 0): 0.68, (0, 1): 0.68, (1, 0): 0.68, (1, 1): -0.68}
    else:
        targets = {(0, 0): 0.50, (0, 1): 0.50, (1, 0): 0.50, (1, 1): -0.45}

    records = {}
    for xy in [(0, 0), (0, 1), (1, 0), (1, 1)]:
        n = int(np.sum((settings[:, 0] == xy[0]) & (settings[:, 1] == xy[1])))
        a = rng.integers(0, 2, size=n, dtype=np.uint8)
        same_prob = (1 + targets[xy]) / 2
        same = rng.random(n) < same_prob
        b = np.where(same, a, 1 - a).astype(np.uint8)
        records[xy] = (a, b)
    return records


def load_settings(qrng_path: Path, rounds: int) -> np.ndarray:
    bits = np.unpackbits(np.frombuffer(qrng_path.read_bytes(), dtype=np.uint8))
    needed = rounds * 2
    if len(bits) < needed:
        raise ValueError(f"Need at least {needed} QRNG bits for {rounds} rounds")
    return bits[:needed].reshape(rounds, 2)


def save_result_image(result: dict, out: Path):
    w, h = 1200, 660
    img = Image.new("RGB", (w, h), (18, 24, 33))
    d = ImageDraw.Draw(img)
    text(d, (50, 42), "Q-Token Bell-CHSH Verification", 36, (235, 238, 242))
    cards = [
        ("Genuine Q-Token", result["genuine"]["S"], "AUTH PASS", (42, 132, 90), 70),
        ("Fake Token", result["fake"]["S"], "AUTH REJECT", (175, 70, 70), 650),
    ]
    for title, s, verdict, color, x0 in cards:
        d.rounded_rectangle((x0, 120, x0 + 480, 560), radius=18, fill=(246, 248, 250))
        text(d, (x0 + 40, 165), title, 30, color)
        text(d, (x0 + 40, 245), f"CHSH S = {s:.3f}", 42, (20, 30, 40))
        text(d, (x0 + 40, 330), verdict, 34, color)
        text(d, (x0 + 40, 420), "Decision rule: PASS if S > 2", 22, (70, 80, 90))
        if s > 2:
            text(d, (x0 + 40, 470), "Bell violation observed in demo model", 21, (70, 80, 90))
        else:
            text(d, (x0 + 40, 470), "Classical-bound response rejected", 21, (70, 80, 90))
    text(d, (50, 610), "Scope: educational PoC. The QRNG file selects settings; token responses are simulated for genuine/fake comparison.", 20, (205, 210, 218))
    img.save(out)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--qrng", type=Path, required=True)
    parser.add_argument("--rounds", type=int, default=10000)
    parser.add_argument("--out", type=Path, default=Path("results/qtoken_demo"))
    args = parser.parse_args()

    args.out.mkdir(parents=True, exist_ok=True)
    settings = load_settings(args.qrng, args.rounds)

    result = {"qrng": str(args.qrng), "rounds": args.rounds}
    for mode in ["genuine", "fake"]:
        records = make_records(settings, mode)
        score, e_values = chsh(records)
        result[mode] = {"S": score, "decision": "AUTH PASS" if score > 2 else "AUTH REJECT", "E": e_values}

    (args.out / "qtoken_chsh_result.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    save_result_image(result, args.out / "qtoken_demo_result.png")

    print(json.dumps(result, ensure_ascii=False, indent=2))
    print(f"Saved: {args.out}")


if __name__ == "__main__":
    main()
