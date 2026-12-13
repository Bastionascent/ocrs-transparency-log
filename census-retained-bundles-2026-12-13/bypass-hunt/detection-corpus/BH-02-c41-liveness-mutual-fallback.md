# BH-02 — C41 LivenessModule configured; C40 ↔ C41 mutual fallback 2-cycle

- **Axis:** module layer, dormant designed path / cross-Safe relation
  (Class 5).
- **Subjects:** C41 Optimism Security Council Safe
  (`0xc2819DC788505Aac350142A7A707BF9D03E3Bd03`) — module LivenessModule
  (`0x0454092516c9a4d636d3cafa1e82161376c8a748`); C40 (see BH-01).
- **Measured numbers (exact):** `livenessInterval()` = **8,460,000 s
  (≈ 97.9 days)**; `fallbackOwner()` = **C40**
  (`0x847B5c174615B1B7fDF770882256e2D3E95b9D92`). Combined with BH-01
  (C40's fallback = C41 at ≈ 30 days), the pair forms a **mutual
  dead-man's-switch 2-cycle** between the two Optimism census Safes.
- **Verdict status:** VERIFIED — both Optimism dead-man's switches are
  configured, and their fallback topology is a closed loop inside the
  census universe. Neither arming state was in the record before this
  hunt (Lane B: NOT_CHECKED for both).
- **Evidence grade:** FRESH READ (direct `eth_call`, Eth pin 26,619,394).
- **Evidence links:** `bypass-hunt-2026-12-12/HUNT.md` F-2;
  `work/hunt-gapfill-results.json` → `liveness_probes`;
  `deep-discovery-2026-12-12/lane-B.md` §4 #5, §4 #6.
- **How proven:** 7-Class Bypass Hunt, Dec 12, 2026.
- **What would change it:** a re-read showing a different interval or
  fallback owner on either module; either Safe removing its module
  (visible to the drift watch's module axis).
- **Census-supplement-v1.0.4:** YES (behind Mike's publish tap).
