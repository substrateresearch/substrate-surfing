# Substrate Surfing — Badges and the v1 integrity model

Substrate Surfing issues stage badges and route certificates as unsigned, registry-anchored credentials using Open Badges 3.0 fields. They are not Open Badges 3.0 / W3C Verifiable Credentials in the specification sense: a v1 credential carries no data-integrity proof (no cryptographic signature), which the Open Badges 3.0 specification requires of a verifiable credential. This document states, plainly, what a v1 badge does and does not prove. Nobody should claim more for these credentials than this page supports.

## Files

- `badges/issuer.json` — the issuer profile for Substrate Research — Substrate Surfing, in Open Badges 3.0 format.
- `badges/route-1-stage-1.json` … `badges/route-1-stage-6.json` — one Achievement (badge class) per Route 1 stage, each carrying a one-line summary of that stage's frozen bar and a criteria link to `route-1.md`.
- `badges/route-1-certificate.json` — the Route 1 completion Achievement: all six stages passed in the public registry.
- `badges/ISSUANCE-TEMPLATE.json` — the fill-in credential template used for each individual issuance.
- `tools/verify_badge.py` — a small, offline, standard-library-only script that recomputes a credential's hash (see below).

## The v1 integrity model: hash-anchored to the registry

A v1 credential is **hash-anchored**, not cryptographically signed.

1. When a stage is recorded as `pass` in the public registry (`registry.md`), a credential is filled in from `badges/ISSUANCE-TEMPLATE.json`: the rider, the achievement, the issue date, and an evidence link pointing at the registry entry for that pass.
2. The credential's SHA-256 hash is computed by the method below and written into the credential itself, in the `substrateSurfing` extension field, as `evidenceHash`.
3. **The same hash is recorded in the rider's registry entry.** The registry is append-only and its git history is public, so the hash's presence and date are part of the record.
4. **Verification** is two steps, both public: recompute the credential's hash (by hand, or with `tools/verify_badge.py`) and confirm it matches the `evidenceHash` in the credential; then confirm that a registry entry exists recording that hash, naming that rider and achievement, with verdict `pass` and a named checker.
5. **Revocation** is a registry act: a later entry with verdict `revoked`, naming the credential and stating the reason, withdraws it. A credential whose registry entry is followed by a `revoked` entry is not valid, whatever the file itself says.

### The hash method (exact)

1. Parse the credential JSON.
2. Remove the `evidenceHash` field from the top-level `substrateSurfing` object. Leave everything else untouched, including the `substrateSurfing` object itself (which may become empty).
3. Serialise the result as canonical JSON: object keys sorted lexicographically at every depth, no insignificant whitespace (separators `,` and `:`), non-ASCII characters unescaped, encoded as UTF-8, with no trailing newline.
4. The `evidenceHash` is the SHA-256 of those bytes, written as a lowercase hex digest.

`tools/verify_badge.py` implements exactly this method and nothing else. It needs no network.

## What a v1 badge proves — and what it does not

A verified v1 badge proves: this credential's contents have not changed since the hash beside it was recorded in the public registry, and the registry records that the named rider's evidence for the named achievement was checked against the frozen bar and passed, by the named checker, on the recorded date.

It does **not** prove, by itself, who issued it in a cryptographic sense. **Cryptographic signing (DID-based issuer signatures) is NOT part of v1.** It is a named future step, to be adopted by a dated amendment to this document and the registry rules — never retroactively implied. Until then, the trust anchor is the public, append-only registry and its git history, and this page says so rather than letting the credential format imply a stronger guarantee than exists.

## Record of changes

- 2026-12-17: Badge machinery v1 published — issuer profile, Route 1 stage and certificate Achievements, issuance template, this integrity model, and `tools/verify_badge.py`.
- 2026-12-17: Amendment 2026-12-17: the extension field was renamed from `substateSurfing` to `substrateSurfing` before any credential was issued; the misspelling appeared in the template, this document, and the verification script only, and no issued credential carries it.
- 2026-12-18: Opening wording tightened: v1 credentials are described as unsigned, registry-anchored credentials using Open Badges 3.0 fields, not as Open Badges 3.0 / W3C Verifiable Credentials — v1 carries no data-integrity proof, which the specification requires. The integrity model itself is unchanged.
