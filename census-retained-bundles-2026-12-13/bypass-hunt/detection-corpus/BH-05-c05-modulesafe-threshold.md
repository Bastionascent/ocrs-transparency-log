# BH-05 — C05 module-Safe: threshold 2-of-2, both owners are Safes

- **Axis:** module layer, Safe-as-module control (Class 4; Class 5
  negative).
- **Subject:** C05 SafeDAO & GnosisDAO Joint Treasury
  (`0xd28b432f06cb64692379758b88b5fcdfc4f56922`) — its sole module is a
  Safe itself (`0xcf66266b744a1b7db0c6a741eff20f9670ad586d`) with a full
  generic exec path back into C05 (Lane B).
- **Measured numbers (exact), fresh reads at Eth pin 26,619,383:**
  `getThreshold()` = **2**; `getOwners()` = **2 owners** —
  `0x849d52316331967b6ff1198e5e32a0eb168d039d` (a nested Safe in the
  resolved graph, threshold 3 of 6) and
  `0x8cf60b289f8d31f737049b590b5e4285ff0bd1d1`; `eth_getCode` shows
  **both owners are 171-byte Safe proxies** (contracts, not keys); the
  module-Safe's own module list is **empty**.
- **Verdict status:** VERIFIED — Lane B's threshold NOT_CHECKED (its call
  used a wrong selector) is closed: the generic-exec path into C05 needs
  **2-of-2 module-Safe approvals, each itself a Safe**. No single-EOA
  control exists at this hop; control resolves into the resolved nested
  graph already baselined by the control investigation.
- **Evidence grade:** FRESH READ (`getThreshold()`, `getOwners()`,
  `eth_getCode` ×2, `getModulesPaginated`).
- **Evidence links:** `bypass-hunt-2026-12-12/HUNT.md` F-6;
  `work/hunt-results.json` → `phases.c05_modulesafe`;
  `deep-discovery-2026-12-12/lane-B.md` §1.6, §4 #13, D-B6.
- **How proven:** 7-Class Bypass Hunt, Dec 12, 2026.
- **What would change it:** a threshold or owner change on the
  module-Safe (drift-visible via the actor layer once watched).
- **Census-supplement-v1.0.4:** YES — correction-grade (replaces a
  NOT_CHECKED in the capability census), behind Mike's publish tap.
