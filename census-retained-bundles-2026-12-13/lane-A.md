# LANE A — THE ACTOR LAYER, MEASURED (deep discovery pass, Dec 12, 2026)

Read-only, $0 spend, zero external sends. SETTLE_LIVE = 0 throughout.
Pins for all fresh reads in this lane: **chain 1 block 26,618,977**, **chain 8453 (Base) block 69,730,900** (dRPC, `eth_blockNumber`, recorded before any read). All fresh calls in batches of ≤3, raw request/response logged in `work/laneA-getcode-raw.jsonl`, `work/laneA-probe-raw.jsonl`, `work/laneA-recurse-raw.jsonl`, `work/laneA-final-raw.jsonl`. Retained owner sets: EXP-2 signer sets (`asymmetric-leverage-2026-12-12/exp2_results.json`, 54/54 FULL, per-Safe pinned blocks 26,617,616–26,617,6xx / Base 69,648,9xx, storage-proof-verified, walk == getOwners).

**Resolution rule (stated once, applied uniformly).** A signer account is *terminal* if it is (a) an EOA (no code at the pin), (b) an EIP-7702 delegated EOA (exactly 23 bytes of code, `0xef0100` + delegate address — the key still signs, so it counts as one terminal key, flagged), or (c) a contract that does not answer Safe `getOwners()` (terminal contract, counted separately, never as a key). A 171-byte Safe proxy that answers `getOwners()`/`getThreshold()` is recursed. **Effective threshold** of a Safe = the minimum number of terminal signers that must cooperate: for each owner, its branch cost is 1 if terminal, or the nested Safe's own effective threshold if it is a Safe; the Safe's effective threshold is the sum of the *threshold-many smallest* branch costs. Terminal signer set = the union of all terminal accounts reachable at any depth.

## Failures / gaps first

1. **First fresh-read attempt failed at the pin call** — Python `urllib` to `eth.drpc.org` was dropped (`RemoteDisconnected`, no response). Recovered by switching transport to `curl` (same endpoints, same batching); all numbers below come from the curl run. Grade: live read (transport failure itself is a live observation). Falsifier: re-run the urllib script — if it succeeds, the block was transient, not a UA signature block.
2. **C31 is not in this lane's universe.** EXP-2 marks C31 PARTIAL (non-Safe, empty code read); the census root already classes it CERT_NON_SAFE. Universe = 54 Safes exactly as tasked. No number below includes C31.
3. **Retained-data inconsistency (not resolved, flagged):** C28's retained name says "Gitcoin CSDO multisig (4-of-6)", but the EXP-2 storage-proof-verified walk measured **2-of-4** at its pin. The name is a label; the walk is proof-verified. All C28 numbers below use 2-of-4. Grade: retained-bundle recompute. Falsifier: a pinned `getThreshold()`/`getOwners()` re-read of C28 showing 4-of-6.
4. **Terminal-contract naming is partial.** Both terminal contracts (below) revert on `getOwners()`; Sourcify shows an exact runtime match for `0x0bcc3da6…` (matchId 43143990) but the contract name was not retrievable through the cheap metadata route in this pass. Both are therefore reported by size + codehash only, labeled as such — no name is claimed.
5. **No owner set was missing.** Retained EXP-2 covered 54/54 Safes, so fresh reads were spent only on code presence and nested-Safe walks (329 chain-scoped owner pairs + 13 non-census nested Safes + 1 depth-2 Safe). Zero 429s in this lane's fresh reads.

## 1. Full owner-graph recursion

Face-value census: 352 owner slots, 307 unique addresses, only **3** nested-Safe-as-owner edges were known (C11←C17; C25←C40, C25←C41). Measured at the pins, the true picture is much deeper:

