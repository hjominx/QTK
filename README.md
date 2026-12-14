# Q-Token QRNG Experiment Package

This folder contains the lab-day protocol and runnable demo scripts for the
Q-Token final project.

## Project Summary

Q-Token is a proof-of-concept security-token demo that combines:

- EVK QRNG output for unpredictable Bell-CHSH measurement settings.
- QRNG quality checks such as bit balance, Shannon entropy, byte histogram, and
  longest run length.
- A Bell-CHSH authentication demo that compares a genuine-token model
  (`S > 2`) against a classical fake-token model (`S <= 2`).

Important scope note: this project does not claim to build a commercial
device-independent quantum authentication device. The lab demo verifies the
QRNG input pipeline and demonstrates the Bell-CHSH decision principle.

## v2 Design

The status review and v2 plan (verifier statistics, attack lab, QRNG v2)
are in [`docs/QTK_v2_DESIGN.md`](docs/QTK_v2_DESIGN.md).

## Folder Layout

- `scripts/analyze_qrng.py`: analyze one QRNG `.bin` file and save graphs.
- `scripts/qtoken_chsh_demo.py`: run the genuine/fake CHSH authentication demo.
- `docs/`: generated DOCX experiment instruction document.
- `results/`: suggested output folder for tomorrow's experiment.
- `assets/`: generated images used by the instruction document.

## Quick Start

Run QRNG analysis:

```bash
python scripts/analyze_qrng.py /path/to/evk_A_1MB.bin --out results/qrng_A
```

Run Q-Token demo:

```bash
python scripts/qtoken_chsh_demo.py --qrng /path/to/evk_A_1MB.bin --out results/qtoken_demo
```

For tomorrow's presentation, capture:

- EVK terminal screen showing file creation and `wc -c`.
- QRNG analysis summary and graphs.
- Q-Token demo result showing genuine `AUTH PASS` and fake `AUTH REJECT`.
