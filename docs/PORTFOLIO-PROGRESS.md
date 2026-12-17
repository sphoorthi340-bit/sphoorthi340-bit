# Cross-repository programme checkpoint

Updated 2026-12-17. Owner: sphoorthi340-bit. Hold every PR for review; no merges, deployments, expenses, account integrations, visibility changes or rewritten history. Mana Yoga engineering is suspended at the owner's stated checkpoint `fcc1848`, human acceptance pending; do not modify it.

## Recovery evidence

No earlier portfolio audit/tracker document was found in the supplied workspace. This tracker reconstructs the queue from actual local commits, remote heads and GitHub PR metadata; it does not claim recovery of unavailable conversation history.

Already merged on 2026-12-13 (do not repeat their successful work):

| Repository | PR | Completed scope | Remaining evidence limits |
| --- | --- | --- | --- |
| sahayak-research-private | #1 | Reproducible host/integration verification and firmware builds | Physical boards/on-air tests and CupCarbon external |
| Sahayak-v2.0 | #9 | Complete serial event capture, CI routing scenarios | Physical radio/coverage/energy pending |
| sahayak | #1 | Live alert delivery, reconnect, labelled simulation, dependencies | Hardware and live model/field testing pending |
| esp32-secure-communication | #1 | AES-GCM/ChaCha20-Poly1305 authenticated packets and build tests | Physical radio, replay resistance and new timings pending |
| opamp-signal-conditioning | #1 | Calibrated ADC conversion and host/build verification | Reference-temperature bench calibration pending |
| RetailEdge-SIH | #1 | Dashboard integration and geometry-only previews | Device benchmarks not rerun |

DJSV PR #1 remains OPEN on `fix/stitchflow-tailor-first-review` at `c8c8bd6`; main `7ef5ac8`. Preserve and continue this branch. Its old PR body records 7 tests and desktop/mobile smoke checks; those are historical until rerun here. Branch `feat/stitchflow-phase2` also exists at `61ac2d3`.

Other queue remote heads at recovery: Assistance `6b55ca7`, Tech-Portfolio-Website `7abfb51`, profile `1ea09a7`, odisha-rice-predictor `2f3ccfb`, notification-optimizer `5575b2b`, Rebuild-Transformation-Tracker `eb5e9e0`. Each had only main before this run's new branches. Archived arduino-blink-led is not a change target.

## Current checkpoints

| Repository | Branch / commit | Implemented | Actual verification | PR | Next work |
| --- | --- | --- | --- | --- | --- |
| Assistance | `fix/local-dashboard-safety` / `264994a` | Loopback dashboard on 8765, same-origin UI/API, Host/Origin guards, fixed assets, safe errors, text rendering; architecture audit/roadmap | 10 HTTP tests passed; JS syntax and diff checks passed. Fresh `import main` fails: missing rich. No model calls | [#1 open](https://github.com/sphoorthi340-bit/Assistance/pull/1) | Offline/cloud boundary, memory durability, clean dependency setup and actual startup |
| Tech-Portfolio-Website | main / `7abfb51` | Recovered; no current changes yet | Not yet rerun | None | Verify project claims against actual repositories; navigation/responsive/accessibility |
| sphoorthi340-bit | `docs/portfolio-programme-progress` | This persistent tracker | Recovered refs/PRs from GitHub | To prepare | Replace stale or unsupported profile claims using source evidence |
| DJSV | `fix/stitchflow-tailor-first-review` / `c8c8bd6` remote | Recovered existing PR | Historical tests only | [#1 open](https://github.com/sphoorthi340-bit/DJSV/pull/1) | Check out recovered branch; install, rerun checks, inspect reproducible failures |
| odisha-rice-predictor | main / `2f3ccfb` | Recovered | Not run | None | Audit training/inference and PWA assets; isolate test data |
| notification-optimizer | main / `5575b2b` | Recovered | Not run | None | Audit simulation/environment contracts; deterministic tests |
| Rebuild-Transformation-Tracker | main / `eb5e9e0` | Recovered | Not run | None | Audit Flutter setup, tests and configuration; no live Firebase |

## Exact continuation

1. Read this file from the latest `docs/portfolio-programme-progress` remote head; fetch named branches and check status before editing. Never overwrite uncommitted work.
2. Continue Assistance PR #1 first. Read its AGENTS.md and docs/ARCHITECTURE-REVIEW.md. Run `python -m unittest discover -s tests -v` and `node --check frontend/js/app.js`. Use fixture data, no paid APIs or personal accounts. Do not introduce architecture layers.
3. Continue website and profile claims/accessibility; no publication claims, fabricated measurements or device results.
4. Resume DJSV PR #1 on its existing branch, then rice predictor, notification optimizer and Rebuild. Reproduce defects, complete isolated fixes, test, commit, push and update this tracker.
5. At each checkpoint record exact commit, tests and limitations, PR URL and next commands. Do not merge. Keep Mana Yoga suspended.