- **23 of 329 chain-scoped owner pairs carry code** (live read): 15 are 171-byte Safe proxies, 6 are EIP-7702 delegated EOAs (23-byte code), 2 are large non-Safe contracts.
- **13 non-census Safes** sit inside census Safes as owners, plus **1 depth-2 Safe** (`0x88861444…`, 2-of-3, an owner of non-census Safe `0x9139b8b3…`, which is itself an owner of C05). Total Safe nodes in the resolved graph: **67** (54 census + 13 nested).
- Only **11 of 54** census Safes have any non-EOA direct owner; **43 of 54** resolve trivially (all direct owners are plain EOAs).

Per-Safe resolution (face → effective threshold / terminal EOAs / terminal contracts):

| ID | Safe | Face | Eff. thr. | Term. EOAs | Term. contracts |
|---|---|---|---|---|---|
| C01 | Tokemak Treasury | 6/11 | 6 | 11 | 0 |
| C02 | Aerodrome Public Goods Fund | 3/5 | 3 | 5 | 0 |
| C03 | Aerodrome Foundation | 4/7 | 4 | 7 | 0 |
| C04 | Zora | 2/5 | 2 | 5 | 0 |
| C05 | SafeDAO & GnosisDAO Joint Treasury | 2/2 | **5** | **14** | 0 |
| C06 | GnosisDAO | 3/5 | 3 | 5 | 0 |
| C07 | Lido Labs Foundation (BORG) | 5/9 | 5 | 9 | 0 |
| C08 | ENS Endowment | 1/1 | 1 | **0** | **1** |
| C09 | ENS Meta-Gov | 2/4 | 2 | 3 | **1** |
| C10 | CoW DAO Solver Payouts | 4/12 | 4 | 12 | 0 |
| C11 | CoW DAO USDC Safe | 1/1 | **3** | **5** | 0 |
| C12 | Aave Governance Guardian | 5/9 | 5 | **17** | 0 |
| C13 | Uniswap Council primary | 3/5 | 3 | 5 | 0 |
| C14 | Olympus DAO (Base) | 2/4 | 2 | 4 | 0 |
| C15 | Aave Protocol Guardian (Base) | 4/7 | 4 | **15** | 0 |
| C16 | Lido Automation Owner (Base) | 3/5 | 3 | 5 | 0 |
| C17 | CoW DAO Main Safe | 3/5 | 3 | 5 | 0 |
| C18 | 1inch Network DAO Treasury | 7/12 | 7 | **15** | 0 |
| C19 | 1inch DAO Operations Fund | 3/4 | 3 | 5 | 0 |
| C20 | Balancer DAO Multisig | 6/11 | 6 | 11 | 0 |
| C21 | Balancer Managed/Foundation Treasury | 5/7 | 5 | 7 | 0 |
| C22 | Synthetix Treasury Council | 3/3 | 3 | 3 | 0 |
| C23 | dYdX Operations Trust | 2/3 | 2 | 3 | 0 |
| C24 | dYdX Operations Services | 2/3 | 2 | 3 | 0 |
| C25 | Optimism L1 ProxyAdmin Owner | 2/2 | **15** | **20** | 0 |
| C26 | Olympus DAO Multisig (Mainnet) | 4/8 | 4 | 8 | 0 |
| C27 | Olympus Emergency (Ethereum) | 2/10 | 2 | 10 | 0 |
| C28 | Gitcoin CSDO | 2/4 (measured; name says 4-of-6) | 2 | 4 | 0 |
| C29 | Gitcoin FDD Workstream | 4/7 | 4 | 7 | 0 |
| C30 | Balancer DAO Multisig (Base) | 6/11 | 6 | 11 | 0 |
| C32 | Beefy Finance dev (Base) | 3/6 | 3 | 6 | 0 |
| C33 | Olympus Emergency (Base) | 2/7 | 2 | 7 | 0 |
| C34 | Steakhouse — Morpho vault owner | 5/9 | 5 | 9 | 0 |
| C35 | Steakhouse — Morpho vault curator | 3/8 | 3 | 8 | 0 |
| C36 | Sentora — Morpho vault owner | 1/1 | 1 | 1 | 0 |
| C37 | Sentora — Morpho vault curator | 1/1 | 1 | 1 | 0 |
| C38 | Gauntlet — Morpho vault owner | 4/7 | 4 | 7 | 0 |
| C39 | karpatkey Endowment Manager | 2/6 | 2 | 6 | 0 |
| C40 | Optimism Foundation Upgrade Safe | 5/7 | 5 | 7 | 0 |
| C41 | Optimism Security Council | 10/13 | 10 | 13 | 0 |
| C42 | Curve Emergency DAO (original) | 5/9 | 5 | 9 | 0 |
| C43 | Curve Emergency DAO (all-chains, Eth) | 5/9 | 5 | 9 | 0 |
| C44 | Yearn — yChad | 6/9 | 6 | 9 | 0 |
| C45 | Convex Finance | 3/5 | 3 | 5 | 0 |
| C46 | EigenLayer Protocol Council | 3/5 | 3 | 5 | 0 |
| C47 | EigenLayer Operations | 3/6 | 3 | 6 | 0 |
| C48 | EigenLayer Community | 9/13 | 9 | 13 | 0 |
| C49 | EigenLayer Pauser | 1/7 | 1 | **14** | 0 |
| C50 | Hop Community | 3/5 | 3 | 5 | 0 |
| C51 | Uniswap Accountability Committee | 3/5 | 3 | 5 | 0 |
| C52 | Arbitrum Security Council | 9/12 | 9 | 12 | 0 |
| C53 | Rocket Pool Security Council | 2/3 | 2 | 3 | 0 |
| C54 | Rocket Pool Incentive Mgmt Committee | 4/7 | 4 | 7 | 0 |
| C55 | Morpho DAO Governance | 6/10 | 6 | **11** | 0 |

