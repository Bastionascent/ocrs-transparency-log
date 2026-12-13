# LANE B — MODULE CAPABILITY CENSUS (Deep Discovery Pass, Dec 12, 2026)

Read-only, $0 spend, zero external sends. Retained data reused first; fresh reads were
`eth_getCode` / `eth_getStorageAt` / `eth_call` via dRPC only, at stated pins, plus
Sourcify v2 records and OpenChain signature lookups. All fresh chain reads carry the
census convention **RE_DERIVED_UNFINALIZED** (`latest`-family pins, not census pins).

**Universe (verified from files, not the brief):** 13 module-carrying Safes, **17 module
instances**, **15 distinct module addresses**. Sources: Lane I results (10 Safes, 14
instances) + C5b resume results (C40, C52) + Lane 7 storage walk (C01). This matches the
syzygy graph's 15-entry `module_codehash_table` exactly. Census verdict split verified in
REGISTRY.md: 41 plain EXPOSURE / 11 module-carrying plain EXPOSURE / 2 EXPOSURE_VIA_MODULE
(C41, C44). Registry S-7's "13 module-carrying Safes" is confirmed.

---

## 1. FAILURES / GAPS FIRST

1. **Roles role-scoping NOT read per instance.** For the three Zodiac Roles modules
   (C08, C10, C21), the contract has a generic role-scoped exec path, but whether any
   *live* role is scoped to target the Safe (avatar) itself — the configuration that would
   make guard replacement actually reachable today — was not read. Guard-replacement via
   Roles is a **contract capability**, not a proven live configuration. Falsifier: read
   each Roles instance's role target/function scoping; if no role scopes the avatar
   address, the live guard-replacement claim for C08/C10/C21 dies (capability remains).
2. **SaferSafes arming state NOT read.** C40's module code contains a designed
   `setGuard(address(0))` call (see §4), but whether a liveness configuration for C40 is
   stored in it (`livenessSafeConfiguration(C40)`) was not read. Capability is proven from
   verified source; "armed today" is NOT_CHECKED. Same caveat for C41's LivenessModule.
3. **991c8581 (C44 module 2) still not source-verified** (Sourcify 404, re-checked this
   pass). Classification rests on a fresh bytecode selector byte-scan at pin 26618993
   plus C5b's retained OpenChain selector names — INFERENCE grade, as in the registry.
4. **d2d29464 (C17's module) has no Sourcify record** (404, re-checked). Classification
   rests on fresh dispatcher-selector extraction + OpenChain names — INFERENCE grade.
5. **C52's implementation is not Sourcify-verified** (404). Its identity as Arbitrum's
   UpgradeExecutor rests on the Arbitrum AIP forum text + DAO docs, which name both the
   proxy and implementation addresses exactly — primary-source grade, not source code.
6. **cf66266b module-Safe's threshold NOT read** (the threshold call in this pass used a
   wrong selector and reverted; owners were read successfully — 2 owners). Not material
   to capability: any threshold ≥1 of its owners controls its exec path.
