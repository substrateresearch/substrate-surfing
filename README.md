# Substrate Surfing

A programme of [Substrate Research](https://substrateresearch.org/projects/substrate-surfing/).

## What it is

Substrate Surfing is a curriculum that lives outside any single institution. Substrate Research publishes a **route** — a staged sequence of free and open learning resources that already exist (university audit courses, open courseware, public material) — and, between the stages, its own checkpoints: frozen bars, evidence submissions, and verification.

A learner who completes a stage has that progress checked and recorded in a public registry (see `registry.md`). Finishing a route earns a Substrate Surfing certificate. It does not attest that someone attended anyone's course. It attests that they moved through an environment on their own, produced the evidence the route required, and that the evidence was checked against bars published before they started.

## Why it exists

Formal education sells the record separately from the teaching. Harvard's audit track is the clean example: the lectures are free, the certificate costs $149–$299, and the free learner finishes with real effort and no checkable evidence of it. Meanwhile the open material itself — CS50, Harvard Chan's public-health courses, Kaggle Learn, and hundreds like them — is better than it has ever been. What the open ocean lacks is not content. It lacks testimony: anyone can claim the swim; nobody keeps the record of it.

Substrate Surfing is the record-keeping layer for self-directed learning. The resources teach. Substrate checks.

## How a route works

1. **The route is published in full, in advance.** Stages, source material (all free or open), the artifact each stage requires, and the bar each artifact is judged against. No stage's bar changes while anyone is riding it.
2. **The learner rides at their own pace**, works through the open material, and produces the stage artifact — a build, a write-up, a worked analysis, a recorded demonstration. The route sets the artifact type.
3. **Evidence is submitted and checked** against the frozen bar. Where a stranger can re-run the check, they can. Where judgment is involved, the judgment and its reasons are recorded, not hidden.
4. **The registry entry is written either way.** Pass, not-yet, or fail — the ledger shows the attempt and the outcome, at the same size. A pass earns a stage badge; finishing every stage earns the route certificate (issued as an unsigned, registry-anchored Substrate Surfing badge using Open Badges 3.0 fields — v1 carries no cryptographic proof; see `BADGES.md` for what it does and does not prove).
5. **Revocation is real.** A certificate obtained on evidence later shown false is revoked in the same registry, with the reason stated.

## The trade

Verification is not sold. Instead of charging, Substrate Surfing accepts a **trade**: work that makes the route better for the next rider. A learner who passes a stage can help staff that stage's checkpoint for the people behind them, checking artifacts against the same frozen bar; verdicts they issue go in the same public registry, audited by sample. Other trades sit on a published menu (worked examples, route-testing, skills the institute needs), written down before the work starts. The guardrail does not move, it just changes currency: **a trade buys a check, never a pass.**

## Route 1

**Working With Agents, Verifiably** — six stages: the machine underneath; driving an agent; the record; trying to break it; when the record disagrees; and a published capstone. Full text with frozen bars: `route-1.md` (FROZEN v1.0, 2026-12-16).

Pilot rider: Tony Vidlak, learner #001 — the route's author rides it first, in public, failures recorded like anyone else's. Status at freeze: **not started**.

## The registry

`registry.md` in this repository is the public ledger: riders, stages, artifacts, bars, verdicts, checkers, dates. It is **append-only** — entries are never edited or deleted; corrections are made by a new entry that references the old one. The git history of this repository is part of the record.

**Registration is open.** To register as a rider, follow `REGISTER.md`: registration is a GitHub Issue on this repository, and acceptance is a line in the registry — rider number, name, route, and the trade you proposed, recorded before your first stage is checked.

## Standing line

*The record can be used; its honesty is never what's sold.*

## Files

- `concept.md` — the founding concept note, in the author's first person.
- `route-1.md` — Route 1, frozen v1.0, with its bars.
- `registry.md` — the public registry ledger.
- `REGISTER.md` — how to register as a rider.
- `SUBMIT.md` — how to submit a stage artifact, report to the programme, and dispute a verdict.
- `CHECKING.md` — the checking protocol: who may check, what a check is, audit sampling, conflicts, and checker capture.
- `BADGES.md` — the badge system and the v1 hash-anchored integrity model, stated plainly.
- `badges/` — the issuer profile and the Route 1 stage and certificate Achievements, in Open Badges 3.0 format, and the issuance template.
- `tools/verify_badge.py` — an offline script that recomputes a credential's evidence hash.

## Record of changes

- 2026-12-16: Repository created. Substrate Surfing approved by Tony Vidlak the same day; concept note published as `concept.md`; Route 1 frozen as v1.0; registry opened with the freeze and the pilot rider's registration as its first entries.
- 2026-12-16: Registration opened — REGISTER.md added; rider registration is a line in the public registry.
- 2026-12-17: Programme machinery added — the registry's verdict vocabulary amended to v1.1 (adding `started` and `submitted`; see the amendment block in `registry.md`); badge machinery v1 published (`badges/` issuer profile, Route 1 Achievements, and issuance template, with the hash-anchored integrity model in `BADGES.md` and the offline verifier `tools/verify_badge.py`); and the checking protocol published as `CHECKING.md` (its audit-sampling rates are a proposal awaiting ratification).
- 2026-12-17: Badge extension field spelling fixed in `badges/ISSUANCE-TEMPLATE.json`, `BADGES.md`, and `tools/verify_badge.py`, before any credential was issued (see the amendment note in `BADGES.md`).
- 2026-12-17: SUBMIT.md added — stage submission, reporting, and verdict-dispute procedures.
- 2026-12-17: CHECKING.md audit-sampling rates ratified by Tony Vidlak as written — the proposal is now programme law.
- 2026-12-17: Rider #001 Stage 1 artifacts published under artifacts/rider-001/stage-1/ (notebook, executed notebook, vendored dataset, explainer).
- 2026-12-18: Badge wording tightened to match the v1 policy in `BADGES.md`: the route certificate is described as an unsigned, registry-anchored Substrate Surfing badge using Open Badges 3.0 fields. V1 credentials carry no data-integrity proof and are not Open Badges 3.0 / W3C Verifiable Credentials in the specification sense; the earlier wording claimed the label without the proof. Wording only — no bar, policy, or registry entry changed.

## Closure — 2026-12-24

The Substrate Surfing experiment was ended by Tony Vidlak's decision on 24 December 2026. The record stands as it was left: Route 1 remains frozen as v1.0, and the registry stands as written — Stage 1 begun by rider #001, no verdict issued, and no verdict will issue. This repository is archived; its history is part of the record and is preserved as it stands.
