# QTK Whitepaper

## QRNG-Driven Bell-CHSH Security Token Proof of Concept

Version: 0.1  
Project name: QTK / Q-Token  
Primary use case: financial authentication, high-value transaction approval,
digital-asset wallet confirmation, and hardware-backed device authenticity
demonstration.

---

## 1. Executive Summary

QTK is a proof-of-concept project for a quantum-inspired security token named
Q-Token. The project combines an EVK QRNG data pipeline with a Bell-CHSH
verification demo to show a product idea: a security token whose authenticity
is checked not only by possession of a secret key, but by whether its response
statistics can exceed the classical CHSH bound.

The practical laboratory implementation in this repository does not claim to
build a commercial device-independent quantum authentication product. It
implements the following verifiable components:

- Collection and analysis of QRNG binary output from the IDQ250-6M Evaluation
  Kit or a compatible course-provided EVK setup.
- QRNG quality checks such as bit balance, byte histogram, Shannon entropy, and
  longest run.
- A Bell-CHSH authentication demo where QRNG bits select measurement settings
  and two response models are compared:
  - a genuine-token educational model with `S > 2`;
  - a classical fake-token model with `S <= 2`.

The project is designed for a final presentation where the audience can see a
clear contrast:

```text
Genuine Q-Token  -> CHSH S ≈ 2.7 -> AUTH PASS
Fake Token       -> CHSH S ≤ 2   -> AUTH REJECT
```

The key message is:

> Traditional tokens rely mainly on hiding a secret. Q-Token demonstrates a
> product direction where the verifier also checks a physical-statistical
> signature inspired by Bell-CHSH nonclassical correlation.

---

## 2. Motivation

Conventional authentication systems, including OTPs, certificates, and many
hardware security keys, are primarily built around secret-key possession. If the
secret is protected, the system works. If the secret is extracted or cloned,
the verifier may have difficulty distinguishing the original device from a
copy.

QTK explores a different product concept:

- Instead of asking only, "Does this device know the secret?"
- Ask also, "Does this device produce response statistics consistent with the
  expected Bell-CHSH authenticity test?"

This is attractive for domains where cloning risk is unusually costly:

- high-value banking approvals;
- institutional digital-asset custody;
- hardware wallet confirmation;
- military or enterprise access control;
- tamper-evident device enrollment.

The project is not a replacement for cryptography. A realistic product would
combine conventional cryptographic authentication, secure hardware, QRNG-based
challenge generation, and a physical-statistical verification layer.

---

## 3. Scientific Background

### 3.1 QRNG

A quantum random number generator uses a physical quantum process as a source
of randomness. In this project, QRNG output is treated as a source of bits for
choosing Bell-CHSH settings. The laboratory pipeline checks the produced binary
file before using it in the demo.

The repository analyzes:

- file size;
- number of bits;
- bit mean, or fraction of ones;
- byte mean;
- byte-value histogram;
- Shannon entropy over byte values;
- longest run of equal bits;
- an educational monobit p-value.

Important limitation:

> Passing these checks does not prove cryptographic security. These are
> first-line sanity checks suitable for a laboratory demonstration.

### 3.2 Bell-CHSH Test

In the CHSH scenario, two parties, commonly called Alice and Bob, each choose
one of two measurement settings. Let the settings be:

```text
Alice: x ∈ {0, 1}
Bob:   y ∈ {0, 1}
```

Each side produces a binary outcome. For each setting pair, one estimates a
correlation:

```text
E(x, y)
```

The CHSH expression is:

```text
S = E(0,0) + E(0,1) + E(1,0) - E(1,1)
```

For classical local hidden-variable models:

```text
|S| <= 2
```

For ideal quantum correlations:

```text
|S| <= 2√2 ≈ 2.828
```

In the QTK demo, the verifier uses the decision rule:

```text
S > 2  -> pass as genuine model
S <= 2 -> reject as classical fake model
```

### 3.3 Why QRNG Matters in CHSH Verification

Bell-CHSH verification depends on the independence and unpredictability of
measurement settings. If the settings are predictable, a malicious or
preprogrammed classical device may exploit that predictability.

In this project, QRNG bits are used to choose setting pairs `(x, y)`:

```text
QRNG bits -> x, y settings -> token response -> CHSH S calculation
```

Scope note:

> The EVK QRNG is not the qubit source and is not itself the entangled system.
> It supplies the external randomness used to choose settings.

---

## 4. Product Concept

### 4.1 Product Name

Q-Token: a QRNG-driven Bell-CHSH authenticity token.

### 4.2 Product Promise

Q-Token is a security-token concept for contexts where device cloning must be
detected. The product promise is:

> A cloned device may copy software behavior or stored secrets, but it should
> not be able to reproduce the expected Bell-CHSH authenticity statistics
> without the corresponding physical quantum mechanism.

In the current repository, this is demonstrated as a PoC simulation, not as a
completed commercial device.

### 4.3 User Story

