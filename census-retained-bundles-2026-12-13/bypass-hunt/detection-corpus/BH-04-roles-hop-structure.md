# BH-04 — Roles module hop structure: self-clones, owner-Safes, EOA caller sets

- **Axis:** module layer, downstream hop structure (Classes 3/4).
- **Subjects:** C08 ENS Endowment — Roles v2 proxy
  (`0xa23bebfd3628d6dd7b0638c147db11d9b6fabd59`); C21 Balancer Foundation —
  Roles v2 proxy (`0x13c61a25db73e7a94a244bd2205adba8b4a60f4a`); C10 CoW
  Solver Payouts — Roles v1 proxy
  (`0xadc87ecf8ff4009982893f17704394a15bbc25c4`).
- **Measured structure (exact), fresh reads at Eth pins 26,619,383 /
  26,619,394:**
  - C08 Roles v2 `getModulesPaginated` = **2 entries**: (i)
    `0x48dc0d88766a59e119e3f2585bc1dc5436ee6ce0` — a 45-byte EIP-1167
    clone whose embedded implementation is the **same Roles v2 impl**
    (`0xf2964ce6161ce0e75964fe7927ce114cb0b283d5`); its `avatar()` = C08,
    its `owner()` = **C39**; (ii) **C39 itself**
    (`0xb423e0f6e7430fa29500c5cc9bd83d28c8bd8978`, karpatkey Endowment
    Manager Safe).
  - C21 Roles v2 `getModulesPaginated` = **2 entries**: (i)
    `0xae7ee392fd7c8ae7391b4fc10fc4b942a994545c` — EIP-1167 clone of
    Roles v2 impl `0x9646fdad06d3e24444381f44362a3b0eb343d337`;
    `avatar()` = C21, `owner()` = `0x60716991…`; (ii)
    `0x60716991acda9e990bfb3b1224f1f0fb81538267` itself — a Safe,
    **threshold 2, 8 owners** (fresh `getOwners()`/`getThreshold()`).
  - C10 Roles v1 `getModulesPaginated` = **3 entries, all bare EOAs**
    (`eth_getCode` size 0): `0xb3bc390ba4103e505517f810ce378921b741326f`,
    `0xd94a0c0f3634b150b153de646790f25421ebd732`,
    `0x2960c7e910f198c3b95016508545a83422167046` — individual keys are
    direct authorized callers of the module.
  - All 5 Zodiac proxies (C06/C08/C10/C18/C21) re-confirmed at the hunt
    pin: `avatar()` = `target()` = `owner()` = the enabling Safe.
- **Verdict status:** VERIFIED as structure. **What it does NOT change:**
  C08/C21 role scoping stays NOT_RESOLVED (event-history blocker —
  100-block `eth_getLogs` cap vs 677,659+ blocks of history); C10 stays
  CLOSED-NO for avatar-targeting (preflight storage proof, roles 0–255;
  bound 256–65,535). The hop structure names *who may call* the modules;
  the scoping layer still decides *what they may do*.
- **Evidence grade:** FRESH READ (`getModulesPaginated`, `eth_getCode`
  with EIP-1167 code parsed byte-for-byte, `avatar()`/`owner()`,
  `getOwners()`/`getThreshold()`).
- **Evidence links:** `bypass-hunt-2026-12-12/HUNT.md` F-4, F-5;
  `work/hunt-results.json` → `phases.submodules`, `phases.submodule_info`,
  `phases.zodiac_views`; `work/hunt-gapfill-results.json` → `C08-sub`,
  `C21-sub`, `c21_sub_safe`; `preflight-2026-12-12/PREFLIGHT.md` Item 2.
- **How proven:** 7-Class Bypass Hunt, Dec 12, 2026.
- **What would change it:** the Roles v2 scoping resolution (role keys
  from ENS/Balancer published payloads → per-role storage reads); a
  module-list change on any of the three instances (drift-visible).
- **Census-supplement-v1.0.4:** YES (behind Mike's publish tap), with the
  scoping bound printed on its face.
