# CAUSALITY-COLLAPSE PASS — SYNTHESIS

Dec 12, 2026 (Mike's tap ~20:32 CST: the recommended four + grid feed
staging; WS-F added ~20:39 CST). Six workstreams, all complete.
Walls held throughout: read-only chain via dRPC with the fixed
transport, dev trees and staging only, no sends/deploys/publishes/
spend, SETTLE_LIVE = 0.

## FAILURES AND FIRED FALSIFIERS — FIRST

1. **WS-A's falsifier FIRED at full strength.** The top fallback handler
   is the Safe-ecosystem default. S-2 is a **defaults monoculture**:
   48/53 non-zero Safes run a Safe default handler of some vintage;
   only 5 made an active, non-default choice. The handler axis is real
   (one default's bug touches every Safe pointing at it) but it is not
   org-chosen correlation and is never scored as such again.
2. **WS-C residuals (honest, deliberate):** `payload_policy.py` still
   measures payload sizes with the old json.dumps ruler — left by
   design, its ceilings are calibrated to it. Variant P
   (`proof.py`/`store.py`) remains a separate artifact family with
   pinned hashes; its JCS migration is a separate decision, not
   silently folded in.
3. **WS-D found a stale registry figure:** S-7's "12 module-carrying
   Safes" predated Lane 7's C01 closure; the true count is 13.
   Corrected in REGISTRY.md + registry.json during this pass's merge,
   with the correction labelled.
4. **WS-B shape note:** the grid is 5 mastercopies × 6 handler states
   (5 contracts + the zero state) = 30 cells, not a literal 5×5. The
   zero state is a real cell (it holds C39).

## PER-WORKSTREAM RESULTS

### WS-A — Name the handlers

- **Question:** What are the 5 distinct fallback handlers, who operates
  them (primary sources only), and is the top one a default?
- **Verdict:** All 5 identified (Sourcify; selectors recomputed with
  the project's own keccak, 95/95 agreement). ×31 =
  CompatibilityFallbackHandler v1.3.0 **canonical — the Safe default**
  (falsifier fired, above). ×9 = CompatibilityFallbackHandler v1.4.1
  canonical. ×5 (Base) = the v1.3.0 handler's **eip155 deployment —
  byte-identical code** (one code identity, two addresses). ×5 =
  ExtensibleFallbackHandler — Safe-authored but not a default;
  **CoW Protocol's own ComposableCoW docs** name the address as their
  deployment. ×3 = DefaultCallbackHandler v1.1.1 canonical (the ×31
  contract's literal predecessor). **Counting code, not addresses:
  36/53 byte-identical v1.3.0 Compatibility code; 45/53 any
  CompatibilityFallbackHandler; 48/53 any Safe default.** C39 = a
  v1.3.0 Safe missing the family default — absence, not choice.
  Registered into S-2 (REGISTRY.md + registry.json) with identities and
  evidence grades. Flagged next read (not done): per-Safe
  domainVerifiers/safeMethods state for the 5 Extensible Safes.
- **Evidence grade:** Live read / primary source (Sourcify + Safe's
  own deployments repo + explorer labels + CoW's own docs).
- **Collapses:** the handler axis goes from anonymous addresses to
  named vendor defaults — the "second singularity" is re-typed from
  *correlation* to *inheritance*: Safes didn't choose this coupling,
  they were born with it.

### WS-B — Build the grid

- **Question:** What does the mastercopy × handler cross actually look
  like — cells, populations, blast radii, singletons?
- **Verdict:** Computed in full; the join reproduced every registry
  total exactly (11/11 checks). 30 cells, **11 occupied, 19 empty**.
  **Largest cell = 28 Safes (51.9%)** — singleton `0xd9db270c…` ×
  handler `0xf48f2b2d…fe5e4` (members listed in REGISTRY.md S-3).
  **Top-3 cells = 41/54 (75.9%).** Singleton cells (5): C09, C39, C02,
  C33, C16. Row blast radii 34/8/8/2/2; column blast radii
  31/9/5/5/3/1. **Stated-in-advance falsifier did NOT fire** (largest
  cell < 8 would have weakened the claim; it holds 28). S-3 stays
  DERIVED — now with measured populations instead of a bound.
- **Evidence grade:** Retained computation over two VERIFIED axes.
- **Collapses:** "at most 25 cells" (a bound) becomes "11 cells, one
  holding half the universe" (a measurement). The systemic-exposure
  product shape now has real numbers to print.

### WS-C — Real RFC 8785

- **Question:** Can the receipt path's `jcs-rfc8785-v1` label be made
  true — genuine JCS, duplicate keys deterministically rejected — or
  must the label come off?
- **Verdict:** **Outcome (i): genuine conformance, wired in.** New
  `jcs8785.py` (pure stdlib): UTF-16 code-unit key sort, RFC minimal
  escapes, faithful ECMAScript number serialization (verified against
  real V8 on **10,058 doubles, 0 mismatches**, incl. all Appendix B
  patterns), deterministic JCSError rejection of duplicate keys
  (strict parse), unpaired surrogates, NaN/Infinity. Ints serialize
  through their double value exactly as a JCS peer sees them;
  double-overflowing ints are rejected, never emitted exactly. RFC
  published vectors: all byte-identical (in-suite, 15 tests).
  **RT-2 battery: silent divergences 7 → 0** (18/20 byte-identical to
  the TS/JCS-expected outputs; 2 deterministic rejections, both
  RFC-mandated). Wired into `verify_safe.py`, `transport.py`,
  `cartridges.py`. Dev-suite failure set identical to baseline (only
  the known `test_buyer_guard_adapter.py` locational failure). The
  label was not changed — the algorithm grew into it; no signed-byte
  impact. PROOF-MAP P-7 updated.
- **Evidence grade:** Test (RFC vectors + a 10,058-case cross-check
  against real V8 + full-suite re-run).
- **Collapses:** a cross-stack signature risk that lived in a label is
  now a proven property. Any conformant JCS implementation anywhere
  produces byte-identical receipt payloads — the "our Python vs their
  TS" divergence class is closed on the receipt path.

### WS-D — Drift tripwire

- **Question:** Can the singularity axes be re-walked daily,
  automatically, so a changed value surfaces as a reported delta
  instead of a silent overwrite?
- **Verdict:** **Built, scheduled, proof-run clean.** Cron
  `singularity-drift-watch` (goal-owned, daily 03:51 America/Chicago)
  mirrors the intake loop's walls (fixed `requests` transport, dRPC
  only, confirmed-429 → NOT_CHECKED, no provider switching, report
  only verified deltas or hard blockers). The re-walk script diffs
  against registry.json, appends changes to the census seal ledger as
  non-seal notes, and advances `last_verified` ONLY on confirmed-same
  values. **Manual proof run: 54/54 Safes read at fresh pins (Eth
  26,618,387 / Base 69,696,049), diff CLEAN (0 deltas)** — all
  aggregates re-measured identical; `last_verified` advanced to
  2026-12-13 for S-1–S-4. One residual: the S-7 stale count (above).
- **Evidence grade:** Live read (the proof run itself) + Test (the
  baseline assembly aborts on any inconsistency with graph.json /
  registry S-4).
- **Collapses:** the registry stops being a snapshot that decays.
  From tonight, a singleton migration, a handler change, or a module
  change anywhere in the 54 becomes a dated, reported delta within a
  day — the census's facts maintain themselves.

### WS-E — Grid feed, staged

- **Question:** Can the grid ship as a machine-readable feed in the
  existing control-state shape — staged, unpublished?
- **Verdict:** **Staged.** `staged-feed/grid-feed.json` (35,800 B,
  parses clean, cell populations sum to 54) follows the live
  control-state feed's conventions (version, generated_at with block
  pins Eth 26,618,138 / Base 69,680,605, signer block marked
  `PENDING_PUBLICATION_TAP`, sibling pointers). Verdict semantics are
  stated in words beside the census root, including the bytes-not-
  verdicts caveat. Status field: "STAGED — NOT PUBLISHED". A publish
  tap would copy it into `repo-stage/` as an append-only artifact
  (exact steps in `staged-feed/PUBLISH-NOTE.md`); nothing else is
  needed from engineering.
- **Evidence grade:** Test (structural validation against the source
  registry + the live feed's shape).
- **Collapses:** the distance between "we measured the grid" and "the
  grid is a product surface" is now exactly one tap and one file copy.

### WS-F — Verdict-binding fix

- **Question:** Can each census leaf bind its verdict semantics
  (verdict_axis + subject_class) beside the proof bytes, per Lane 3's
  specification — without breaking the retired-key receipt chain?
- **Verdict:** **Built and adopted in the dev tree. New root
  `1afac589b1d339732880294a6b2650432dc4fa4bc0eb59b870bf95254f1aa057`**
  (schema `greatnode/census-leaf/v1.0.3`, semantics hash
  `f40a6c58…e9c`). **Precondition verified BEFORE adopting, repeated
  after, identical:** the retired-key receipt (block 26,610,921)
  re-verifies (signature True, canonical hash match, kid re-derived),
  the v1 root reproduces, and the v1 pack originals are byte-identical.
  Re-seal at 0 RPC from retained data; verdicts derived mechanically
  (manifest guard fields + retained Lane I module counts): **52
  EXPOSURE / 2 EXPOSURE_VIA_MODULE / 1 CERT_NON_SAFE**. All 55
  preimages change by construction; the only leaves whose bound
  meaning differs from the issued verdict are C41/C44 — the B8
  correction is now inside the root instead of in addendum prose.
  Adversarial checks all pass (verdict flip, semantics bump, and byte
  flip each move the root; divergence exactly {C41, C44}).
  PROOF-MAP P-1 updated with the new root and the updated semantics
  statement; the v1 root's bytes-only caveat stays at full strength.
- **Evidence grade:** Test (retained-data computation, fully offline;
  precondition via the tree's own vetted verifier).
- **Collapses:** the root and the reading of the census can no longer
  drift apart silently — change a verdict or the meaning document and
  the root itself moves. The gap between "the bytes we sealed" and
  "the claim we publish" is closed for every future seal, and the
  existing census now carries its corrected reading inside its own
  commitment.

## REGISTRY STATE AFTER THIS PASS

S-2 carries the five handler identities + the defaults-monoculture
reframe; S-3 carries the computed grid; S-7's module-carrier count is
corrected to 13; PROOF-MAP P-1 carries the verdict-bound root and P-7
the JCS fix. `last_verified` for S-1–S-4 = 2026-12-13 (drift-watch
proof run). Demand honesty unchanged: proven demand paths remain
ZERO; every leverage path above is UNTESTED until Monday's send
measures it.

## WHAT REMAINS TAP-GATED

The grid feed's publish tap (WS-E note) · v0.1.3 promotion (carries
WS-C's JCS wiring, WS-F's bound leaves, the catalog/health scrub, the
rest of the queue) · the flagged WS-A next read (Extensible Safes'
domainVerifiers/safeMethods state) is Tier 0 whenever it is wanted.
