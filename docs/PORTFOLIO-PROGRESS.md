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
| Assistance | `fix/local-dashboard-safety` / `9cf8b51` | Local dashboard, offline/cloud guards, safe S4 JSON writes, cache metadata, WAL snapshots and daily scheduler repair; audit/roadmap | 21 tests passed; JS syntax, Python compilation and diff checks. Prior 18-test CI passed; latest check pending. Fresh full CLI import lacks rich/heavy dependencies; no model calls | [#1 open](https://github.com/sphoorthi340-bit/Assistance/pull/1) | Clean full application install/boot; bounded retrieval; review architecture decisions |
| Tech-Portfolio-Website | `fix/portfolio-evidence-and-accessibility` / `1004427` | Verified LoRa/ESP32/electronics descriptions; removed unsupported awards/timings; visible mobile navigation, main/skip link, no-JS/reduced-motion readability | Chromium passed 320/390/768/1440px with JS on/off; skip-link focus; JS syntax; no overflow. Additional header-clearance checks passed 320/390/768px after screenshot review | [#1 open](https://github.com/sphoorthi340-bit/Tech-Portfolio-Website/pull/1) | Owner review of presentation; further accessibility review if desired; no deployment |
| sphoorthi340-bit | `docs/portfolio-programme-progress` / `e7b74b2` before tracker updates | Evidence-based ECE profile, corrected project links and this tracker | Links checked against actual accessible repos; descriptions checked against current READMEs | [#1 open](https://github.com/sphoorthi340-bit/sphoorthi340-bit/pull/1) | Keep tracker current; owner review; no main update |
| DJSV | `fix/stitchflow-tailor-first-review` / `2266b0c` | Preserved earlier tailor-first work; refreshed three vulnerable transitive packages; CI | All 7 tests and syntax checks passed on Node 24.22.3; npm audit zero findings; Node 22 CI passed [run](https://github.com/sphoorthi340-bit/DJSV/actions/runs/50122387570) | [#1 open](https://github.com/sphoorthi340-bit/DJSV/pull/1) | Review persistent production sessions/proxy settings before deployment; no merge |
| odisha-rice-predictor | `fix/rice-inference-contract` / `06d7ba4` | Removed fake password login; rice-only model vocabulary; corrected seven-feature importance; root-relative paths; safe explicit training; compatible model dependency; icon names | 4 tests passed, including Streamlit prediction/chart/save and temporary model roundtrip. GitHub CI passed [run](https://github.com/sphoorthi340-bit/odisha-rice-predictor/actions/runs/50122456985). Tracked model artifacts unchanged | [#1 open](https://github.com/sphoorthi340-bit/odisha-rice-predictor/pull/1) | Dataset has only 12 rows; provenance, coverage and field validity unresolved; no accuracy claim |
| notification-optimizer | `fix/simulation-grading-contracts` / `b17c87b` | Zero-score opt-out, evaluated-context grading, unique queue IDs, deduplicated discard rewards; CI | 5 pure simulator tests passed; Python compilation; CI passed [run](https://github.com/sphoorthi340-bit/notification-optimizer/actions/runs/50122461938) | [#1 open](https://github.com/sphoorthi340-bit/notification-optimizer/pull/1) | Root client exports reference absent template file; SDK/server/package and global-state concurrency need integration validation; no live inference |
| Rebuild-Transformation-Tracker | `fix/local-setup-and-auth-lifecycle` / work in progress | Preparing clean no-account setup path, explicit local config, auth lifecycle fixes and replacement of stale counter test | Flutter 3.35.7 / Dart 3.9.2 installed in local tooling; test/analyzer running | Pending verified checkpoint | Finish tests and doc; do not connect Firebase |

## Exact continuation

1. Read this file from the latest `docs/portfolio-programme-progress` remote head; fetch named branches and check status before editing. Never overwrite uncommitted work.
2. Continue Assistance PR #1 first after finishing any recorded in-progress checkpoint. Read its AGENTS.md and docs/ARCHITECTURE-REVIEW.md. Install `requirements-foundation.txt`, then run `python -m unittest discover -s tests -v` and `node --check frontend/js/app.js`. Use fixture data, no paid APIs or personal accounts. Do not introduce architecture layers.
3. Continue website and profile claims/accessibility; no publication claims, fabricated measurements or device results.
4. Resume DJSV PR #1 on its existing branch, then rice predictor, notification optimizer and Rebuild. Reproduce defects, complete isolated fixes, test, commit, push and update this tracker.
5. At each checkpoint record exact commit, tests and limitations, PR URL and next commands. Do not merge. Keep Mana Yoga suspended.
