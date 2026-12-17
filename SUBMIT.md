# Substrate Surfing — Submitting, Reporting, and Disputing

How a registered rider submits a stage artifact, reports anything else, and disputes a verdict. Everything described here happens in public, on this repository's issues, and anything that changes the ledger lands in `registry.md` as an entry. If it is not in the registry, it did not happen.

## 1. Submitting a stage artifact

### Publish first, then submit

1. **Publish the artifact** at the public artifact home you named in your registration. Artifacts are public by default: an artifact a stranger cannot open cannot be checked, and it cannot carry a stage.
2. **Open a GitHub Issue** on this repository titled **"Stage N submission — \<your name\>"** and state:
   - your **rider number**;
   - the **stage** you are submitting;
   - the **artifact URL(s)**;
   - the **route version in force when you began the stage** — you are judged against that version's bar, not any later one;
   - **one sentence** stating what you claim the artifact shows.

### What happens, in order

1. A registry entry is appended with verdict **`submitted`**.
2. The check runs under `CHECKING.md`, against the frozen bar for your stage and route version.
3. The verdict entry is appended — **`pass`**, **`fail`**, or **`not-yet`** — with the checker's name and, where judgment was involved, the reasons.

### Timing

Checks are normally completed **within 14 days of submission**. If yours has not been, comment on your submission issue to prompt — and the delay itself may be noted in the registry. A slow check is part of the record too.

### Versions and withdrawal

- **Every version stays public.** You may revise an artifact, but each version remains published and linked. The check judges **the version named in your submission issue**. A revised artifact is a **new submission** — a new issue, a new `submitted` entry.
- **Withdrawal.** You may withdraw a submission before a verdict by commenting on its issue. A registry entry is appended noting the withdrawal; the `submitted` entry is not removed.

## 2. Reporting (anything that is not a submission)

Any other report — a blocker you cannot get past, a route source that has paywalled, a correction to your own record — goes in a GitHub Issue titled **"Rider report — \<your name\>"**, and it is answered in the open, on that issue.

- If a source paywalls, the route names a free substitute **by amendment** — a new route version, recorded. The bar is never quietly changed to fit a new source.
- A correction to your own record is made the way every correction in this programme is made: a new registry entry that references the old one. The old entry stands.
- **Conversation alone changes nothing.** Anything that changes the ledger gets a registry entry; an issue thread by itself amends nothing.

## 3. Disputing a verdict

A rider may dispute any verdict on their own work. Open a GitHub Issue titled **"Verdict dispute — \<your name\> — Stage N"** and state:

- which **clause of the frozen bar** you believe was misapplied, and
- what **evidence** supports your reading of it.

**Disagreeing with the bar itself is not a dispute.** The bars are frozen; an argument that a bar is wrong is feedback for the next route version, and it is welcome as a rider report — but it does not reopen a verdict.

### How a dispute runs

1. The dispute is recorded as a **registry entry referencing the verdict entry** it disputes.
2. **The original verdict is never edited or deleted**, whatever happens next. It stands in the ledger, marked by reference if it falls.
3. The re-check is run by a **different checker** than the original, where one exists. Where the original checker was the route author, the author's re-check is the final level.
4. The re-check judges **the same artifact version** against **the same frozen bar** — nothing new is admitted, on either side.

### Outcomes

Both outcomes are appended as new registry entries referencing the original:

- **The verdict stands**, with the re-check's reasons recorded; or
- **The verdict is overturned** — a new verdict entry supersedes the original, which remains in the ledger, marked by reference.

**One dispute per verdict.** After a re-check, the record is final for that submission. The rider's remedy is the honest one: re-ride the stage and submit anew.

## Record of changes

- 2026-12-17: Submission, reporting, and verdict-dispute procedures published.
