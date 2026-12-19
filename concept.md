# Substrate Surfing — Concept Note (DRAFT, first person)

*Written 2026-12-16, in my voice, for my decision. Nothing here is approved, built, published, or announced until I say so.*

*Status, 2026-12-17: approved on my "go" on 2026-12-16 and published in this repository the same day — see the Record of changes at the end of this note. The DRAFT framing above is the note's original wording, kept as written; this line supersedes it.*

## The idea in one paragraph

Substrate Surfing is my curriculum, and it lives outside any single institution. I publish a route — a staged sequence of free and open learning resources that already exist (university audit courses, open courseware, public material) — and between the stages I put my own checkpoints: frozen bars, evidence submissions, and verification. A learner who completes a stage has that progress checked and recorded in a public registry. Finishing the route earns a Substrate Surfing certificate. It doesn't attest that someone attended anyone's course. It attests that they moved through an environment on their own and that I checked the ride.

## Why I'm doing this (the gap it fills)

Formal education sells the record separately from the teaching. Harvard's audit track is the clean example: the lectures are free, the certificate costs $149–$299, and the free learner finishes with real effort and no checkable evidence of it. Meanwhile the open material itself — CS50, Harvard Chan's public-health courses, Kaggle Learn, hundreds like them — is better than it has ever been. What the open ocean lacks is not content. It lacks testimony. Anyone can claim the swim. Nobody keeps the record of it.

Substrate Surfing is the record-keeping layer for self-directed learning. The resources teach. I check.

## Why it's defensible

- **I borrow no prestige.** The curriculum is mine, the bars are mine, and the certificate certifies a verified run of my route and nothing else. No institution is named as a sponsor or endorser — source material is cited the way a syllabus cites readings.
- **Legitimacy comes from method, not accreditation.** I publish the bars and freeze them before a stage opens. Evidence is linked from a public registry. Non-completions and revocations are recorded in the same ledger as passes, at the same size. Certificates go out as unsigned, registry-anchored badges using Open Badges 3.0 fields, so any stranger can machine-check an issuance against the public registry — recompute the credential's hash and find the registry entry recording it — without taking my website's word for it. V1 carries no cryptographic signature, so these are not yet Verifiable Credentials in the specification sense; signing is a named future step, and `BADGES.md` states exactly what v1 does and does not prove.
- **It's my house discipline applied to people.** ACCL asks of an agent: what was it instructed to do, what did it do, can a stranger check? Surfing asks the same of a learner. It's an application of the verification work — kin to the Verification Reports strand I've proposed — **not a fifth research layer** alongside EBA, 3N1, ACCL, and Emerson.

## How a route works

1. **I publish the route in full, in advance.** Stages, source material (all free or open), the artifact each stage requires, and the bar each artifact is judged against. No stage's bar changes while anyone is riding it.
2. **The learner rides at their own pace.** They work through the open material and produce the stage artifact — a build, a write-up, a worked analysis, a recorded demonstration. The route sets the artifact type.
3. **Evidence comes in, I run the check.** I verify the artifact against the frozen bar. Where a stranger can re-run the check, they can. Where judgment is involved, I record the judgment and its reasons instead of hiding them.
4. **The registry entry gets written either way.** Pass, not-yet, or fail — the ledger shows the attempt and the outcome. A pass earns a stage badge; finishing every stage earns the route certificate.
5. **Revocation is real.** A certificate obtained on evidence later shown false gets revoked in the same registry, with the reason stated.

## The first route (my proposal to myself)

**Working title: "Working With Agents, Verifiably."** It's the subject I know end-to-end: using AI agents, checking their work, and keeping records that survive scrutiny — built from free material that already exists (CS50-family and Harvard data-science audit courses for foundations, platform documentation and open material for agent tooling), with my checkpoints carrying the receipts discipline as the spine. Nobody else's curriculum teaches verification as the core skill. The rest teach operation and leave checking as an afterthought.

**The pilot is me, as learner #001.** Not retroactively — my Kaggle Learn run and the rest count as experience, not as stages passed. Bars don't bend backwards, not even for the author. I ride the frozen route in public, failures recorded like anyone else's. If the route can't survive its own author as its first student, it isn't ready for strangers.

## Money — amended: instead of charging, I accept a trade

*(Amended 2026-12-16, on my call, replacing the priced-verification version.)*

What if I don't charge for verification at all?

The route is already free to ride. The teaching was already free. If I put a price on being checked, I've built another shop with better record-keeping. If I accept a trade, I've built an economy — and an economy is an environment, which is my subject anyway.

The trade I want most is work that makes the route better for the next rider.

A learner who passes a stage can help staff that stage's checkpoint for the people behind them. They check artifacts against the same frozen bar I used on them. I audit a sample of their verdicts. Every verdict they issue goes in the same public registry as mine, with their name on it, and a bad pattern of verdicts can cost them the checker role — and, if the evidence was false, the certificate itself. Revocation has to be real at every level or none of it means anything.

That solves the bottleneck I already named below. Verification labour doesn't scale if I'm the only pair of eyes. It scales if each generation is checked by the last one and I spot-check the checkers. A chain of custody for trust.

