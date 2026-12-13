# BH-06 — C52 UpgradeExecutor chain: zero EOAs at any hop ≤ 3

- **Axis:** module layer, upgrade-chain control (Classes 4/5).
- **Subject:** C52 Arbitrum Security Council
  (`0xF06E95eF589D9c38af242a8AAee8375f14023F85`) — module
  TransparentUpgradeableProxy (`0x3fffbadaf827559da092217e474760e2b2c3cedd`)
  → UpgradeExecutor impl (`0x3d745b8815f9be5bf053858165f8ab1f58c77932`),
  admin ProxyAdmin (`0x5613af0474eb9c528a34701a5b1662e3c8fa0678`).
- **Measured facts (exact), fresh reads at Eth pins 26,619,383 /
  26,619,397:** EIP-1967 slots re-confirm impl `0x3d745b88…` and admin
  `0x5613af04…`; the admin's code is **2,149 B** (a contract, not a key);
  `owner()` on the ProxyAdmin returns **the executor proxy itself**
  (`0x3fffbada…`); `hasRole(EXECUTOR_ROLE, C52 Safe)` = **true**;
  `hasRole(EXECUTOR_ROLE, ProxyAdmin)` = false; `hasRole(ADMIN_ROLE, ·)`
  = false for both the Safe and the ProxyAdmin (other ADMIN_ROLE holders
  were not enumerated — AccessControl membership is not list-enumerable;
  stated bound). The executor impl contains a DELEGATECALL opcode (fresh
  sweep) but **no** `execTransactionFromModule` selector in impl or
  proxy — it never calls into its Safe (Lane B mechanics, re-confirmed).
- **Verdict status:** VERIFIED — the only census module whose code can be
  repointed without its Safe (Lane B D-B4) has its upgrade authority
  fully resolved: it loops ProxyAdmin → owned by the executor proxy →
  executable only through the executor → whose EXECUTOR_ROLE is held by
  the Security Council Safe itself. **No bare key appears at any hop.**
- **Evidence grade:** FRESH READ (storage slots, `eth_getCode`,
  `owner()`, `hasRole` ×4). Identity of the executor remains Lane B's
  primary-source AIP/docs grade.
- **Evidence links:** `bypass-hunt-2026-12-12/HUNT.md` F-7;
  `work/hunt-results.json` → `phases.c52_and_safer`;
  `work/hunt-c52roles-results.json`;
  `deep-discovery-2026-12-12/lane-B.md` §4 #15, D-B4.
- **How proven:** 7-Class Bypass Hunt, Dec 12, 2026.
- **What would change it:** a different address in either EIP-1967 slot
  at a re-read pin; an ADMIN_ROLE grant to an EOA (not enumerable —
  detectable only via grant events, which sit behind the same log cap).
- **Census-supplement-v1.0.4:** APPENDIX (behind Mike's publish tap).
