# Substrate Surfing — Route 1: Working With Agents, Verifiably

## FROZEN v1.0 — 2026-12-16

**Freeze notice.** This route was frozen on 2026-12-16 by Tony Vidlak, its author. The bars below do not change while any rider is on the route — not for the pilot, not for the author, not for anyone. An amendment requires a new version of this document (v1.1, v2.0, …) and a dated entry in the Record of changes at the end of this file; a rider is always judged against the version in force when they began the stage. The frozen text is the bar. If the bar is wrong, the route learns that in public, the same way its riders do.

**Route title:** Working With Agents, Verifiably.
**Pilot rider:** Tony Vidlak, learner #001 — registered 2026-12-16, status: **not started**.
**What the route certifies, on completion:** that the rider worked through the open material below, produced every stage artifact, and that each artifact was checked against the bar written here before the ride began — with the whole run, passes and failures alike, in the public registry (`registry.md`).

**Route rules (apply to every stage):**
- All source material is free. If a source ever paywalls, the route names a free substitute rather than letting the bar quietly change — by amendment, as above.
- Artifacts are public by default. The record is the product; a private artifact can't be checked by a stranger, so it can't carry a stage.
- A stage is passed by its bar, not by effort, hours, or intention. A failed stage is recorded as failed, with the reason, and may be re-ridden — the failure stays in the ledger.
- Every check is designed to be runnable in about an hour of a checker's time. If a bar can't be checked in an hour, the bar is wrong, not the checker.
- **Who checks the pilot:** for rider #001 there is no previous generation. The pilot's checks are self-checks against these frozen bars, with the agent assisting, the record public, and the registry entry stating exactly that. The first external rider is the first fully independent check.

---

## Stage 1 — The machine underneath

**Purpose:** A working picture of what a model is and what an agent adds to it — no mysticism, no marketing.

**Sources (free):**
- CS50's Introduction to Artificial Intelligence with Python (Harvard, free audit / open materials) — the search, learning, and uncertainty units.
- Machine Learning and AI with Python (Harvard Online, free audit) — the modelling units.

**Artifact:** A public notebook that trains a small model on a dataset of the rider's choosing, plus a one-page explainer, in the rider's own words, of what the model can and cannot know about its data.

**Bar:** The notebook runs end-to-end from a clean state and reproduces its own stated result. The explainer names, correctly and without borrowed phrases: training vs inference, why the model's confidence is not knowledge, and one concrete way the chosen dataset could mislead it.

## Stage 2 — Driving an agent

**Purpose:** Hands on the actual machinery — an agent, tools, and a protocol — not a chatbot window.

**Sources (free):**
- The Model Context Protocol specification and documentation (modelcontextprotocol.io).
- Anthropic's and OpenAI's public agent/tool-use documentation.

**Artifact:** A recorded agent session, run through an MCP server, completing a multi-step task the rider defines in advance (at least six tool calls, at least two different tools), with the full session log published.

**Bar:** The task's completion criteria are written before the run. The log is complete — every call and result present, in order. The task either meets its pre-written criteria or the shortfall is recorded as the result. A clean-looking log with a missing call fails the stage.

## Stage 3 — The record

**Purpose:** The spine of the whole route. Anyone can run an agent. This stage is about being able to prove what ran.

**Sources (free):**
- Principles, Statistical and Computational Tools for Reproducible Data Science (Harvard T.H. Chan, free audit) — the provenance and reproducibility units.
- The public record of Substrate Research: the execution-receipt specification and the public aacl repository — read as a student, not as the author.

**Artifact:** A small agent run, instrumented with execution receipts built to the published spec — instruction, call, result, and verification, hash-linked — with the evidence package published.

**Bar:** A checker who is not the rider verifies the package with the published tooling and it passes. Then the tamper test: the checker alters one entry in a copy, and verification must fail on the altered copy. If the tamper passes undetected, the stage fails — the receipt that can't catch a lie is decoration.

## Stage 4 — Trying to break it

**Purpose:** Evaluation as an adversarial act, with the rider's expectations on record before the run — the discipline of the pre-set bar, pointed at a model.

**Sources (free):**
- garak, NVIDIA's open-source LLM vulnerability scanner — documentation and repository.
- Red Hat Developer's account of the AgentBreaker work (2026-12-02) — including the part where the judge disagreed with the execution evidence in 54% of attacks.

**Artifact:** A probe report: before running anything, the rider writes down what they expect the probes to find in a local model and why. Then the run, then the report — expectations and results side by side.

**Bar:** The predictions are timestamped before the run and unedited after. The report states hits and misses in the same type size. Any prediction quietly reworded after seeing results fails the stage, and the failure is the finding.

## Stage 5 — When the record disagrees

**Purpose:** The hardest lesson in the route: a record can be intact and still not match the world, because the world moved.

**Sources (free):**
- The judged account of ACCL-REPLAY-01 — the run where git replayed clean and the live-site captures did not, because the site had changed after capture.
- The verdict vocabulary published with it: established, and unconfirmed on replay.

**Artifact:** A replay of one of the rider's own earlier stage runs (Stage 2 or 3), re-executed from its record, with a written verdict in the route's vocabulary.

**Bar:** The replay is actually executed, not described. The verdict follows the stated rule even where it demotes the rider's own earlier work — especially there. If everything replays perfectly, the report says so and says what that does and does not establish. If something doesn't, it gets marked unconfirmed, in public, by name.

## Stage 6 — Capstone: a verified run, published

**Purpose:** The whole discipline in one piece of work, the rider's from design to judgment.

**Artifact:** A small agent task of the rider's own design, run end-to-end in public: the bars pre-registered and timestamped, the run executed with receipts, the result judged against the bars, and a written account that states the limits of the evidence in the rider's own words — including what the run does not prove.

**Bar:** The full package is public and a checker can re-run the verification from the published record alone. The account claims exactly what the evidence supports, in the past tense where the past tense is what's true, and the failures are in it at the same size as the passes.

**Route certificate** issues on completion of all six stages, as an unsigned, registry-anchored badge using Open Badges 3.0 fields, with the registry entry behind it (the v1 integrity model is stated in `BADGES.md`).

---

## Written before the ride, on purpose

- Stage 1 is probably too heavy for a true beginner and too light for the pilot; the pilot ride will show which way to cut it — by amendment, in a new version, never in silence.
- The one-hour check bound will break somewhere. Where it breaks is data.
- Stage 5's bar depends on an earlier stage producing something replayable; if Stage 2's task is chosen badly, Stage 5 has nothing honest to bite on. Task choice at Stage 2 is therefore a route-design decision, not a detail.

## Record of changes

- 2026-12-16: Route 1 frozen as v1.0 by Tony Vidlak. Pilot rider Tony Vidlak (learner #001) registered the same day, status not started. The route text is adapted from the route draft of the same date without changing any bar.
- 2026-12-18: Erratum, wording only: the Route certificate line now describes the certificate as an unsigned, registry-anchored badge using Open Badges 3.0 fields, matching the v1 policy in `BADGES.md`. No bar, stage, or requirement changed; no rider is judged any differently under this correction.
