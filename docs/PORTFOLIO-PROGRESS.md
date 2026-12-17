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
| Assistance | `fix/local-dashboard-safety` / `c9715ed` | Local dashboard, offline/cloud guards, atomic S4 JSON, WAL snapshots, daily scheduler repair, bounded knowledge chunks, shared health probes and execution-time risk/schema checks; audit/roadmap | 39 tests passed in both a clean foundation venv and full CPU environment; JS syntax and Python compilation passed. Full CLI import and isolated absent-model boot/quit passed. Latest CI passed [run](https://github.com/sphoorthi340-bit/Assistance/actions/runs/50126130189). No live inference | [#1 open](https://github.com/sphoorthi340-bit/Assistance/pull/1) | Actual local inference, daily/weekly model workflows, multiwriter memory safety, retrieval re-ingestion/deletion and architecture decisions |
| Tech-Portfolio-Website | `fix/portfolio-evidence-and-accessibility` / `1004427` | Verified LoRa/ESP32/electronics descriptions; removed unsupported awards/timings; visible mobile navigation, main/skip link, no-JS/reduced-motion readability | Chromium passed 320/390/768/1440px with JS on/off; skip-link focus; JS syntax; no overflow. Additional header-clearance checks passed 320/390/768px after screenshot review | [#1 open](https://github.com/sphoorthi340-bit/Tech-Portfolio-Website/pull/1) | Owner review of presentation; further accessibility review if desired; no deployment |
| sphoorthi340-bit | `docs/portfolio-programme-progress` / `e7b74b2` profile text; tracker evolves on this branch | Evidence-based ECE profile, corrected project links and this tracker | Links checked against actual accessible repos; descriptions checked against current READMEs | [#1 open](https://github.com/sphoorthi340-bit/sphoorthi340-bit/pull/1) | Keep tracker current; owner review; no main update |
| DJSV | `fix/stitchflow-tailor-first-review` / `2266b0c` | Preserved earlier tailor-first work; refreshed three vulnerable transitive packages; CI | All 7 tests and syntax checks passed on Node 24.22.3; npm audit zero findings; Node 22 CI passed [run](https://github.com/sphoorthi340-bit/DJSV/actions/runs/50122387570) | [#1 open](https://github.com/sphoorthi340-bit/DJSV/pull/1) | Review persistent production sessions/proxy settings before deployment; no merge |
| odisha-rice-predictor | `fix/rice-inference-contract` / `06d7ba4` | Removed fake password login; rice-only model vocabulary; corrected seven-feature importance; root-relative paths; safe explicit training; compatible model dependency; icon names | 4 tests passed, including Streamlit prediction/chart/save and temporary model roundtrip. GitHub CI passed [run](https://github.com/sphoorthi340-bit/odisha-rice-predictor/actions/runs/50122456985). Tracked model artifacts unchanged | [#1 open](https://github.com/sphoorthi340-bit/odisha-rice-predictor/pull/1) | Dataset has only 12 rows; provenance, coverage and field validity unresolved; no accuracy claim |
| notification-optimizer | `fix/simulation-grading-contracts` / `8ca7b07` | Simulator grading fixes, installed package imports and real OpenEnv reward propagation; SDK 0.3 bounds and CI | 9 tests passed: pure simulators, installed SDK contracts and FastAPI HTTP reward roundtrip; compilation; CI passed [run](https://github.com/sphoorthi340-bit/notification-optimizer/actions/runs/50125616759) | [#1 open](https://github.com/sphoorthi340-bit/notification-optimizer/pull/1) | Concurrent independent episodes remain unsupported by the process-global legacy REST state. No trained-policy quality or live inference claims |
| Rebuild-Transformation-Tracker | `fix/local-setup-and-auth-lifecycle` / `a26da0a` | Account-free setup, explicit local Firebase build options, auth/UI lifecycle guards, safe video failure/disposal, deprecation fixes and CI | Flutter 3.35.7/Dart 3.9.2: 5 tests passed, analyzer no issues, local-renderer web build passed. Chromium showed setup at 390px with zero page errors/Firebase requests. CI passed [run](https://github.com/sphoorthi340-bit/Rebuild-Transformation-Tracker/actions/runs/50125111667) | [#1 open](https://github.com/sphoorthi340-bit/Rebuild-Transformation-Tracker/pull/1) | Shared Firestore collections need per-user isolation/rules and emulator review before personal/multi-user data. Live Auth/device behavior untested; no Firebase project connected |

## Exact continuation

1. Read this file from the latest `docs/portfolio-programme-progress` remote head; fetch named branches and check status before editing. Never overwrite uncommitted work.
2. All current engineering checkpoints are pushed and working trees are clean. Continue Assistance PR #1 first. Read its AGENTS.md and docs/ARCHITECTURE-REVIEW.md. Install `requirements-foundation.txt`, then run `python -m unittest discover -s tests -v` and `node --check frontend/js/app.js`. Use fixture data, no paid APIs or personal accounts. Do not introduce architecture layers.
3. Website and profile checkpoint is review-ready; no publication claims, fabricated measurements or device results.
4. Resume DJSV PR #1 on its existing branch, then rice predictor, notification optimizer and Rebuild. Reproduce defects, complete isolated fixes, test, commit, push and update this tracker.
5. At each checkpoint record exact commit, tests and limitations, PR URL and next commands. Do not merge. Keep Mana Yoga suspended.

## Reproducible continuation commands

Always fetch, compare the remote head with the table and preserve local edits before switching branches. Use each repository's named review branch; do not merge or deploy.

| Repository | Verification commands from its root | Limits / next independent task |
| --- | --- | --- |
| Assistance | `python -m pip install -r requirements-foundation.txt` then `python -m unittest discover -s tests -v`; `node --check frontend/js/app.js` | For full CPU install use a venv and `uv pip install --torch-backend cpu -r requirements.txt`. Never run boot tests against original personal data: use an isolated clone, local-only/offline settings and no cloud keys. Owner review required before extra architecture layers or account/sensitive automation. |
| DJSV | `npm ci`; `npm run check`; `npm test`; `npm audit` | Tests isolate their database. Keep production session storage/proxy choices pending. |
| odisha-rice-predictor | In venv: `pip install -r requirements.txt`; `python -m unittest discover -s tests -v` | Tests preserve tracked model files. `python train.py` deliberately overwrites them, so do not run it merely to check imports. The 12-row demo needs provenance and representative data before agronomic claims. |
| notification-optimizer | In venv: `pip install -e .`; `python -m unittest discover -s tests -v` | Includes actual OpenEnv 0.3 HTTP contract. No accounts/LLM required. Next: episode concurrency design and schema validation; preserve legacy REST compatibility. |
| Rebuild-Transformation-Tracker | Flutter 3.35.7: `flutter pub get`; `flutter analyze`; `flutter test`; `flutter build web --no-web-resources-cdn` | Clean setup build requires no Firebase config. Do not create `firebase.local.json` or connect a project without owner approval. Review Firestore isolation using emulators before real data. |
| Tech-Portfolio-Website | `node --check script.js`; serve locally with `python -m http.server 4173 --bind 127.0.0.1` | Repeat browser checks only after relevant UI changes; prior 4-width JS on/off and keyboard checks passed. Do not publish. |

## Programme boundaries and remaining queue

Seven prior merged engineering PRs were recovered; completed engineering work was preserved. Other than the seven current review branches, no new productive software defect was established for the remaining already-merged hardware projects; their next steps require physical equipment/measurement or owner evidence. The archived Arduino starter remains untouched, and the empty Codespaces tutorial is not treated as an engineering project. No ongoing background job or post-turn execution is implied by this tracker. Weekly Codex quota is not exposed by the available tools, so this checkpoint does not claim allowance exhaustion.
