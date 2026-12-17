# Substrate Surfing — Checking Protocol

How evidence is checked in Substrate Surfing, and what keeps the checking honest. This protocol sits under the registry rules in `registry.md`: every act described here lands in the registry as an entry.

## 1. Who may check

- **The route author** (Tony Vidlak) may check any stage of any route.
- **A rider who has passed a stage** may check that same stage for later riders. This is the trade model in practice: riders staff the checkpoints behind them. A rider-checker's authority extends only to stages they themselves hold as `pass` in the registry.
- Nobody else checks. There is no honorary checker role.

The pilot rider (#001) is the standing exception, stated plainly in the registry: with no previous generation, the pilot's checks are self-checks against the frozen bars, with the agent assisting. The first external rider is the first fully independent check.

## 2. What a check is

- A check is run **against the frozen bar only** — the version of the route in force when the rider began the stage. Not against the checker's taste, not against what the checker would have built, not against a newer draft.
- Where a bar can be re-run (a notebook executes, a hash verifies, a tamper test fails), the checker re-runs it. Where a bar involves judgment, the checker records the judgment **and its reasons** in the registry entry. A verdict without reasons, where reasons were needed, is not a completed check.
- Every check ends in a registry entry: rider, stage, artifact, bar, verdict, checker, reasons. Verdicts use the registry vocabulary (`pass` · `fail` · `not-yet` · `unconfirmed` · …).

## 3. Audit sampling — PROPOSAL, awaiting ratification

> **Status: proposal.** The sampling rates in this section were drafted 2026-12-17 and are **not in force** until Tony Vidlak ratifies them; ratification will be recorded here and in the registry by dated entry. Until then, the author's own checks are the audit of record.

Proposed:

- The route author audits **at least 1 in 3** verdicts issued by rider-checkers, chosen at random, by re-running the check against the same frozen bar.
- The author audits **100% of `fail` verdicts** issued by a rider-checker during that checker's first month in the role — a fail ends a rider's attempt, so a new checker's fails are all second-read until they have a month of verdicts standing.
- An audit is itself a registry entry, naming the verdict audited and its outcome: upheld, or overturned with reasons.

## 4. Conflicts — who may not check

A checker may not check:

- their own artifact (the pilot self-check exception above is the only one, and it is named as such wherever it applies);
- an artifact by a member of their own household or family;
- an artifact by a rider whose trade they depend on — if your agreed trade is work performed by the rider in front of you, their evidence goes to a different checker.

A checker who discovers a conflict mid-check stops, says so, and the check passes to another checker. The handover is a registry entry.

## 5. Checker capture — a named risk

The standing risk of the trade model is **checker capture**: riders staffing checkpoints going easy on the cohort behind them, because their own turn at being checked is coming, or because the riders are friends. The mitigations are structural, and they are all in public:

- Bars are frozen; a soft verdict still has to cite the bar.
- Every verdict, with its reasons, is a public registry entry under the checker's name.
- Audit sampling (section 3, once ratified) re-runs rider-issued verdicts.
- **Pass-rate drift is monitored in the registry.** If a checker's pass rate, or the programme's, drifts upward over time without the bars changing, that drift is itself a finding, and it will be entered in the registry as one.
- **A checker whose audited verdicts are overturned twice loses the checker role**, removed by registry entry, with the two overturns cited. Losing the role does not revoke the checker's own stage passes; it ends their authority to issue verdicts.

## 6. Everything is an entry

Every verdict, every audit, every overturn, every conflict handover, and every grant or loss of the checker role is a registry entry, appended in order, at the same size as everything else in the ledger. If it is not in the registry, it did not happen.

## Record of changes

- 2026-12-17: Checking protocol published. Audit sampling rates in section 3 are a proposal awaiting ratification by Tony Vidlak.