The 13 non-census nested Safes (live read, pinned): `0x7c2a1187…` 1-of-2 (owner of C19); `0x7f68e9c1…` 1-of-1 (owner of C48); `0x849d5231…` 3-of-6 (owner of C05); `0x9139b8b3…` 2-of-6 (owner of C05); `0x88861444…` 2-of-3 (depth-2, owner of `0x9139b8b3…`); `0x985f3290…` 2-of-5 (owner of C12); `0xad0e1b38…` 1-of-2 (owner of C55); `0xb291232f…` 2-of-5 (owner of C12 on chain 1 and of C15 on Base — same address, same 5 owners on both chains); `0xebdf89dd…` 2-of-4 (owner of C18); `0xfd636e8e…` 2-of-8 (owner of C49); `0x4ab2bed1…` 1-of-3 (Base, owner of C15); `0xa2dcdd6e…` 1-of-3 (Base, owner of C15); plus the census-on-census edges already in the 54: C17 (owner of C11) and C40 `0x847b5c17…` + C41 `0xc2819dc7…` (the two owners of C25).

## 2. Effective threshold distribution

Face threshold-1 population was exactly 5 (C08, C11, C36, C37, C49 — registry S-5/S-6/S-11 face reading confirmed). After resolution:

| Effective threshold | Count | Safes |
|---|---|---|
| 1 | **4** | C08*, C36, C37, C49 |
| 2 | 10 | C04, C09, C14, C23, C24, C27, C28, C33, C39, C53 |
| 3 | 15 | C02, C06, C11*, C13, C16, C17, C19, C22, C32, C35, C45, C46, C47, C50, C51 |
| 4 | 7 | C03, C10, C15, C26, C29, C38, C54 |
| 5 | 8 | C05*, C07, C12, C21, C40, C42, C43, C44 |
| 6 | 5 | C01, C20, C30, C55 |
| 7 | 1 | C18 |
| 9 | 2 | C48, C52 |
| 10 | 1 | C41 |
| 15 | 1 | C25* |

