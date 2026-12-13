# BH-07 — ExtensibleFallbackHandler registrations: uniform canonical, zero custom

- **Axis:** non-module sibling surface (Class 7(i)) — the read WS-A
  flagged as never done.
- **Subjects:** the 5 ExtensibleFallbackHandler Safes — C02 Aerodrome
  (Base), C21 Balancer Foundation, C22 Synthetix Treasury Council, C26
  Olympus DAO, C28 Gitcoin CSDO — handler
  `0x2f55e8b20d0b9fefa187aa7d00b6cbe563605bf5` on both chains.
- **Measured values (exact), fresh reads at Eth pin 26,619,383 / Base pin
  69,755,292, identical pattern on all 5 Safes:**
  - `domainVerifiers[safe][GPv2 domain separator]` =
    **`0xfdafc9d1902f4e0b84f65f49f244b32b31013b74`** (the ComposableCoW
    verifier) — GPv2 separators read live per chain (Eth
    `0xc078f884…`, Base `0xd72ffa78…`).
  - `domainVerifiers[safe][the Safe's own domain separator]` = **0**.
  - `safeMethods[safe][0x1626ba7e]` = **0** and
    `safeMethods[safe][0x20c13b0b]` = **0** (no custom method routing for
    either `isValidSignature` form).
- **Verdict status:** VERIFIED NEGATIVE — no non-default verifier or
  handler registration exists on any of the five. The single registration
  present is the documented ComposableCoW wiring, byte-identical in
  effect across two chains and five unrelated organizations: a defaults
  fact about the one deliberately-chosen handler in the census, not a
  bypass.
- **Evidence grade:** FRESH READ (`domainSeparator()` on each Safe and on
  GPv2Settlement per chain; `domainVerifiers` ×2 keys and `safeMethods`
  ×2 keys per Safe — 27 calls).
- **Evidence links:** `bypass-hunt-2026-12-12/HUNT.md` F-8;
  `work/hunt-results.json` → `phases.extensible`;
  `causality-collapse-2026-12-12/ws-a-handlers.md` §4 (the open read this
  closes).
- **How proven:** 7-Class Bypass Hunt, Dec 12, 2026.
- **What would change it:** any future non-zero `domainVerifiers` /
  `safeMethods` value under a non-GPv2 key on these Safes (a Stage-1
  watch item in actor-control-delta-v1's handler leg — note the current
  drift watch reads the handler *slot*, not these mappings; the gap is
  named in the spec).
- **Census-supplement-v1.0.4:** YES (behind Mike's publish tap).
