# BH-01 — C40 SaferSafes is ARMED (stored liveness configuration)

- **Axis:** module layer, dormant designed path (Class 5/6).
- **Subject:** C40 Optimism Foundation Upgrade Safe
  (`0x847B5c174615B1B7fDF770882256e2D3E95b9D92`) — module SaferSafes
  (`0xa8447329e52f64aed2bfc9e7a2506f7d369f483a`).
- **Measured numbers (exact):** `livenessSafeConfiguration(C40)` returns a
  stored configuration: **liveness interval 2,588,160 s (≈ 29.96 days)**,
  **fallback owner = C41** (`0xc2819DC788505Aac350142A7A707BF9D03E3Bd03`).
  Read identically at two pins (Eth 26,619,383 and 26,619,394).
- **Verdict status:** VERIFIED — the module's designed owner-replacement +
  guard-removal path (Lane B, verified source) has a live configuration.
  Live effect today is bounded by two facts: the flow is challenge-gated
  per source, and C40 carries no guard in the baseline, so an unanswered
  challenge window yields owner replacement toward C41, not guard removal.
- **Evidence grade:** FRESH READ (direct `eth_call`, two pins, identical).
  The designed path itself is RETAINED verified source (Lane B).
- **Evidence links:** `bypass-hunt-2026-12-12/HUNT.md` F-1;
  `bypass-hunt-2026-12-12/work/hunt-results.json` → `phases.c52_and_safer`;
  `work/hunt-gapfill-results.json` → `safer_config_reread`;
  `deep-discovery-2026-12-12/lane-B.md` §1.2, §4 #6.
- **How proven:** 7-Class Bypass Hunt, Dec 12, 2026 — the arming read Lane B
  explicitly left NOT_CHECKED, executed at fresh pins.
- **What would change it:** a re-read showing the configuration zeroed or
  repointed; C40 acquiring a guard (would upgrade the live effect to
  guard removal as well).
- **Census-supplement-v1.0.4:** YES (behind Mike's publish tap).
