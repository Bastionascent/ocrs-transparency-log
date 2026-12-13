# WS-F — VERDICT-BINDING FIX (menu item #4)

Date: 2026-12-12 · Dev tree only (census pack scripts + new pack files);
promotion rides the v0.1.3 tap. 0 RPC calls. Walls held.

## QUESTION

Can the census leaf preimage be extended so each leaf binds its verdict
semantics — the verdict_axis value and the subject_class — alongside the
proof bytes, per Test Wave 2 Lane 3's specification, **without breaking
the retired-key receipt verification chain** (Lane 3's stated falsifier
and this workstream's hard precondition)?

## VERDICT

**BUILT AND ADOPTED IN THE DEV TREE.** The v1.0.3 verdict-bound root is
`1afac589b1d339732880294a6b2650432dc4fa4bc0eb59b870bf95254f1aa057`.
The precondition held at full strength: the retired-key receipt chain
verified identically before and after the change, and the v1 pack
originals are byte-identical. The v1 root stays valid under its
bytes-only reading; the v1.0.3 root is a second root over the same
retained legs.

## WHAT WAS BUILT

**Preimage (Lane 3 §4 shape, with the verdict field decomposed into the
two axes the task names):**

```
leaf'_i = sha256( "greatnode/census-leaf/v1.0.3" || 0x00
                  || artifact_hash_bytes_i        (unchanged v1 leaf hash)
                  || 0x00 || utf8(verdict_axis_i)
                  || 0x00 || utf8(subject_class_i, "" when null)
                  || 0x00 || semantics_hash_bytes )
tree: sorted leaves, parent = sha256(L||R), odd leaf duplicated
      (merkle_root.py needed no change, as Lane 3 predicted)
```

**Files:**
- NEW `census/verdict-semantics-v1.0.3.json` — the versioned semantics
  doc (two-axis grammar: verdict_axis ∈ {EXPOSURE, EXPOSURE_VIA_MODULE,
  PASS_GUARD_ONLY, CERT_NON_SAFE, NOT_CHECKED} × subject_class ∈
  {"safe", null}; the five derivation rules, incl. "PASS_GUARD_ONLY is
  unissuable without a modules leg"). Its canonical-JSON sha256 is the
  semantics hash: `f40a6c58871fd9bfac1ac4bee7b85a0d019cf32e2e06135c982d2a757ed97e9c`.
- EDITED `census/scripts/offline_verify_census.py` — semantics loading +
  `bound_leaf_v103()` + `v103_reading()`; both `stapled_sha256` sites now
  also emit `bound_leaf_sha256_v103` (the v1 hash computation untouched).
  Honest scoping: this pipeline has no modules leg, so its own
  guard-present readings seal as NOT_CHECKED under v1.0.3 — never
  PASS_GUARD_ONLY.
- NEW `census/scripts/reseal_v103.py` — the retroactive re-seal:
  derives verdicts from retained data only, runs five adversarial
  checks, writes the three artifacts below.
- NEW pack artifacts: `merkle-root-v103.txt`, `merkle-leaves-v103.json`,
  `census-manifest-v103-supplement.json` (per-target verdict table with
  derivation basis). Originals (`census-manifest.json`,
  `merkle-leaves.json`, `merkle-root.txt`) NOT modified — proven
  byte-identical by sha256 fingerprint before/after.

**Verdict derivation (retained data only):** guard presence from the
manifest's per-target `recomputed`; module counts for the two
guard-present targets from the retained Wave 4 Lane I walk
(`lane-i-results.json`: C41 module_count 1, C44 module_count 3);
certificate target from the manifest's certificate object.
Result: **52 EXPOSURE · 2 EXPOSURE_VIA_MODULE · 1 CERT_NON_SAFE** —
no NOT_CHECKED arises in this universe (module coverage is 54/54).

**Old root vs new root:**
- v1 (bytes only): `d75194c85db8168167d5d6552baee69bee5032bc4b0abdfa3c92e9ee3961d888`
- v1.0.3 (verdict-bound): `1afac589b1d339732880294a6b2650432dc4fa4bc0eb59b870bf95254f1aa057`

**Which leaves' preimages change:** all 55, by construction (schema tag
+ verdict fields + semantics hash added to every preimage). The two
leaves whose bound *meaning* differs from the manifest's issued verdict
are **C41 and C44** (PASS_GUARD_ONLY → EXPOSURE_VIA_MODULE — the B8
correction, now inside the root instead of in addendum prose). C31's
certificate is named CERT_NON_SAFE in its leaf (its manifest verdict is
null with a certificate object). The re-seal script asserts the
divergence set is exactly {C41, C44}.

**Adversarial checks (all PASS, run inside the re-seal before writing):**
v1 root reproduces from the manifest · verdict flip on C41 moves the
new root · semantics-document bump moves the semantics hash and the
root · one flipped byte in an artifact hash moves that leaf and the
root · divergence from issued verdicts is exactly C41/C44.

## PRECONDITION — RETIRED-KEY RECEIPT CHAIN (checked BEFORE adopting)

Baseline run BEFORE any change and repeated AFTER, identical results
both times (script: the tree's own `ed25519.verify()` over
`verify_safe.canonical_bytes(signing_payload)`, the Load-Bearing Audit
lane-2 procedure, fully offline):
- Legacy receipt `receipt-dfe26d1c94b8fe00` (block 26,610,921, retired
  kid `sandbox-dev-f023eb6a16f6`): **signature verifies True**;
  recomputed canonical hash `6f245abf…f001b` **matches** the stored
  `signed_message_canonical_sha256`; kid re-derived as
  `"sandbox-dev-" + sha256(pubkey)[:12]` **matches**.
- Old root reproduces from retained `merkle-leaves.json`: exact.
- Pack originals' sha256 fingerprints identical before/after.
**The chain did not break; adoption proceeded. Had any check failed,
this workstream would have stopped with no adoption, per the brief.**

## REPOSITORY UPDATE (applied — this pass owns singularity-repository)

PROOF-MAP.md P-1 now carries: the v1.0.3 root + schema tag + semantics
hash beside the v1 root, and the updated semantics statement — under
schema `greatnode/census-leaf/v1.0.3` and semantics document
`greatnode/census-verdict-semantics/v1.0.3`, root `1afac589…aa057`
binds per target the retained stapled proof bytes AND the reading
issued for them at re-seal (52 EXPOSURE / 2 EXPOSURE_VIA_MODULE /
1 CERT_NON_SAFE), with the precondition result recorded. The v1 root's
bytes-only caveat stays stated at full strength — it remains true of v1.

## EVIDENCE GRADE

**Test (retained-data computation, fully offline, 0 RPC).** Every
number was computed in this workstream from retained files; the
precondition used the tree's own vetted verifier path, not a
reimplementation.

## WHAT IT COLLAPSES

The root and the reading of the census can no longer drift apart
silently. Before: a verdict could be revised forever (as B8 revised
C41/C44) with the root, every leaf, and every stapled byte unchanged —
the correction lived in prose while the root kept certifying the pack
that called both Safes guarded. Now the interpretation is inside the
commitment: change a verdict or change the meaning document and the
root itself moves. The causal distance removed is the gap between
"the bytes we sealed" and "the claim we publish" — a detached v1.0.3
root can no longer circulate with an implied verdict it never bound,
and future seals emit bound leaves at capture time.