7. **Module sets are retained at census / Lane I / C5b / Lane 7 pins; capability reads are
   at fresh pins 26618986–26618996.** A module enabled/disabled between those pins is
   invisible to this join (standing census residual #3).

---

## 2. EVERY ENABLED MODULE — ENUMERATION (17 instances, 13 Safes)

| Safe | Module address | Instances note |
|---|---|---|
| C01 Tokemak | `0xcfbfac74c26f8647cbdb8c5caf80bb5b32e43134` | AllowanceModule (Lane 7 storage walk, MPT-proven, block 26618139) |
| C04 Zora (Base) | `0xaa46724893dedd72658219405185fb0fc91e091c` | AllowanceModule, Base deployment |
| C05 SafeDAO/GnosisDAO Joint | `0xcf66266b744a1b7db0c6a741eff20f9670ad586d` | a Safe proxy itself |
| C06 GnosisDAO | `0x0d70332ceb7f3c94b061cda48327891e3449a9e1` | EIP-1167 proxy → RealityModuleERC20 |
| C08 ENS Endowment | `0xa23bebfd3628d6dd7b0638c147db11d9b6fabd59` | EIP-1167 proxy → Roles v2 |
| C08 ENS Endowment | `0xcfbfac74c26f8647cbdb8c5caf80bb5b32e43134` | AllowanceModule |
| C10 CoW Solver Payouts | `0xadc87ecf8ff4009982893f17704394a15bbc25c4` | EIP-1167 proxy → Roles v1 |
| C10 CoW Solver Payouts | `0xca771eda0c70aa7d053ab1b25004559b918fe662` | = C17 CoW Main Safe itself |
| C17 CoW Main | `0xd2d2946402c60d1c97195fa22ead21812e1ff25d` | CoW claim module (unverified) |
| C18 1inch Treasury | `0xa62d2a75eb39c12e908e9f6bf50f189641692f2e` | EIP-1167 proxy → RealityModuleETH |
| C21 Balancer Foundation | `0x13c61a25db73e7a94a244bd2205adba8b4a60f4a` | EIP-1167 proxy → Roles v2 |
| C40 Optimism Foundation Upgrade | `0xa8447329e52f64aed2bfc9e7a2506f7d369f483a` | SaferSafes |
| C41 Optimism Security Council | `0x0454092516c9a4d636d3cafa1e82161376c8a748` | LivenessModule |
| C44 Yearn | `0xbe01dadf8c85277ab8db9ceaa1cb5a5f24426cc7` | sudoImplant |
| C44 Yearn | `0x991c8581df1bb51672e958a7fdcbe74288a1acac` | BORG failsafe/eject implant (inference) |
| C44 Yearn | `0xcfbfac74c26f8647cbdb8c5caf80bb5b32e43134` | AllowanceModule |
| C52 Arbitrum Security Council | `0x3fffbadaf827559da092217e474760e2b2c3cedd` | OZ TransparentUpgradeableProxy → UpgradeExecutor |

Evidence grade: RETAINED (Lane I MPT-verified walks; C5b resume; Lane 7 for C01).
Falsifier for the whole table: a fresh module walk at a new pin showing a different set.

---

## 3. THE FIVE NEVER-READ MINIMAL-PROXY IMPLEMENTATIONS (U-31) — NOW READ

Lane 2 (Test Wave 2) had resolved the five EIP-1167 shells to implementation *addresses
and codehashes* and recorded Sourcify match levels, but names and function surfaces were
explicitly NOT_CHECKED. This pass read them (Sourcify v2, `fields=abi,compilation`,
plus full verified source for the two families). **All five are Gnosis Zodiac modules.
None is a Safe-admin implant.**

| Proxy → Safe | Implementation | Identity (Sourcify) | Function surface (load-bearing entries) |
|---|---|---|---|
| P1 `0x0d70332c…a9e1` → C06 GnosisDAO | `0x6f628f0c3a3ff75c39cf310901f10d79692ed889` (21,702 B) | **RealityModuleERC20** — exact_match, matchId 2010106 | `addProposal`, `executeProposal`, `executeProposalWithIndex`, `markProposalAsInvalid…`, oracle/bond config setters, `setGuard`*, `setAvatar`, `setTarget` |
| P2 `0x13c61a25…0f4a` → C21 Balancer | `0x9646fdad06d3e24444381f44362a3b0eb343d337` (24,401 B) | **Roles** (Zodiac Roles v2) — match, matchId 2510062 | `execTransactionWithRole`, `execTransactionWithRoleReturnData`, `allowTarget/allowFunction/scopeFunction…`, `assignRoles`, `setAllowance`, `enableModule`*, `disableModule`* |
| P3 `0xa23bebfd…bd59` → C08 ENS | `0xf2964ce6161ce0e75964fe7927ce114cb0b283d5` (24,409 B) | **Roles** (Zodiac Roles v2) — match, matchId 56512424 | same v2 surface as P2 |
| P4 `0xa62d2a75…2f2e` → C18 1inch | `0x72d453a685c27580acdfcf495830eb16b7e165f8` (21,684 B) | **RealityModuleETH** — exact_match, matchId 2012794 | same Reality surface as P1 |
| P5 `0xadc87ecf…25c4` → C10 CoW | `0xd8dfc1d938d7d163c5231688341e9635e9011889` (24,330 B) | **Roles** (Zodiac Roles v1) — match, matchId 1649454 | `execTransactionWithRole…`, `allowTarget/scopeTarget/scopeFunction…`, `assignRoles`, `enableModule`*, `disableModule`*, `setGuard`*, `setMultisend` |

\* **Critical semantics check (verified from source, this pass):** in both Zodiac
families, `setGuard` / `enableModule` / `disableModule` operate on the **module's own**
guard variable / its **own** sub-module list (`guard = _guard;` / its own `modules[]`
mapping, `onlyOwner`), NOT on the avatar Safe. Fresh pinned `eth_call`s (block 26618996)
confirm `avatar() == target() == owner() ==` the enabling Safe for all five proxies —
so those internal admin functions can only be exercised *by the Safe itself*. They are
**not** a direct Safe-admin path. What *is* a path is each family's generic exec entry
(see §4): Reality's `executeProposal` (oracle-gated) and Roles'
`execTransactionWithRole` (role-scoped) both execute arbitrary `to/value/data` through
`avatar.execTransactionFromModule`.

Evidence grade: Sourcify match/exact_match + verified-source read (this pass).
Falsifier: a Sourcify record change, or source showing the exec entries route anywhere
other than the avatar's `execTransactionFromModule`.

---

## 4. CAPABILITY TABLE — ALL 15 DISTINCT MODULES

**Test applied per module (stated once, used throughout):** a module is
*guard-replacement-capable* only if (a) its own code contains a designed call path to the
Safe's `GuardManager.setGuard` (named function whose body calls
`Safe.execTransactionFromModule(Safe, 0, setGuard…)`, or the `setGuard` selector bytes
present in a body that targets the Safe), or (b) it has a **generic exec path** —
a function that executes caller/proposal/role-supplied `to/value/data` via the Safe's
`execTransactionFromModule`, with `to = the Safe itself, data = setGuard/enableModule`
being encodable inputs. Module-internal `setGuard`/`enableModule` (Zodiac Guardable /
Modifier bases, acting on the module itself) do **not** pass this test and are marked as
such. *Module-install-capable* is the same test with `enableModule/disableModule` on the
Safe. *Fund-moving* means the module can cause the Safe to transfer value/tokens out
(generic, allowance-capped, or purpose-built), not merely hold a surface.

