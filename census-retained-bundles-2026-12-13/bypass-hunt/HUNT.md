# 7-CLASS UNMONITORED MODULE & NON-THRESHOLD BYPASS HUNT — Dec 12, 2026

Mike's order, 23:53 CST. Bounded, zero-spend, READ-ONLY. Nothing published,
no Monday packet touched, no cron or `re-walk.py` modified.

**Transport (as run):** dRPC only (`eth.drpc.org`, `base.drpc.org`), python
`requests`, explicit User-Agent, JSON-RPC batch ≤ 3, pace ≥ 1.1 s, every HTTP
request raw-logged (`work/hunt-raw.jsonl`). **Totals: 93 HTTP requests, 137
RPC calls, 93 × HTTP 200, ZERO HTTP 429s** — the RATE_LIMITED_PARTIAL abort
never fired. **Zero historical block-tag reads**: every call was made at the
single pin captured at run start per chain — **Ethereum 26,619,383**,
**Base 69,755,292** (gap-fill runs at Eth 26,619,394 / 26,619,397, Base
69,755,962; each value below names its pin family). SETTLE_LIVE = 0,
t_custody = 0 throughout.

**Class map used in the table** (Mike's classes 1–7, flags a/b/c assigned):
Class 1 = caller-controlled-operation / delegatecall exec path into the Safe
(flag a) · Class 2 = public multicall/batch entrypoint without self-call
protection (flag b) · Class 3 = Zodiac Roles/Delay modifier control &
scoping (flag c) · Class 4 = downstream hop control relocation surfaced by
the walk (admin/owner/module hops, depth ≤ 3) · Class 5 = single-EOA
keeper/admin control + armed dormant execution paths · Class 6 =
oracle/timelock module parameters + dormancy · Class 7 = non-module sibling
bypasses (ExtensibleFallbackHandler registrations; ApproveHash).

---

## FAILURES / GAPS FIRST

1. **Class 3 (Roles v2 scoping) remains NOT_RESOLVED for C08 and C21** —
   unchanged from the preflight, and this hunt did not storm the blocker:
   Roles v2 exposes no on-chain scoping view and its role keys are arbitrary
   bytes32, so the only chain-native resolution is AssignRoles/scoping event
   history, and dRPC's free plan caps `eth_getLogs` at 100-block ranges
   (HTTP 400, code 35, measured in the preflight). C08's history alone is
   677,659 blocks ≈ 6,777 capped calls. The exact missing input is the same
   one the preflight named: the instances' role keys from the DAOs'
   published permission payloads (ENS / Balancer executable proposals),
   after which each role reads in dozens of calls. **The "9 by capability"
   headline stays dead: live rewritable = 6 confirmed, ceiling 8** — this
   hunt adds hop structure under C08/C21 (below) but no scoping verdict.
2. **Class 6 dormancy leg is NOT_CHECKED universe-wide — no dates were
   fabricated.** Dating a module's last execution needs >180 days of log
   history: ≈ 1.08 M Ethereum blocks ≈ **10,800 capped `eth_getLogs` calls
   per module address** (Base: ≈ 64.8 M blocks ≈ 648,000 calls). Outside a
   bounded pass on this plan. Every module's dormancy status is therefore
   unstated, not "active".
3. **Class 7(ii) ApproveHash is a 100-block window, not a scan.** Scanned:
   Ethereum blocks **26,619,284–26,619,383** (45 census emitters, one call)
   and Base blocks **69,755,193–69,755,292** (9 emitters, one call) —
   **0 ApproveHash events on either chain in-window**, so no
   `approvedHashes` state leg arose. The remainder is NOT_CHECKED: a
   full-history emitter-array scan at the measured cap costs **266,194
   calls (Ethereum) / 697,553 calls (Base)** from block 0; even bounded to
   Safe lifetimes it stays in the 10⁵–10⁶ range. No still-live eternal
   approval is proven OR excluded beyond the window.
4. **Class 2's negative is dictionary-bounded.** The batch/multicall scan
   matched a 7-signature dictionary (`multicall(bytes[])`,
   `aggregate((address,bytes)[])`, `tryAggregate`, `aggregate3`,
   `aggregate3Value`, `multiSend(bytes)`, `executeBatch(address[],bytes[])`)
   against PUSH4 dispatcher candidates extracted by linear sweep (push-data
   aware) from all 23 code targets at the hunt pins: **zero hits in every
   module implementation**. A batch entrypoint under a novel signature
   would not match the dictionary — that is the stated bound of the
   negative. Where no entrypoint exists, the "without self-call
   protection" leg is moot.
5. **DELEGATECALL opcode call-sites in the Roles impls were not
   re-derived.** Fresh linear sweeps find a real DELEGATECALL opcode in
   both Roles impls (v1 `0xd8dfc1d9…`, v2 `0xf2964ce6…` / `0x9646fdad…`) —
   and in the C52 executor impl (see row C52). For the Roles impls, Lane
   B's verified-source read routes every Safe-facing exec entry through
   `avatar.execTransactionFromModule` (a CALL), and no source path was
   found there by which the module delegatecalls into the Safe; the
   opcode's internal call site is recorded as a bounded unknown, **not**
   flagged as a Class 1 bypass. All five EIP-1167 proxies and both Safe
   proxies also contain DELEGATECALL — that is proxy mechanics, identified
   as such, not a finding.
6. **Reality `arbitrator()` is not exposed by either module** — the call
   reverts on both proxies (fresh `eth_call`, code 3). The arbitrator
   lives on the Realitio oracle side; the modules expose `oracle()`
   instead (values in the table). Reported as a revert, not filled in.

---

## NEW PROVEN FINDINGS (this hunt)

- **F-1 — C40's SaferSafes is ARMED.** Lane B left its arming state
  NOT_CHECKED. Fresh `eth_call` at two pins (26,619,383 and 26,619,394,
  identical returns): `livenessSafeConfiguration(C40)` returns a stored
  configuration — **liveness interval 2,588,160 s (≈ 29.96 days),
  fallback owner = C41** (`0xc2819dc7…`). The designed owner-replacement +
  guard-removal path (Lane B, verified source) therefore has a live
  configuration to act on. The flow remains challenge-gated per source,
  and C40 carries no guard in the baseline, so today's live effect of an
  unanswered challenge window is owner replacement toward C41 — not guard
  removal. Corpus: BH-01.
- **F-2 — C41's LivenessModule is CONFIGURED, and the two Optimism Safes
  are each other's fallback.** Fresh reads: `livenessInterval()` =
  **8,460,000 s (≈ 97.9 days)**, `fallbackOwner()` = **C40**
  (`0x847b5c17…`). With F-1, the pair forms a **mutual dead-man's-switch
  2-cycle**: C40 silent ≈ 30 days → control flows toward C41; C41's
  signers silent ≈ 98 days → its fallback owner is C40. Neither arming
  state was in the record before tonight. Corpus: BH-02.
- **F-3 — Reality oracle parameters, read live for the first time**
  (Class 6): C06 — cooldown **172,800 s (48 h)**, timeout **172,800 s**,
  minimumBond **100 × 10¹⁸** (ERC20 bond units), oracle
  `0x33aa365a53a4c9ba777fb5f450901a8eef73f0a9`. C18 — cooldown
  **259,200 s (72 h)**, timeout **259,200 s**, minimumBond **0.1 ETH**
  (10¹⁷ wei), oracle `0x5b7dd1e86623548af054a4985f7fc8ccbb554e2c`.
  `arbitrator()` reverts on both (gap 6). Corpus: BH-03.
- **F-4 — Roles v2 hop structure (Class 4): each Roles v2 instance
  carries a clone of itself plus its owner-Safe in its own module list.**
  Fresh `getModulesPaginated` + view reads: C08's Roles module lists
  **2 sub-modules** — `0x48dc0d88…` (EIP-1167 clone whose implementation
  is the *same* Roles v2 impl `0xf2964ce6…`; its `avatar()` = C08, its
  `owner()` = **C39**) and **C39 itself** (`0xb423e0f6…`, the karpatkey
  Endowment Manager Safe). C21's Roles module lists **2 sub-modules** —
  `0xae7ee392…` (EIP-1167 clone of Roles v2 impl `0x9646fdad…`;
  `avatar()` = C21, `owner()` = `0x60716991…`) and **`0x60716991…`**
  itself, a Safe whose fresh reads give **threshold 2, 8 owners**. These
  are the only non-owner callers the module-manager layer admits; what
  they may *do* still turns on the unread role scoping (gap 1). The
  Reality modules expose no sub-module list at all — `getModulesPaginated`
  reverts on both proxies (fresh read). Corpus: BH-04.
- **F-5 — C10's Roles v1 caller set is enumerated: three bare EOAs.**
  Fresh `getModulesPaginated` on the v1 proxy returns 3 entries, and
  `eth_getCode` returns size **0 for all three** (`0xb3bc390b…`,
  `0xd94a0c0f…`, `0x2960c7e9…`) — individual keys are direct authorized
  callers of the module. This does not reopen C10: the preflight's proven
  storage layout showed `targets[avatar]` empty for roles 0–255, so no
  probed role lets any caller target the Safe itself (bound: role indices
  256–65,535 unprobed). Corpus: BH-04 (shared entry).
- **F-6 — C05's module-Safe threshold is 2 — Lane B's NOT_CHECKED closed,
  and the Class 5 single-EOA flag does NOT fire.** Fresh reads at the hunt
  pin: `getThreshold()` = **2**, `getOwners()` = 2 owners, and
  `eth_getCode` shows **both owners are 171-byte Safe proxies**
  (`0x849d5231…`, itself a nested Safe at 3-of-6 in the resolved graph;
  `0x8cf60b28…`). The full generic-exec path into C05 therefore requires
  2-of-2 module-Safe approvals, each itself a Safe — control resolves
  into the already-baselined nested graph, never to a bare key at this
  hop. The module-Safe's own module list is empty (fresh read). Corpus:
  BH-05.
- **F-7 — C52's upgrade chain contains zero EOAs (Class 4/5 closure).**
  Fresh reads: EIP-1967 slots at the hunt pin re-confirm impl
  `0x3d745b88…` and admin `0x5613af04…`; the admin's code is **2,149 B**
  (a ProxyAdmin-class contract, not a key); `owner()` on the ProxyAdmin
  returns **the executor proxy itself** (`0x3fffbada…`); and
  `hasRole(EXECUTOR_ROLE, C52 Safe)` = **true** (fresh read, pin
  26,619,397) while `hasRole(ADMIN_ROLE, ·)` = false for both the Safe
  and the ProxyAdmin (other ADMIN_ROLE holders were not enumerated —
  role membership is not list-enumerable; stated bound). Upgrade
  authority therefore loops back to the Security Council Safe's own role
  gate; no bare key appears at any hop ≤ 3. The executor impl does
  contain a DELEGATECALL opcode (fresh sweep) — consistent with its
  execute-as-itself design (Lane B); it has **no**
  `execTransactionFromModule` path into its Safe (selector absent from
  impl and proxy, re-confirmed fresh). Corpus: BH-06.
- **F-8 — Class 7(i) closed with a uniform negative: all 5
  ExtensibleFallbackHandler Safes carry exactly the canonical
  registration and nothing custom.** Fresh reads at the hunt pins
  (handler `0x2f55e8b2…`, both chains): for C02, C21, C22, C26, C28 —
  `domainVerifiers[safe][GPv2 domain separator]` =
  **`0xfdafc9d1902f4e0b84f65f49f244b32b31013b74`** (the ComposableCoW
  verifier) on all five; `domainVerifiers[safe][the Safe's own domain
  separator]` = **0** on all five; `safeMethods[safe][0x1626ba7e]` and
  `safeMethods[safe][0x20c13b0b]` = **0** on all five. This is the read
  WS-A flagged as never done. The one registration present is the
  documented ComposableCoW wiring, identical across two chains and five
  unrelated orgs — a defaults fact, not a bypass. Corpus: BH-07.

---

## STRICT PER-WALLET TABLE

| Safe ID | Bypass Class (1–7) | Hop Depth | Target / Module Address | Verified Live vs Capability-Only | Exact Evidence Grade |
|---|---|---|---|---|---|
| C05 | 4 | 1→2 | Module-Safe `0xcf66266b744a1b7db0c6a741eff20f9670ad586d` | **Verified Live** — threshold 2-of-2, both owners Safe contracts; no single-EOA control at this hop (Class 5 negative) | FRESH READ (this hunt, pin Eth 26,619,383): `getThreshold()`, `getOwners()`, `eth_getCode` ×2, `getModulesPaginated` (empty). **NEW** (closes Lane B gap #6) |
| C06 | 1 | 1 | RealityModuleERC20 proxy `0x0d70332ceb7f3c94b061cda48327891e3449a9e1` → impl `0x6f628f0c3a3ff75c39cf310901f10d79692ed889` | Capability-Only — generic exec gated by oracle answer (Lane B test b) | RETAINED verified source (Lane B) + FRESH selector scan at hunt pin (impl: `execTransactionFromModule` present, DELEGATECALL opcode ABSENT). Baseline re-confirmed |
| C06 | 6 | 1 | same proxy | **Verified Live** — cooldown 172,800 s; timeout 172,800 s; minimumBond 100×10¹⁸; oracle `0x33aa365a53a4c9ba777fb5f450901a8eef73f0a9`; `arbitrator()` REVERTS | FRESH READ (this hunt): direct `eth_call` ×5 at pin. **NEW** |
| C08 | 3 | 1 | Roles v2 proxy `0xa23bebfd3628d6dd7b0638c147db11d9b6fabd59` → impl `0xf2964ce6161ce0e75964fe7927ce114cb0b283d5` | Capability-Only — avatar-scoping **NOT_RESOLVED** (event-history blocker, gap 1) | RETAINED (Lane B + preflight Item 2). No new read can close it on this plan |
| C08 | 4 | 2 | Roles clone `0x48dc0d88766a59e119e3f2585bc1dc5436ee6ce0` (impl = Roles v2 `0xf2964ce6…`); C39 Safe `0xb423e0f6e7430fa29500c5cc9bd83d28c8bd8978` | **Verified Live** (structure) — clone's `avatar()` = C08, `owner()` = C39; both in parent Roles module list | FRESH READ (this hunt): `getModulesPaginated`, `eth_getCode` (1167 code parsed), `avatar()`/`owner()`. **NEW** |
| C10 | 3 | 1 | Roles v1 proxy `0xadc87ecf8ff4009982893f17704394a15bbc25c4` → impl `0xd8dfc1d938d7d163c5231688341e9635e9011889` | **CLOSED — NO** avatar-scoped role in probed space (roles 0–255; bound 256–65,535 unprobed) | RETAINED storage proof (preflight Item 2: layout proven on 5/5 slots before probing). Not re-run |
| C10 | 4 | 2 | Roles v1 module list: EOAs `0xb3bc390ba4103e505517f810ce378921b741326f`, `0xd94a0c0f3634b150b153de646790f25421ebd732`, `0x2960c7e910f198c3b95016508545a83422167046` | **Verified Live** — 3 bare EOAs are direct authorized module callers (role-gated; avatar-targeting closed per row above) | FRESH READ (this hunt): `getModulesPaginated` + `eth_getCode` size 0 ×3. **NEW** |
| C10 | 4 | 1 | Module = C17 Safe `0xca771eda0c70aa7d053ab1b25004559b918fe662` | Verified Live (baseline) — full generic exec gated by C17's own 3-of-5 | RETAINED (registry S-7 / Lane B) + FRESH: C17's module list = claim module only. Baseline re-confirmed |
| C17 | — | 1 | Claim module `0xd2d2946402c60d1c97195fa22ead21812e1ff25d` | No flag — purpose-bound surface; no admin/`setGuard` selectors | FRESH selector scan at hunt pin (4,107 B; DELEGATECALL absent). Baseline re-confirmed (Lane B INFERENCE identity stands) |
| C18 | 1 | 1 | RealityModuleETH proxy `0xa62d2a75eb39c12e908e9f6bf50f189641692f2e` → impl `0x72d453a685c27580acdfcf495830eb16b7e165f8` | Capability-Only — generic exec gated by oracle answer | RETAINED verified source (Lane B) + FRESH selector scan (as C06). Baseline re-confirmed |
| C18 | 6 | 1 | same proxy | **Verified Live** — cooldown 259,200 s; timeout 259,200 s; minimumBond 0.1 ETH (10¹⁷ wei); oracle `0x5b7dd1e86623548af054a4985f7fc8ccbb554e2c`; `arbitrator()` REVERTS | FRESH READ (this hunt): direct `eth_call` ×5 at pin. **NEW** |
| C21 | 3 | 1 | Roles v2 proxy `0x13c61a25db73e7a94a244bd2205adba8b4a60f4a` → impl `0x9646fdad06d3e24444381f44362a3b0eb343d337` | Capability-Only — avatar-scoping **NOT_RESOLVED** (gap 1) | RETAINED (Lane B + preflight Item 2) |
| C21 | 4 | 2 | Roles clone `0xae7ee392fd7c8ae7391b4fc10fc4b942a994545c` (impl = Roles v2 `0x9646fdad…`); Safe `0x60716991acda9e990bfb3b1224f1f0fb81538267` | **Verified Live** (structure) — clone's `avatar()` = C21, `owner()` = `0x60716991…`, which is itself in the module list at **threshold 2 of 8 owners** | FRESH READ (this hunt): `getModulesPaginated`, 1167 parse, `avatar()`/`owner()`, `getOwners()`/`getThreshold()` on `0x60716991…`. **NEW** |
| C40 | 5 | 1 | SaferSafes `0xa8447329e52f64aed2bfc9e7a2506f7d369f483a` | **Verified Live — ARMED**: stored liveness config, interval 2,588,160 s, fallback owner = C41; designed guard-removal path is challenge-gated (source) and C40 has no guard set (baseline), so live effect = owner replacement | FRESH READ (this hunt): `livenessSafeConfiguration(C40)` at two pins, identical. **NEW** (Lane B arming was NOT_CHECKED). Designed path itself: RETAINED verified source (Lane B) |
| C41 | 5 | 1 | LivenessModule `0x0454092516c9a4d636d3cafa1e82161376c8a748` | **Verified Live — CONFIGURED**: interval 8,460,000 s, fallbackOwner = C40 → mutual fallback 2-cycle with C40 | FRESH READ (this hunt): `livenessInterval()`, `fallbackOwner()`. **NEW** |
| C44 | 1 | 1 | sudoImplant `0xbe01dadf8c85277ab8db9ceaa1cb5a5f24426cc7`; BORG sibling `0x991c8581df1bb51672e958a7fdcbe74288a1acac` | Capability (designed Safe-admin path; baseline S-8) — sibling remains owner-axis only | RETAINED (S-8, Sourcify exact match) + FRESH selector re-scan at hunt pin: sets unchanged; sibling still lacks `setGuard`/`enableModule`; DELEGATECALL absent in both. Baseline re-confirmed, not new |
| C52 | 4 | 2→3 | UpgradeExecutor proxy `0x3fffbadaf827559da092217e474760e2b2c3cedd` → ProxyAdmin `0x5613af0474eb9c528a34701a5b1662e3c8fa0678` | **Verified Live** — admin is a 2,149 B contract; ProxyAdmin's owner = the executor proxy itself; `EXECUTOR_ROLE` held by C52 Safe; **zero EOAs at any hop ≤ 3** (Class 5 negative) | FRESH READ (this hunt): EIP-1967 slots, `eth_getCode`, `owner()`, `hasRole` ×4 (pin 26,619,397). **NEW** closure |
| C02 | 7 | 1 | ExtensibleFallbackHandler `0x2f55e8b20d0b9fefa187aa7d00b6cbe563605bf5` (Base) | **Verified Live — canonical registration only, no bypass**: `domainVerifiers[safe][GPv2 sep]` = `0xfdafc9d1902f4e0b84f65f49f244b32b31013b74`; `[safe sep]` = 0; `safeMethods` ×2 = 0 | FRESH READ (this hunt, Base pin 69,755,292): `domainSeparator()` ×2, `domainVerifiers` ×2, `safeMethods` ×2. **NEW** negative |
| C21 | 7 | 1 | same handler (Ethereum) | **Verified Live — canonical registration only** (same values as C02 row) | FRESH READ (this hunt, Eth pin). **NEW** negative |
| C22 | 7 | 1 | same handler (Ethereum) | **Verified Live — canonical registration only** (same values) | FRESH READ (this hunt, Eth pin). **NEW** negative |
| C26 | 7 | 1 | same handler (Ethereum) | **Verified Live — canonical registration only** (same values) | FRESH READ (this hunt, Eth pin). **NEW** negative |
| C28 | 7 | 1 | same handler (Ethereum) | **Verified Live — canonical registration only** (same values) | FRESH READ (this hunt, Eth pin). **NEW** negative |
| ALL 54 | 7 | — | ApproveHash event scan, both chains | **Verified Live (window only)** — 0 events in Eth 26,619,284–26,619,383 (45 emitters) and Base 69,755,193–69,755,292 (9 emitters); remainder **NOT_CHECKED** (266,194 / 697,553 calls at cap for full history) | FRESH READ (this hunt): `eth_getLogs` ×2 at pins. Window is stated, never presented as a full scan |
| UNIVERSE | 2 | — | All 23 code targets (15 distinct modules + impls + handler, both chains) | **Verified Live (negative, dictionary-bounded)** — 0 batch/multicall entrypoint selectors in any module implementation | FRESH READ (this hunt): linear-sweep PUSH4 extraction vs 7-signature dictionary at hunt pins |
| UNIVERSE | 6 | — | Dormancy (>180 d since last execution), all modules | **NOT_CHECKED** — needs ≈10,800 capped log calls per module address (Eth); not attempted; no dates stated | Arithmetic from the measured 100-block cap (preflight Item 2) |

**Aggregate line (no flags, no silence):** the remaining **37 Safes** —
C03, C07, C09, C11, C12, C13, C14, C15, C16, C19, C20, C23, C24, C25, C27,
C29, C30, C32, C33, C34, C35, C36, C37, C38, C39, C42, C43, C45, C46, C47,
C48, C49, C50, C51, C53, C54, C55 — carry **no enabled modules** (retained
B8 module walks, empty sets) and therefore no Class 1–6 surface; their only
Class 7 exposure is the shared ApproveHash window row above. The three
module-carrying Safes with **no flag in any class** are named, not buried:
**C01** and **C04** (AllowanceModule only — allowance-capped transfer
surface, Lane B baseline; fresh scans at hunt pins show no DELEGATECALL
opcode and no batch selectors) and **C17** (claim module row above; its
exposure is as C10's module, row C10/4).

**Zodiac view re-confirmation (all 5 proxies, fresh at hunt pin):**
`avatar()` = `target()` = `owner()` = the enabling Safe for C06, C08, C10,
C18, C21 — no hop-1 pointer has moved since Lane B's pin 26,618,996 read.

---

## COUNTS

- Module instances walked: **17** (13 Safes) — Lane B retained sets, every
  distinct code target (23 incl. impls, proxies, handler, both chains)
  re-scanned fresh at the hunt pins.
- Hop-2/3 structures newly resolved: **5** (C08 clone+C39, C21 clone+Safe,
  C05 module-Safe threshold/owners, C52 admin loop, C10 EOA caller set).
- Newly PROVEN items staged to the detection corpus: **7** (BH-01…BH-07).
- Live rewritable count after this hunt: **6 confirmed, ceiling 8**
  (unchanged — the hunt deepened structure; it did not move the scoping
  verdict, and says so).
- Single-EOA keeper/admin control found at any hop ≤ 3: **0 new** (C10's
  three caller EOAs are role-gated module callers, not keepers; C52's
  chain and C05's module-Safe both resolve to contracts/Safes).
- Transport: 93 HTTP / 137 RPC, all 200, **0 × 429**, pace ≥ 1.1 s held.

## CENSUS-SUPPLEMENT-v1.0.4 FLAGS (behind Mike's publish tap — nothing published)

- **BH-01 (C40 armed) — YES.** Changes how C40 reads: a designed
  guard-removal/owner-replacement path with a live config is a different
  fact from an unarmed capability.
- **BH-02 (C41 configured + C40↔C41 mutual fallback cycle) — YES.** A new
  structural relation between two census Safes that no face-value read
  shows.
- **BH-04 (Roles hop structure + C10 caller EOAs) — YES.** The depth-2
  shape of the Roles population, with the scoping bound stated on its
  face.
- **BH-07 (Extensible uniformity) — YES.** Closes the handler axis WS-A
  left open: five Safes, one canonical registration, zero custom routing.
- **BH-05 (C05 module-Safe 2-of-2) — YES (correction-grade).** Replaces a
  NOT_CHECKED in the capability census with a measured value.
- **BH-03 (Reality parameters) — APPENDIX.** Evidence completion for the
  oracle gate; load-bearing only if the supplement quotes the gate's
  strength.
- **BH-06 (C52 zero-EOA upgrade chain) — APPENDIX.** A closure proof for
  the one module Lane B could only identify by documents.

## METHOD / FILES

- Scripts: `work/hunt.py`, `work/hunt_gapfill.py`, `work/hunt_c52roles.py`
  (instrumented transport shared; raw log `work/hunt-raw.jsonl`, results
  `work/hunt-results.json`, `work/hunt-gapfill-results.json`,
  `work/hunt-c52roles-results.json`).
- Retained inputs: `deep-discovery-2026-12-12/lane-B.md`,
  `preflight-2026-12-12/PREFLIGHT.md` Item 2,
  `causality-collapse-2026-12-12/ws-a-handlers.md`,
  `thesis-leverage-2026-12-12/census/census-manifest.json` (Safe universe
  loaded from the manifest itself — no hand-transcribed addresses).
- Watch module: `actor-control-delta-v1/SPEC.md` + working tests (staged
  only — no cron edited, `re-walk.py` untouched).
