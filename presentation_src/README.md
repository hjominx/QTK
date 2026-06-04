# QTK Presentation Source

Editable presentation source for `docs/QTK_presentation_draft.pptx`.

The deck is built with the Codex Presentations artifact-tool workflow. The
slides are intentionally shape-based and diagram-heavy so Claude Code or a human
editor can revise architecture labels, claims, and demo flow without rebuilding
the whole presentation.

## Slide Spine

1. Product title, team members, and one-sentence promise.
2. Authentication problem and QTK hypothesis.
3. Actual EVK experiment plan: A/B/C/DEMO.
4. Data flow from EVK binary files to Q-Token decision.
5. Whole-file QRNG results from actual A and C files.
6. B-condition repeatability across ten 100 KiB files.
7. C-condition 1 KiB chunk fluctuation analysis.
8. Mapping QRNG bits into Bell-CHSH settings x,y.
9. Bell-CHSH decision statistic and genuine-model E values.
10. Q-Token PASS/REJECT demonstration using evk_C challenge bits.
11. Productization scenario for high-value authentication.
12. Final result, scientific limits, and next steps.

## Scientific Claim Boundary

This deck presents QTK as a proof of concept. It should not claim that the
current repository implements a commercial device-independent quantum
authentication device.