| # | Module | On | Identity / grade | (i) Move funds | (ii) Install/remove modules on Safe | (iii) Replace Safe's guard | (iv) Allowance / read-only only | Gate on the path |
|---|---|---|---|---|---|---|---|---|
| 1 | `0xcfbfac74…e43134` | C01, C08, C44 | AllowanceModule — Sourcify exact_match | **YES — capped**: `executeAllowanceTransfer` builds token transfers within per-delegate allowances | No | No (no setGuard/enableModule bytes or path; transfer data is constructed internally, token-only) | Allowance-limited **by design** | Named delegates + allowance caps + reset period |
| 2 | `0xaa467248…e091c` (Base) | C04 | AllowanceModule — Sourcify exact_match (chain 8453) | **YES — capped**, as #1 | No | No | Allowance-limited by design | Same as #1 |
| 3 | `0xbe01dadf…426cc7` | C44 | sudoImplant — Sourcify exact_match; source read this pass | No generic fund path (admin calls only) | **YES — direct**: body calls `BORG_SAFE.execTransactionFromModule(BORG_SAFE,0,enableModule/disableModule…)` | **YES — direct**: same path with `GuardManager.setGuard.selector` (source lines verified) | No | Module's own `onlyOwner` + BORG condition check (`checkConditions`) |
| 4 | `0x991c8581…8a1acac` | C44 | BORG failsafe/eject implant — INFERENCE (no Sourcify; fresh byte-scan pin 26618993 + C5b OpenChain names) | No direct fund path | No — **`setGuard` and `enableModule` selector bytes are ABSENT from its bytecode** (fresh scan) | **Indirect only**: owner-rewrite (below) yields owner control, from which guard change follows in a second step | No | Implant's own role/condition surface (C5b) |
| 4b | — same module, owner axis | C44 | as above | — | **Owner-set rewrite — YES**: `addOwnerWithThreshold`, `removeOwner`, `swapOwner`, `changeThreshold` selector bytes present + `execTransactionFromModule` call path to the Safe | (via owner takeover, see above) | — | as above |
| 5 | `0x04540925…c8a748` | C41 | LivenessModule (OP Stack) — Sourcify match; source read this pass | No | No | No — ABI has no setGuard/enableModule; source confirms | No — **owner-removal only**: `removeOwners` strips owners who missed the liveness interval, down toward the fallback owner | Liveness interval expiry + `canRemove` checks |
| 6 | `0xa8447329…f483a` | C40 | **SaferSafes** (OP Stack; LivenessModule2 + TimelockGuard) — Sourcify match; source read this pass | No direct fund path | No | **YES — direct, designed**: `changeOwnershipToFallback` ends with `_safe.execTransactionFromModule(to: _safe, data: GuardManager.setGuard(address(0)))` — source comment: *"this will remove whichever guard is currently set on the Safe, even if it is not the SaferSafes guard. This is intentional."* Also removes all owners and swaps in the fallback owner in the same flow | No | Anyone may trigger, but only after a challenge is opened and the full response/challenge period expires unanswered; requires a stored liveness config for the Safe (arming NOT_CHECKED, §1.2). C40 itself has **no guard set** in the census, so today's effect on C40 would be owner replacement, not guard removal |
| 7 | `0x6f628f0c…ed889` (impl of C06 proxy) | C06 | RealityModuleERC20 — Sourcify exact_match; source read | **YES — generic**: `executeProposal…` executes proposal transactions via avatar | **Via generic exec (b)**: proposal tx with `to=avatar, data=enableModule…` is encodable | **Via generic exec (b)**: same, with setGuard data. Its own `setGuard` is module-internal and does NOT count | No | Realitio oracle: proposal question must be answered affirmatively and finalised; tx hashes committed in the question |
| 8 | `0x72d453a6…65f8` (impl of C18 proxy) | C18 | RealityModuleETH — Sourcify exact_match | **YES — generic**, as #7 | **Via generic exec (b)** | **Via generic exec (b)** | No | Same oracle gate as #7 |
| 9 | `0x9646fdad…d337` (impl of C21 proxy) | C21 | Roles v2 — Sourcify match; source read | **YES — role-scoped**: `execTransactionWithRole` via avatar | **Via generic exec (b), scope-dependent**: only if a role scopes the avatar as target with that function — **live scoping NOT read (§1.1)**. Its own `enableModule/disableModule` are module-internal (its own sub-module list; it holds 2 sub-modules, fresh read) and do NOT count | Same scope-dependent status as (ii) | No — role-scoped, not allowance-only | Role membership + per-role target/function scoping set by the Safe |
| 10 | `0xf2964ce6…83d5` (impl of C08 proxy) | C08 | Roles v2 — Sourcify match | **YES — role-scoped**, as #9 | Scope-dependent, as #9 (holds 2 sub-modules, fresh read) | Scope-dependent, as #9 | No | Same as #9 |
| 11 | `0xd8dfc1d9…889` (impl of C10 proxy) | C10 | Roles v1 — Sourcify match; source read | **YES — role-scoped** | Scope-dependent, as #9 (v1: `allowTarget/scopeTarget`; holds 3 sub-modules, fresh read). Its `setGuard` is module-internal (Guardable) and does NOT count | Scope-dependent, as #9 | No | Same as #9 |
| 12 | `0xca771eda…e662` | C10 | **C17 CoW Main Safe itself** (GnosisSafeProxy → v1.3.0 singleton `0xd9db270c…`, slot-0 fresh read) — RETAINED + fresh | **YES — full**: C17's `execTransaction` can call `C10.execTransactionFromModule(any to/value/data)` | **YES — via generic exec (b)**: that call can target C10 itself with enableModule data | **YES — via generic exec (b)**: same, setGuard data | No | C17's own owner threshold (5 owners read fresh; census: 3-of-5) |
| 13 | `0xcf66266b…586d` | C05 | An unnamed Safe proxy (GnosisSafeProxy → same v1.3.0 singleton; slot-0 + `getOwners` fresh reads: **2 owners**, addresses `0x849d5231…d039d`, `0x8cf60b28…bd1d1`; threshold NOT_CHECKED) | **YES — full**, as #12 | **YES — via generic exec (b)** | **YES — via generic exec (b)** | No | That Safe's own owner threshold |
| 14 | `0xd2d29464…25d` | C17 | CoW claim module — UNVERIFIED (no Sourcify); fresh dispatcher extraction, pin 26618986 | **Purpose-built only**: surface = `addClaim`, `claimCow`, `claimAllCow`, `claimableCow`, `stopClaim`, `allocation`, `cow()`, `vcow()`, `controller()`; body contains `execTransactionFromModule` + token `transfer` selectors — it moves COW allocations per stored allocations | No — admin selector bytes absent from code (fresh scan) | No — `setGuard` bytes absent | Effectively purpose-limited | Allocation table + controller |
| 15 | `0x3fffbada…cedd` → impl `0x3d745b88…7932` | C52 | **Arbitrum L1 UpgradeExecutor** behind an OZ TransparentUpgradeableProxy — Sourcify match for the proxy shell; impl NOT verified; identity from Arbitrum AIP/docs naming both addresses exactly; EIP-1967 slots fresh-read at pin 26618986 (impl `0x3d745b88…`, admin `0x5613af04…0678`) | **Not from the Safe**: impl surface = AccessControl (`grantRole/revokeRole`, `ADMIN_ROLE`, `EXECUTOR_ROLE`) + `execute(address,bytes)` / `executeCall(address,bytes)` which execute **as the executor contract itself**; **no `execTransactionFromModule` selector bytes in impl or proxy** — it never calls into its Safe | No | No | No | EXECUTOR_ROLE holders (the Safe is the role-holder that *calls it*, not the other way round) |

