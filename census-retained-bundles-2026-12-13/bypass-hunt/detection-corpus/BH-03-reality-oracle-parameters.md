# BH-03 — Reality module oracle parameters, live values (C06, C18)

- **Axis:** module layer, oracle/timelock gate parameters (Class 6).
- **Subjects:** C06 GnosisDAO — RealityModuleERC20 proxy
  (`0x0d70332ceb7f3c94b061cda48327891e3449a9e1`); C18 1inch Treasury —
  RealityModuleETH proxy (`0xa62d2a75eb39c12e908e9f6bf50f189641692f2e`).
- **Measured numbers (exact), fresh `eth_call` at Eth pin 26,619,383:**
  - C06: `questionCooldown()` = **172,800 s (48 h)**;
    `questionTimeout()` = **172,800 s (48 h)**; `minimumBond()` =
    **100 × 10¹⁸** (ERC20 bond units); `oracle()` =
    `0x33aa365a53a4c9ba777fb5f450901a8eef73f0a9`.
  - C18: `questionCooldown()` = **259,200 s (72 h)**;
    `questionTimeout()` = **259,200 s (72 h)**; `minimumBond()` =
    **10¹⁷ wei (0.1 ETH)**; `oracle()` =
    `0x5b7dd1e86623548af054a4985f7fc8ccbb554e2c`.
  - Both: `arbitrator()` **REVERTS** — the getter is not exposed by the
    module; the arbitrator lives on the Realitio oracle side. Recorded as
    a revert, not filled in.
  - Both: `getModulesPaginated` **REVERTS** — the Reality modules expose
    no sub-module list; no hop-2 module structure exists via that view.
- **Verdict status:** VERIFIED — the oracle gate on the two generic-exec
  Reality paths now has measured parameters instead of a qualitative
  "oracle-gated" label: a proposal needs a bonded answer (100 units /
  0.1 ETH minimum) plus 48–72 h of timeout and a further 48–72 h cooldown
  before execution.
- **Evidence grade:** FRESH READ (direct `eth_call` ×5 per module).
- **Evidence links:** `bypass-hunt-2026-12-12/HUNT.md` F-3;
  `work/hunt-results.json` → `phases.reality_params`;
  `deep-discovery-2026-12-12/lane-B.md` §4 #7, #8.
- **How proven:** 7-Class Bypass Hunt, Dec 12, 2026.
- **What would change it:** a re-read at a new pin showing different
  parameter values (the modules expose setters gated by the Safe itself).
- **Census-supplement-v1.0.4:** APPENDIX (behind Mike's publish tap).