It also changes what the certificate means. It wouldn't only say this person rode the route and their evidence held up. Over time it could say this person was trusted to check others, and their checks held up too. Nobody else's certificate says that, because nobody else runs it that way.

Other trades could sit on a published menu:

- A learner's best artifact becomes a worked example for future riders, credited to them, with their permission.
- Route-testers ride a new stage before it freezes. Their breakage report is the payment.
- Skills the institute actually needs — editing, design, data work — traded at a stated rate, written down before the work starts.

The menu matters. Trades get written down and frozen like bars, or a trade economy quietly turns into a favour economy. Favours can't be audited. I don't run unauditable systems and call them research.

The guardrail doesn't move, it just changes currency: **a trade buys a check, never a pass.** Nobody checks their own artifact. Nobody's labour earns them leniency at their own checkpoint. The moment it does, the ledger is fiction — the same failure as selling the outcome, just harder to see.

And I'll name the cost honestly. A trade excludes people who have nothing to trade but money, and includes people money would have excluded. For a programme whose whole pitch is that the teaching was already free, I know which side of that I'd rather err on. If I ever need money in the system to keep it alive, that's a separate decision, made in the open, not smuggled in. My standing line still holds over all of it: *the record can be used; its honesty is never what's sold.*

Nobody buys a verdict at Substrate. They earn the right to be checked, and then they help check the next person.

That's not a pricing model. That's a culture with a ledger.

## Risks and guardrails

- **Diploma-mill optics.** The only mitigation is visible strictness: published bars, public failures, real revocations. If the registry ever shows a 100% pass rate, the product has failed no matter what it earns.
- **No implied endorsement.** Source institutions are readings, never sponsors. I use their names descriptively, the way a syllabus does, and nothing more.
- **Scope discipline.** One route, ridden end-to-end, before I design a second. Depth is the brand.
- **Verification labour is the bottleneck.** Every check costs time. Stage artifacts have to be checkable in bounded time or the route doesn't scale past a handful of learners — which for v1 is acceptable, maybe even desirable. The trade amendment is my named answer to this: checkers drawn from past riders, audited by sample, verdicts public.
- **Checker capture.** *(Named 2026-12-16 with the trade amendment.)* Friends checking friends, a cohort going soft on its own. The mitigations are the frozen bar, the public verdicts, my audit sample, and revocation. If those aren't enough, the registry will show it — pass rates drifting up over time is the tell.
- **Agent-name convention applies.** Any agent involvement in checking is disclosed generically — "the agent," never a brand name — per my 2026-12-15 convention.

## Open decisions (mine, in order)

1. Does Substrate Surfing exist? (This note is the question, not the answer.)
2. First route subject — the agents-and-verification route above, or another.
3. Trade from the start, or free pilot first and trade once there is a second rider to check? A trade economy needs at least two people — as pilot learner #001 I can't trade with myself, so my run stays free and self-checked against the frozen bar, failures in the ledger like anyone else's.
4. ~~Where it lives publicly~~ — **Designated 2026-12-16:** a section of substrateresearch.org (the site renders the story), plus a dedicated public repository, substrateresearch/substrate-surfing, holding the route spec, frozen bars, registry, and checking tooling (the repo is the record; its history is the tamper-evidence). No standalone domain — Surfing is something the institute does, not a separate venture. Creating either waits until I decide Surfing exists and the route is frozen.
5. Timing — behind the Experiment.com campaign's launch, or independent of it.

## Record of changes

- 2026-12-16: Concept note drafted (third person), then rewritten in first person at my direction the same day.
- 2026-12-16: Trade amendment added on my call — the Money section now reads "instead of charging, I accept a trade"; checker capture named as a risk with pass-rate drift as its tell; open decision 3 rewritten (trade from the start vs free pilot first).
- 2026-12-16: Public home designated on my call — a section of substrateresearch.org plus a dedicated public repo (substrateresearch/substrate-surfing); no standalone domain. Creation deferred until the programme is approved and Route 1 is frozen.
- 2026-12-16: Programme approved on my "go" the same evening. This note published as `concept.md` in the programme repository; Route 1 frozen as v1.0; the public homes built (site section on substrateresearch.org and this repository). Open decision 1 is answered: Substrate Surfing exists. Open decision 5 answered with it: independent of the Experiment.com campaign's timing.
- 2026-12-17: Wording correction in the pilot section — 'the founder' changed to 'the author' at my direction; I am not a founder of any of my organisations, and the note now says so by saying less.
- 2026-12-18: Badge wording corrected to the v1 policy: certificates are unsigned, registry-anchored badges using Open Badges 3.0 fields, not Open Badges 3.0 / W3C Verifiable Credentials — v1 has no data-integrity proof. The machine-check claim stands, scoped to the registry and the hash, as `BADGES.md` states it.

## Where this came from

I raised it on 2026-12-16, out of a sponsored Harvard Chan "Programs for Organizations" page and the discovery that Harvard's teaching is free to audit while its certificates are the paid layer. My refinement, over the first framing: not certifying other institutions' courses — **my own outside curriculum, which I back and verify.** The name is mine: **Substrate Surfing.**