---

## 5. HEADLINE COUNTS (of the 54-Safe universe)

**Guard-replacement / module-install ("watcher-rewritable"), by strength of path:**

- **Strict — a designed, named Safe-admin path in module code: 2 Safes.**
  C44 (sudoImplant: setGuard + enableModule + disableModule on the Safe) and
  C40 (SaferSafes: setGuard(0) + full owner replacement, challenge-gated).
  Module-install specifically: **1 Safe** (C44 only).
- **Owner-set rewritable by design (guard follows in a second step): +2 Safes** —
  C44's BORG sibling (already counted) and C41 (LivenessModule owner-removal).
  Running unique total: **C40, C41, C44 = 3 Safes**.
- **Generic exec path gated by a non-Safe authorization (oracle answer / role scope):
  +5 Safes** — C06, C18 (Reality), C08, C10, C21 (Roles; C08/C10 not previously counted).
  Running unique total: **8 Safes**.
- **Safe-as-module generic exec (gated by the module-Safe's own owners): +1 new Safe** —
  C05 (C10 already counted). 
- **GENERALIZED TOTAL: 9 of 54 Safes** — **C05, C06, C08, C10, C18, C21, C40, C41, C44** —
  carry a module set that includes a module-install-capable, guard-replacement-capable,
  or owner-rewritable module under the test in §4. (Tier composition above; the strict
  designed-path subset is 2.)

**Fund-moving-capable module set: 10 of 54 Safes** — C01, C04, C08, C44
(AllowanceModule, capped), C06, C18 (Reality, generic), C08, C10, C21 (Roles,
role-scoped), C05, C10 (Safe-as-module, full), C17 (claim-purpose COW movement).
Unique: **C01, C04, C05, C06, C08, C10, C17, C18, C21, C44 = 10**. Excluding C17's
inbound/purpose-bound claim movement, outbound-capable = **9**.

**Not capable on either axis (module-carrying but neither):** C52 only — its
UpgradeExecutor module never calls into the Safe. Plus C17 counted only on the
fund axis, C40/C41 only on the rewritable axis.

Evidence grade for counts: RETAINED module sets × Sourcify-verified surfaces (10 of 15
modules) / verified-source reads (5 contracts) / fresh byte-scans (2 unverified modules)
/ primary-source AIP identity (1). Falsifier: any module above re-read at a new pin with
a different surface, or the Roles live-scoping read (§1.1) showing no avatar-scoped role
— which would drop C08/C10/C21 from the *live* generalized count (not the capability
count) and cut the generalized total to 6.

---

## 6. CANDIDATE DISCOVERIES (contradicting / extending the current record, which names
## exactly ONE sudoImplant in ONE Safe as the deep module finding)

**D-B1 — A second designed guard-removal path exists, in a second Safe: C40's SaferSafes.**
The current record's guard-replacement story is Yearn-only. OP Stack's SaferSafes,
enabled as a module on C40 (Optimism Foundation Upgrade Safe), contains a designed
`changeOwnershipToFallback` flow whose final step is an explicit
`GuardManager.setGuard(address(0))` call through the module path, with source text
stating it removes *whichever* guard is set, intentionally — preceded by removing every
owner and installing a fallback owner. Strict guard-replacement-capable Safes: **1 → 2**.
Evidence grade: **Sourcify match + verified source read (this pass)**.
Falsifier: show the deployed codehash (`0x2c3af2a5…`, retained) does not match the
Sourcify-verified SaferSafes runtime, or that the function is unreachable because no
liveness config can ever be stored for C40 (arming itself is NOT_CHECKED, §1.2 — the
*capability* claim survives even if unarmed; an "armed" claim would not).

**D-B2 — U-31 closed with a twist: the five unread proxy implementations are all Zodiac,
and three are Roles modules with a generic role-scoped exec path.**
GnosisDAO (C06) and 1inch (C18) run RealityModules (oracle-gated generic execution);
Balancer (C21), ENS (C08) and CoW (C10) run Roles modules. The generalized
watcher-rewritable population is **9 of 54**, not the 1 Safe (C44) the record's depth
story implies — although only C44 and C40 hold *designed* Safe-admin paths, and the
Roles guard path is scope-dependent and unverified live (§1.1).
Evidence grade: **Sourcify match/exact_match + verified source + fresh pinned
avatar/owner reads**.
Falsifier: the Roles scoping read (§1.1) — if no role in any of the three instances can
target the avatar, D-B2's Roles leg drops to fund-moving-only and the generalized total
falls to 6; the Reality leg stands independently on verified source.

**D-B3 — C44's BORG sibling does NOT share sudoImplant's deepest powers.**
A natural extension of the registry's S-8 inference ("same family, full owner-admin
surface") would be that it too can setGuard/enableModule. A fresh bytecode byte-scan
(pin 26618993) finds **both selector byte-strings absent** from its 15,811 B, while
owner-admin selectors (`addOwnerWithThreshold`, `removeOwner`, `swapOwner`,
`changeThreshold`) and the `execTransactionFromModule` call selector are present.
Its rewritability is owner-axis only. This *narrows* S-8's sibling inference.
Evidence grade: **fresh live read (bytecode scan)**.
Falsifier: produce the selector bytes in its runtime code at any pin, or a source
verification showing an indirect setGuard call encoded without the literal selector
(e.g. via a computed selector — no evidence of that pattern was seen).

**D-B4 — C52's "module" is Arbitrum's L1 UpgradeExecutor, it sits behind an upgradeable
proxy, and it is inert toward its own Safe.**
Previously just an unidentified 2,593 B entry. It is an OZ TransparentUpgradeableProxy
(Sourcify match) whose EIP-1967 implementation (fresh read, pin 26618986) is
`0x3d745b8815f9be5bf053858165f8ab1f58c77932` — the UpgradeExecutor the Arbitrum AIP
("Update the Upgrade Executors") names for the Ethereum L1 proxy at exactly this
address, admin `0x5613af0474eb9c528a34701a5b1662e3c8fa0678`. Its code contains **no**
`execTransactionFromModule` path into the Security Council Safe: it executes upgrades
as itself, role-gated. It is the one module-carrying Safe whose module gives no
Safe-side execution or admin capability — and the only census module whose *code can
be upgraded by its admin* without the Safe's involvement.
Evidence grade: **fresh live read (slots + code scan) + primary-source AIP/docs
identity (claim-grade for the name, live-read for the mechanics)**.
Falsifier: an `execTransactionFromModule` call trace from the proxy address to the
C52 Safe, or a different implementation in the slot at a re-read pin.

**D-B5 — The AllowanceModule is wider than S-4's count, by address family.**
S-4 counts the AllowanceModule on 3 Safes by the canonical address `0xcfbfac74…`.
C04 (Zora, Base) enables a **second deployment** of the same verified contract,
`0xaa467248…e091c` (Sourcify exact_match on chain 8453) — so allowance-capped
fund movement exists on **4 Safes** (C01, C04, C08, C44), at 2 addresses / 2 codehashes.
Evidence grade: **Sourcify exact_match + retained module walk**.
Falsifier: a Base-chain walk of C04 at a new pin showing the module disabled, or a
Sourcify record change for the Base deployment.

**D-B6 — Two Safes sit on other Safes' module paths, both with full generic exec.**
Registry S-7 already records C17-as-module on C10 and byte-identical code on C05.
This pass adds the capability consequence and a fresh datum for C05: C05's module-Safe
(`0xcf66266b…`) has **2 owners** (fresh `getOwners` read) on the v1.3.0 singleton —
whoever controls that small Safe controls a full generic exec path out of C05,
including module-install and guard-replacement calls aimed back at C05.
Evidence grade: **RETAINED (S-7) + fresh live read (slot-0, owners)**.
Falsifier: a fresh walk showing either module disabled, or C05's module-Safe proven to
be a non-Safe contract (its slot-0 singleton + `getOwners` response say otherwise).

---

## 7. METHOD / RAW EVIDENCE (this pass)

- Retained: `wave4-fusion-2026-12-12/lane-i-results.json`,
  `proving-plane-2026-12-12/c5-b8-resume-results.json` + `c5-depth2.md`,
  `test-wave2-2026-12-12/lane2-proxy-shells.md` + `lane7-tokemak-storage.md`,
  `syzygy-census-2026-12-12/graph.json`, `singularity-repository/REGISTRY.md`.
- Fresh (dRPC only, paced, zero 429s): Sourcify v2 records for 16 (chain,address)
  pairs; verified sources for RealityModuleERC20, Roles v1, Roles v2, SaferSafes,
  sudoImplant, LivenessModule; EIP-1967 slot + code reads for the C52 proxy at pin
  26618986; bytecode selector scans at pin 26618993; slot-0 + `getOwners` for both
  Safe-shaped modules at latest; `avatar()/target()/owner()` for all five Zodiac
  proxies at pin 26618996. Scratch scripts/outputs in `/tmp/laneB/` (ephemeral).
- No sends, no deploys, no spend. SETTLE_LIVE = 0 throughout.
