# Substrate Surfing — Public Registry

The ledger of record for Substrate Surfing: every route freeze, rider registration, stage attempt, verdict, badge, certificate, and revocation, in the order they happened.

## Rules of this ledger

- **Append-only.** Entries are never edited, rewritten, or deleted. A correction is made by appending a new entry that references the entry it corrects. The git history of this file is part of the record.
- **Every outcome is entered at the same size.** Passes, failures, not-yet verdicts, withdrawals, and revocations all appear here. A registry that only shows passes is marketing, not a ledger.
- **Verdict vocabulary:** `pass` · `fail` · `not-yet` (evidence submitted, bar not yet met) · `unconfirmed` (a prior result that a later check could not reproduce) · `revoked` (a certificate withdrawn, reason stated) · `registered` · `frozen`.

> **Amendment 2026-12-17 — verdict vocabulary v1.1.** Two terms are added to the vocabulary above. `started` = a stage has been begun by the rider; no artifact submitted yet. This amendment defines the term already used in the 2026-12-16 Stage 1 entry in this ledger; that entry is unchanged. `submitted` = an artifact has been submitted and its check is not yet complete. The full verdict vocabulary, as amended, is: `registered` · `frozen` · `started` · `submitted` · `pass` · `fail` · `not-yet` · `unconfirmed` · `revoked`.

- **Checker named on every verdict.** For the pilot rider (#001) there is no previous generation of riders; pilot checks are self-checks against the frozen bars, with the agent assisting, and entries say so plainly. The first external rider is the first fully independent check.

## Entry format

| Date | Rider | Stage / Event | Artifact | Bar | Verdict | Checker | Notes |
|---|---|---|---|---|---|---|---|

## Entries

| Date | Rider | Stage / Event | Artifact | Bar | Verdict | Checker | Notes |
|---|---|---|---|---|---|---|---|
| 2026-12-16 | — | Route 1 frozen | route-1.md (v1.0) | — | frozen | Tony Vidlak (route author) | Route 1, "Working With Agents, Verifiably," frozen v1.0 on the author's word. Bars do not change while a rider is on the route. |
| 2026-12-16 | Tony Vidlak (#001) | Registration | — | — | registered | Self-registration by the route author | Pilot rider. Status: not started. No stages attempted yet. Prior experience (including Kaggle Learn coursework) counts as experience only — no retroactive stage credit. |
| 2026-12-16 | Tony Vidlak (#001) | Stage 1 — The machine underneath — STARTED | — | Route 1 v1.0, Stage 1 bar as written in route-1.md | started | — (pending) | Pilot ride begun 2026-12-16. No artifact submitted yet. Pilot rule: self-check against frozen bar, the agent assisting. |
