#!/usr/bin/env python3
"""Verify a Substrate Surfing v1 credential's evidence hash, offline.

Implements exactly the hash method defined in BADGES.md:

  1. Parse the credential JSON.
  2. Remove the `evidenceHash` field from the top-level `substrateSurfing`
     object. Leave everything else untouched, including the (possibly
     now empty) `substrateSurfing` object itself.
  3. Serialise as canonical JSON: object keys sorted lexicographically at
     every depth, no insignificant whitespace (separators "," and ":"),
     non-ASCII characters unescaped, encoded as UTF-8, no trailing newline.
  4. The evidence hash is the SHA-256 of those bytes (lowercase hex).

Usage: python3 tools/verify_badge.py <credential.json>

Standard library only. No network access is needed or used. After the hash
check, confirm the registry fields printed at the end against registry.md:
a credential is valid only if a registry entry records this hash for this
rider and achievement with verdict `pass`, and no later entry revokes it.
"""

import hashlib
import json
import sys


def canonical_bytes(credential):
    data = json.loads(json.dumps(credential))  # deep copy
    extension = data.get("substrateSurfing")
    stored_hash = None
    if isinstance(extension, dict):
        stored_hash = extension.pop("evidenceHash", None)
    canonical = json.dumps(
        data, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    )
    return canonical.encode("utf-8"), stored_hash


def main(argv):
    if len(argv) != 2:
        print("usage: verify_badge.py <credential.json>", file=sys.stderr)
        return 2
    with open(argv[1], "rb") as handle:
        credential = json.loads(handle.read().decode("utf-8"))

    canonical, stored_hash = canonical_bytes(credential)
    digest = hashlib.sha256(canonical).hexdigest()

    print("SHA-256 (recomputed):", digest)
    if stored_hash is None:
        print("evidenceHash in file: (none found in the substrateSurfing extension)")
    else:
        print("evidenceHash in file:", stored_hash)
        print("Hash match:", "YES" if stored_hash == digest else "NO")

    subject = credential.get("credentialSubject", {})
    achievement = subject.get("achievement", {})
    issuer = credential.get("issuer", {})
    if isinstance(issuer, str):
        issuer = {"id": issuer}
    evidence = credential.get("evidence", [])
    evidence_urls = [
        item.get("id") for item in evidence if isinstance(item, dict)
    ]

    print()
    print("Now confirm these fields against registry.md:")
    print("  Rider name:      ", subject.get("name"))
    print("  Rider id:        ", subject.get("id"))
    print("  Achievement name:", achievement.get("name"))
    print("  Achievement id:  ", achievement.get("id"))
    print("  Issuer id:       ", issuer.get("id"))
    print("  issuedOn:        ", credential.get("issuedOn"))
    print("  Evidence URL(s): ", evidence_urls)
    print()
    print("The credential checks out only if a registry entry exists that:")
    print("  - names this rider and this achievement,")
    print("  - records this exact SHA-256 hash:", digest)
    print("  - carries verdict `pass` and names the checker,")
    print("  - and is not followed by a `revoked` entry for this credential.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