(* = moved by resolution.) Only three Safes change effective threshold: **C11: 1 → 3** (its sole owner is C17, a 3-of-5), **C05: 2 → 5** (both owners are Safes), **C25: 2 → 15** (needs 5-of-7 from C40 **and** 10-of-13 from C41). C08 stays at effective 1 but the single signer is a contract, not a key (see §4). C49 stays at effective 1 — it has plain-EOA owners, so one bare key still suffices despite a nested Safe also sitting in its owner set and its terminal set swelling to 14. **No Safe in the universe resolves to fewer keys than its face value** — nesting only ever added keys, never removed them. Null result, stated plainly: there is no "looks like n-of-m, is really 1 key" Safe in this universe under the stated rule.

## 3. Cross-Safe key reuse (terminal layer)

Face level (retained): 39 addresses appear as direct owners of ≥2 Safes. **Terminal level (live-read resolution): 47 chain-scoped terminal EOAs appear in ≥2 Safes' resolved signer sets** — resolution *increases* measured reuse, because nested Safes pour their whole signer sets into every parent. Largest groups:

- **C25's resolution imports both Optimism councils wholesale:** 13 terminal EOAs shared C25↔C41 and 7 shared C25↔C40 (every owner of C40/C41 is automatically in C25's terminal set).
- **C11 ≡ C17 terminally:** all 5 of C17's owners are C11's entire terminal set (5 shared EOAs: `0x001dd59b…`, `0x04ce1ccf…`, `0x54b8b7dd…`, `0x5efd3e2e…`, `0xf10fe968…`).
- **C05 imports a Balancer key:** `0x9f7dfab2…` appears in C05's terminal set (via nested Safe `0x9139b8b3…`) and directly in C20 — a cross-family link invisible at face level.
- **C49 ↔ C55:** `0xd757d6a0…` is shared terminally (it sits inside C49's nested Safe `0xfd636e8e…` and inside C55's nested Safe `0xad0e1b38…`).
- Face-level clusters survive resolution unchanged where no nesting intervenes: Olympus `0x680ff9bd…` in 4 Safes (chain-1 instance: C26/C27; Base instance: C14/C33 — same address, two chains, counted as two chain-scoped keys), Curve trio `0xbd0a74e5…` + `0xaac0aa43…` in C42/C43/C45, Uniswap/Lido `0xb8dcad00…` in C07/C13/C51, Balancer C20/C30 sharing 11 owner addresses across chains (chain-scoped: not the same terminal entries, since the keys sign on different chains — the address-level reuse is 11, the chain-scoped terminal reuse is 0 for that pair).

Full 47-entry reuse table: `work/laneA-computed.json` (`reuse` object).

## 4. Terminal contract signers

Exactly **2 terminal contracts** exist in the whole resolved graph (live read, pinned; both revert on Safe `getOwners()`, so neither is a Safe):

| Contract | Parent Safe | Size | Codehash (keccak256 of runtime code) | Identity |
|---|---|---|---|---|
| `0x0bcc3da6ad796f59288c0961602675e88a2b406c` | **C08 ENS Endowment — its ONLY owner (1-of-1)** | 10,974 B | `0x8cc4f7b6e858765b5e7a86de0ddd527f92338814901e37c7215e5acc5f48071b` | Sourcify exact runtime match exists (matchId 43143990); name not retrieved — labeled by size + codehash only |
| `0xfe89cc7abb2c4183683ab71653c4cdc9b02d44b7` | C09 ENS Meta-Gov (1 of 4 owners; C09 is 2-of-4) | 11,395 B | `0x4b7fe03c5da56f3c231fa443b87672b229c084d6f91e31ab1e7cc9fd590c46f2` | Not identified — size + codehash only |

Plus the **delegated-EOA class** (terminal keys, not contracts-that-sign): 6 owner accounts carry the 23-byte EIP-7702 designator. All 5 mainnet instances (`0x0951ff08…` in C20, `0x393bc37e…` in C28, `0x3d0e3003…` in C13+C51, `0x521aacb4…` in C29, `0xc6f3aac2…` in C42+C43) delegate to the **same** delegate contract `0x63c0c19a282a1b52b07dd5a65b58948a07dae32b`; the Base instance (`0x509bbaf1…`, in C02+C03) delegates to `0x7702cb554e6bfb442cb743a7df23154544a7176c`.