1. A user attempts a high-value transaction.
2. The server requests Q-Token verification.
3. QRNG-generated settings are used as unpredictable challenges.
4. Q-Token returns responses for many rounds.
5. The server computes CHSH `S`.
6. If `S > 2`, the transaction can proceed to the next security layer.
7. If `S <= 2`, the token is rejected as a fake or failed authenticity check.

### 4.4 System Architecture

```text
+------------------+      +-------------------+      +------------------+
| EVK / QRNG bits  | ---> | Q-Token verifier  | ---> | CHSH decision    |
| setting source   |      | rounds x,y,a,b    |      | PASS / REJECT    |
+------------------+      +-------------------+      +------------------+
```

For a commercial version, the architecture would require additional layers:

- secure identity binding;
- anti-replay protocol;
- device enrollment;
- secure audit logs;
- threshold policy;
- error-rate handling;
- calibration and self-test;
- secure manufacturing and supply-chain control.

---

## 5. Repository Implementation

### 5.1 Current Files

```text
README.md
WHITEPAPER.md
build_lab_instruction.py
docs/
results/
scripts/
```

Key scripts:

```text
scripts/analyze_qrng.py
scripts/qtoken_chsh_demo.py
```

### 5.2 QRNG Analysis

Run:

```bash
python scripts/analyze_qrng.py /path/to/qtoken_demo_1MiB.bin --out results/qrng_demo
```

Outputs:

```text
summary.json
byte_histogram.png
bit_plot_256.png
```

The summary includes:

- bytes;
- bits;
- bit mean;
- byte mean;
- Shannon entropy;
- byte count min/max;
- longest run;
- educational monobit p-value.

### 5.3 Q-Token CHSH Demo

Run:

```bash
python scripts/qtoken_chsh_demo.py --qrng /path/to/qtoken_demo_1MiB.bin --rounds 10000 --out results/qtoken_demo
```

Outputs:

```text
qtoken_chsh_result.json
qtoken_demo_result.png
```

The demo uses the QRNG file to choose settings. It then compares two response
models:

- genuine educational model with target correlations near a CHSH violation;
- fake classical-bound model that remains below or near the classical limit.

### 5.4 Existing Example Result

The current sample result in `results/qtoken_demo/qtoken_chsh_result.json`
shows:

```text
Genuine model: S ≈ 2.69, AUTH PASS
Fake model:    S ≈ 1.93, AUTH REJECT
```

These values are demonstration outputs, not claims about a real entangled
hardware token.

---

## 6. Laboratory Protocol

### 6.1 Device

Course material and local file names identify the intended hardware as:

```text
IDQ250-6M Evaluation Kit
```

If the exact device label differs in the laboratory, the report should record
the label shown on the EVK, driver, or course handout.

### 6.2 Required Captures

Capture these during the experiment:

1. EVK hardware connection photo.
2. Terminal screen showing device file check.
3. Terminal screen showing `qrng_app`.
4. File-size check with `wc -c`.
5. `hexdump -C ... | head -30`.
6. QRNG analysis summary.
7. Byte histogram and bit plot.
8. Q-Token demo PASS/REJECT screen.

### 6.3 File Size Rule

Use binary MiB consistently:

```text
1 MiB = 1,048,576 bytes
```

If the collected file is:

```text
1,000,000 bytes
```

then it is not the intended 1 MiB file. Recollect the file unless the
experiment deliberately uses decimal MB and clearly states that choice.

### 6.4 Recommended File Names

```text
qtoken_A_1MiB.bin
qtoken_B_01.bin ... qtoken_B_10.bin
qtoken_C_1MiB.bin
qtoken_demo_1MiB.bin
```

### 6.5 Suggested Terminal Commands

The exact `qrng_app` interface may be interactive in the lab environment. If
the program accepts command-line arguments, the following commands are useful
templates:

```bash
./qrng_app 1048576 qtoken_A_1MiB.bin

for i in $(seq -w 1 10); do
    ./qrng_app 102400 qtoken_B_${i}.bin
    sleep 1
done

./qrng_app 1048576 qtoken_C_1MiB.bin
./qrng_app 1048576 qtoken_demo_1MiB.bin
```

If the program creates `test.bin`, rename after checking size:

```bash
wc -c test.bin
mv test.bin qtoken_demo_1MiB.bin
wc -c qtoken_demo_1MiB.bin
hexdump -C qtoken_demo_1MiB.bin | head -30
```

---

## 7. Threat Model

### 7.1 In Scope

The PoC addresses:

- basic fake-token contrast using classical-bound response statistics;
- QRNG setting generation;
- visible PASS/REJECT demo;
- laboratory measurement discipline;
- documentation of limitations.

### 7.2 Out of Scope

The current project does not implement:

- a real entangled photon or qubit source;
- loophole-free Bell testing;
- commercial device-independent security proof;
- secure element integration;
- anti-tamper packaging;
- production calibration;
- side-channel resistance;
- network protocol hardening;
- formal cryptographic proof.

### 7.3 Key Security Claim Boundary

Acceptable claim:

> QTK demonstrates how QRNG-selected Bell-CHSH verification can be used as a
> product concept for clone detection.

Unacceptable claim:

> QTK already proves a complete commercial quantum-secure banking token.

---

## 8. Commercialization Hypothesis

Q-Token would be positioned as an additional authentication factor for
high-value operations rather than as a standalone replacement for all existing
security methods.

Potential customers:

- banks and brokerages;
- digital-asset custodians;
- enterprise privileged-access systems;
- defense contractors;
- infrastructure operators.

Potential value:

- stronger anti-cloning narrative;
- visible hardware-backed authenticity check;
- high-assurance approval workflow;
- differentiating "physics-backed verification" brand story.

Commercial risks:

- hardware cost;
- user friction;
- calibration requirements;
- false rejection rate;
- unclear regulatory acceptance;
- need for rigorous external validation.

---

## 9. Development Roadmap

### Phase 0: Current Repository

- QRNG binary analysis.
- CHSH educational demo.
- DOCX lab instruction document.
- Presentation-ready images.

### Phase 1: Better Demo Application

- Add a simple web or desktop UI.
- Let users upload a QRNG file.
- Show QRNG metrics and CHSH decision in one screen.
- Export a demo report.

### Phase 2: Stronger Statistics

- Add block-level bit-balance analysis.
- Add runs test and serial correlation checks.
- Separate "educational checks" from "security-grade validation."
- Add reproducible test fixtures.

### Phase 3: Protocol Design

- Define enrollment flow.
- Define challenge-response transcript format.
- Add replay protection.
- Add threshold policy for noisy measurements.
- Add audit log schema.

### Phase 4: Quantum Hardware Extension

- Replace response models with data from an actual Bell experiment if available.
- Track detector settings, timing, count rates, and calibration.
- Analyze statistical confidence for `S > 2`.

---

## 10. Collaboration Plan With Claude Code

This repository is intended to be co-developed with Claude Code and other AI
coding assistants. To reduce hallucination and preserve scientific accuracy,
contributors should follow the rules below.

### 10.1 Grounding Rules

- Prefer repository files and observed lab outputs over memory.
- Treat quantum hardware claims as high-risk unless supported by a measurement
  file, course handout, or cited source.
- Separate simulation, educational model, and hardware measurement.
- Record file names, sizes, commands, and timestamps.
- Do not silently "fix" surprising QRNG results; document and investigate.

### 10.2 Suggested Claude Code Tasks

Good tasks:

- "Turn the QRNG analysis into a Streamlit demo."
- "Add a report generator that reads `summary.json` and creates Markdown."
- "Add tests for `corr()` and `chsh()`."
- "Refactor `qtoken_chsh_demo.py` so genuine/fake models are configurable."
- "Add a CSV export of CHSH round data."
- "Create a slide outline from `WHITEPAPER.md`."

Risky tasks requiring careful review:

- "Prove this is device-independent."
- "Claim this is secure against all attacks."
- "Replace the simulation with real Bell hardware assumptions."
- "Add NIST randomness claims without implementing the tests."

### 10.3 Commit Discipline

Recommended commit style:

```text
docs: expand QTK whitepaper
feat: add QRNG report exporter
test: cover CHSH scoring helpers
fix: correct MiB file-size handling
```

Each commit should answer:

- What changed?
- Which evidence or test supports it?
- Does the change alter scientific claims?

---

## 11. Presentation Narrative

The final presentation should be clear, honest, and product-oriented:

1. Start with the weakness of secret-only authentication.
2. Introduce the Q-Token idea: clone detection through Bell-CHSH statistics.
3. Show the IDQ250-6M EVK QRNG pipeline.
4. Show QRNG analysis graphs.
5. Run the Q-Token demo.
6. Contrast genuine PASS and fake REJECT.
7. State the limitation: this is a PoC, not a completed commercial quantum
   authentication device.
8. Close with product potential and next steps.

Recommended closing sentence:

> QTK does not claim that a single classroom demo solves financial security.
> It shows a credible direction: combining QRNG-based unpredictability with a
> Bell-CHSH authenticity test to move security-token design from hidden secrets
> toward measurable physical verification.

---

## 12. Glossary

QRNG:
Quantum random number generator.

EVK:
Evaluation kit, the hardware platform used in the course experiment.

CHSH:
Clauser-Horne-Shimony-Holt inequality, a Bell-test formulation based on four
correlation terms.

S value:
The CHSH statistic used to distinguish classical-bound and quantum-like
correlation models in this demo.

PoC:
Proof of concept. A demonstration of principle, not a production product.

Device-independent:
A strong security model where the certification does not rely on trusting the
internal implementation of the devices. The current QTK repository does not
claim full device-independent security.

---

## 13. Current Status

QTK currently contains enough material for:

- next-day laboratory execution;
- a professional project proposal;
- a Bell-CHSH security-token demonstration;
- GitHub-based collaboration with Claude Code;
- future extension into a richer demo application.

The next best engineering step is to add tests and a small UI so the project is
easier to demonstrate live.