## Candidate discoveries

**D-A1.** (a) The ENS Endowment Safe (C08), recorded everywhere as a 1-of-1, has **zero** terminal keys — its single owner is an 10,974-byte non-Safe contract, so whoever or whatever controls that contract controls the Endowment. (b) Evidence grade: **live read** (pinned eth_getCode + getOwners revert at block 26,618,977, on retained EXP-2 owner set). (c) Falsifier: a pinned read showing `0x0bcc3da6…` answering Safe `getOwners()`, or C08's owner set differing from the single retained address.

**D-A2.** (a) C25, the "2-of-2" Optimism L1 ProxyAdmin owner, is really the **hardest Safe in the universe to move: 15 terminal keys minimum** (5 from C40 plus 10 from C41), across a 20-key terminal set. (b) Evidence grade: **retained-bundle recompute + live read** (face sets retained/EXP-2; branch thresholds live-verified in the nested walk). (c) Falsifier: a pinned `getThreshold()` on C40 or C41 returning less than 5 or 10 respectively.

**D-A3.** (a) C11, a face-value 1-of-1, is really a **3-of-5**: its only owner is C17, so the registry's threshold-1 population of 5 shrinks to **4 true 1-key Safes (C36, C37, C49) plus 1 one-contract Safe (C08)**. (b) Evidence grade: **retained-bundle recompute** (EXP-2 sets; C17's 3-of-5 is proof-verified there) with live-read confirmation that C17's address is a 171-byte Safe proxy at the pin. (c) Falsifier: a pinned read showing C11 with any owner other than C17, or C17's threshold ≠ 3.

**D-A4.** (a) C05, a face-value 2-of-2, is really a **5-of-14**: both of its owners are Safes (2-of-6 and 3-of-6), one of which itself contains a depth-2 Safe (2-of-3) — three layers of multisig hide behind a "2-of-2" label. (b) Evidence grade: **live read** (all three nested layers walked at the pin). (c) Falsifier: any layer's pinned `getOwners()`/`getThreshold()` differing from 2-of-6 / 3-of-6 / 2-of-3.

**D-A5.** (a) Resolution **raises** cross-Safe key reuse from 39 shared face addresses to **47 shared terminal EOAs**, and creates links face analysis cannot see — e.g. a Balancer DAO key (`0x9f7dfab2…`) sits inside SafeDAO/GnosisDAO's joint treasury (C05) two layers down. (b) Evidence grade: **retained-bundle recompute + live read**. (c) Falsifier: recompute the union in `work/laneA-computed.json` from the retained sets and the pinned nested walks and get a different count.

**D-A6.** (a) Five mainnet owner keys across four unrelated DAOs (Balancer, Gitcoin, Uniswap ×2 Safes, Curve ×2 Safes) have all delegated their accounts under EIP-7702 to **one and the same delegate contract** (`0x63c0c19a…`) — a shared code dependency in the signer layer that no face-value owner list shows. (b) Evidence grade: **live read** (23-byte codes read at the pin; delegate address is bytes 4–23 of the code). (c) Falsifier: a pinned `eth_getCode` on any of the five showing a different delegate or no delegation.

**D-A7 (null result).** (a) No Safe in the universe is weaker than it looks: nesting never reduced any Safe's effective threshold below its face value, and no two Safes collapse to the same single terminal key. (b) Evidence grade: **retained-bundle recompute + live read** (full 67-node resolution). (c) Falsifier: exhibit any Safe whose minimum terminal-signer count under the stated rule is below its face threshold.

Artifacts: `work/laneA-getcode.json` (329 pinned code reads), `work/laneA-contracts.json` (23 contract probes with codehashes), `work/laneA-nodes.json` (67-node resolved graph), `work/laneA-computed.json` (per-Safe rows + full reuse table), raw logs alongside.
