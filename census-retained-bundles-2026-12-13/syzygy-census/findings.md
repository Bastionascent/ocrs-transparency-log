# SYZYGY CENSUS — Relations of Relations Across the 54-Safe Census Universe

Date: 2026-12-12 · Offline-first computation over retained data + one bounded fresh read (15 module `eth_getCode` calls). No sends, no deploys, no spend. SETTLE_LIVE = 0 throughout.
Data: `graph.json` in this folder (full edge sets, components, singularity table).

## Evidence grades (every number below carries one)

| Data | Grade | Source |
|---|---|---|
| Owner sets (54/54 Safes, 352 owner slots, 307 unique addresses) | RETAINED computation | Wave 2 EXP-2 signer sets (`exp2_results.json`, all 54 eligible FULL) |
| Module sets (53/54 walked) | RETAINED computation | Wave 4 Lane I (29) + Proving Plane C5b resume (24) |
| Guards, mastercopies, versions | RETAINED computation | Census pack + Lane I fresh fields |
| Module codehashes (15 distinct module contracts) | FRESH READ | `eth_getCode` via dRPC (eth + base), 2026-12-12, paced, **zero 429s**; codehash = keccak256 of runtime code |
| Fallback handlers | **NOT RETAINED** | No census/Lane I/C5b artifact captured the fallback-handler slot. R4's fallback half is UNCOMPUTABLE from retained data — stated as a gap, never as zero. |
| C01 Tokemak modules | NOT_CHECKED | Known method gap (per-target `eth_call` revert). C01 **is** included in owner relations (EXP-2 covers it, 11 owners); its module edges are absent-by-gap, never absent-by-proof. |

## The graph, per relation

| Relation | Edges | Non-trivial components | Largest cluster |
|---|---|---|---|
| R1 shared owner | 17 | 7 | 4 — the Olympus family (C14, C26, C27, C33) |
| R2 shared module (address) | 1 | 1 | 2 — C08 ENS Endowment ↔ C44 Yearn (AllowanceModule) |
| R3 shared module (codehash) | 2 | 2 | 2 — C08↔C44 (same contract) and **C05↔C10 (same code, different deployments)** |
| R4 shared guard | 0 | 0 | — only two Safes carry guards at all (C41, C44), at **different** addresses; no guard is shared |
| R4 fallback handler | — | — | UNCOMPUTABLE (not retained) |
| R5 shared mastercopy | 619 | 5 | **34 Safes on one singleton** |
| R5 shared version label | 906 | 2 | 42 Safes on v1.3.0 |
| Union (R1∪R2∪R3∪R4 only — actor/config layer) | 19 | 9 | 4 (Olympus) |
| Union (all incl. R5) | 913 | 1 | 54 — everything connects through shared code, which is exactly the finding |

## Q1 — Does the sudoImplant appear anywhere else?

**No — by address and by codehash, the sudoImplant is unique to Yearn (C44) in this universe.**
- Address `0xbe01dadf…426cc7`: enabled on C44 only (RETAINED).
- Codehash `0x257eae51897e364f047a433b26687e183137007c95bfc67cbae5642941d1ad47` (FRESH READ, 7,620 B): matches no other module contract in the universe. Its BORG sibling on the same Safe (C44 module 2, `0x991c8581…8a1acac`) has a *different* codehash (`0x0f2e10c4…`) — same family by selectors (C5b, INFERENCE), not same code.
- The pattern's blast radius today is exactly one Safe. The exposure is concentrated, not contagious — but it is also the deepest single-Safe finding in the census (a module that can `setGuard`/`enableModule` on the Safe it serves).

## Q2 — The single largest hidden dependency

**By the brief's definition (Safes whose verdict depends on the node), the singularity is code, not an actor:**

1. **Mastercopy `0xd9db270c1b5e3bd161e8c8503c55ceabee709552` (Safe singleton v1.3.0) — singularity score 34.** Thirty-four of the 54 Safes execute this one contract's code. By version family it is worse: **42 of 54 run v1.3.0** (the 34 above plus 8 on Base's canonical v1.3.0 singleton `0xfb1bffc9…`). The whole universe runs only **5 distinct mastercopies**.
2. **Largest actor node: owner `0x680ff9bd827abe38212fc7d447fb8545eea47ff3` — score 4**, sitting in all four Olympus Safes (C14 Base, C26 mainnet, C27 mainnet emergency, C33 Base emergency). Threshold context (RETAINED, EXP-2): those Safes are 2-of-4, 4-of-8, 2-of-10, 2-of-7 — the key is never sufficient alone, but in three of the four it is one of only two signatures needed.
3. Next actor tier, score 3: `0xcb4524b6…` (Olympus sub-cluster C26/C27/C33); `0xbd0a74e5…` and `0xaac0aa43…` (both across Curve C42, Curve C43, Convex C45); and `0xb8dcad00…` — one address spanning **Lido Labs Foundation (C07) and both Uniswap Safes (C13, C51)**, a cross-ecosystem signer.
4. Largest module node: the Safe **AllowanceModule** `0xcfbfac74…e43134` — score 2 (C08, C44), codehash-confirmed identical contract.
5. Guards: no shared node exists (score ≤1 each). The guard layer is the *least* correlated layer in the universe.

## Q3 — True syzygies (two independent relations on the same pair)

**Owner ∧ module on the same pair: ZERO.** No two Safes share both a signer and a module. That specific alignment does not exist in this universe.

Thirteen pairs share two relation *families*, but in every case the second family is the singleton (shared code), not an independent actor relation — 11 owner+singleton pairs (the Olympus, Curve/Convex, Aave, Balancer, dYdX, Uniswap, Aerodrome families) and 2 module+singleton pairs (C08↔C44, C05↔C10). These are real correlations, but they are "same org, same standard code," not two independent failure paths aligning.

**The relations-of-relations that actually bite are second-order paths, and there are three:**

1. **A census Safe is a module.** C10 CoW DAO Solver Payouts has, as an enabled module, `0xca771eda…e662` — which **is C17, the CoW DAO Main Safe**. And C05's sole module (`0xcf66266b…586d`) carries **byte-identical 171-byte code** to C17's proxy (codehash `0xb89c1b3b…3b000`, FRESH READ): C05's module is another Safe of the same generation. Two of the twelve module-carrying Safes have *a Safe itself* on the unguarded module path.
2. **A census Safe is owned by census Safes.** C25 (Optimism L1 ProxyAdmin Owner) is a 2-of-2 whose two owners are C40 (Optimism Foundation Upgrade Safe) and C41 (Optimism Security Council Safe) — its entire control set is two other verdicts in this same census, one of them the guard-carrying Safe whose own reading the module walk corrected. C11 (CoW DAO USDC Safe) likewise counts C17 among its owners: the CoW trio C10–C17–C11 forms a closed loop (C17 is C10's module and C11's owner).
3. **Cross-chain same-org clusters.** The Olympus 4-cluster and the Balancer pair (C20/C30 share **eleven** owners) mean several "independent" census rows are one organisation's signer set replicated across chains — a signer-set compromise reads across chains at once.

## Q4 — The census headline, recomputed under collapse

- **If the top node fails** (singleton `0xd9db270c…`, compromised or found vulnerable): **34 of the 54 readings fall together.** The headline "54 independent exposure verdicts" collapses to **at most 5 independent code bases** — and under the version-family unit (v1.3.0, both deployments), **42 of 54** share one code generation. The census's diversity is real at the actor layer and largely illusory at the code layer.
- **If the top actor node fails** (owner `0x680ff9bd…`): 4 readings degrade simultaneously (the whole Olympus family, both chains) — none flips outright, because every affected threshold is ≥2. Actor-layer collapse is bounded at 4.
- **If the AllowanceModule fails**: 2 readings (C08, C44) — and C44 is one of only two guard-carrying Safes, so the module path and the guard story intersect there.
- Net restated headline: **54 verdicts = 5 code bases × a handful of org clusters; the largest single point of collapse is the v1.3.0 singleton family (34 by address, 42 by version), not any key, module, or guard.**

## Kill criterion — verdict

The falsifier required *both* halves to fail (no node ≥3 **and** no pair sharing two independent relation types) for a full-strength KILL. It does not fire:
- Singularity ≥3 exists at the actor layer (top owner 4; four more at 3) and overwhelmingly at the code layer (34 / 42).
- The owner∧module syzygy half **is** killed at full strength: zero pairs, cleanly.
- **Overall: hypothesis CONFIRMED in a corrected form** — there is a hidden collapse point, but it sits in shared singleton code, not in shared keys or modules. The census's per-Safe verdicts stand individually; what falls together is the code they all run.

## Addendum — 2026-12-12 fallback-handler pass (R4 completion attempt)

A dedicated pass was run to close residual #1: read slot `0x6c9a6c4a39284e37ed1cf53d337577d14212a4870fb976a4366c693b939918d5` (keccak256("fallback_manager.handler.address")) for all 54 eligible Safes at a pinned block per chain via dRPC only, batched at 3 (the known free-plan batch cap) and paced. The pass also planned to check each distinct singleton's runtime code for the slot constant, to ground which versions the slot is meaningful for.

**Outcome: STOPPED ON THE FIRST CALL — 0/54 read.** The stop rule fired on the chain-1 pin call (`eth_blockNumber`) before any storage read completed. Per the wall, the run stopped immediately, no provider switch was made, and all 54 Safes are marked **NOT_CHECKED** for this pass. Raw record: `fallback_pass_raw.json`; script: `fallback_pass.py`.

**Honesty note on the stop's cause: UNVERIFIED.** The pass script did not log the raw HTTP status or response body. Its detector treats a missing/short batch item as a rate-limit signal, so a genuine 429 cannot be distinguished from a non-429 failure (e.g., a batch-format rejection) after the fact. The stop is therefore recorded as fail-closed — treated as a rate-limit stop — and no retry was attempted. A future pass in a fresh window should first log the raw status/body of the pin call so a stop is diagnosable.

**Recompute result: NO CHANGE, and the reason matters.** With zero new edges, R4 (guard + fallback) and the union graph are recomputed identically: R4 guard edges 0, R4 fallback half still UNCOMPUTABLE; top singleton score **34**, v1.3.0 family **42**, **5** distinct mastercopies; union components unchanged. The headline did not move *because no data arrived* — not because the fallback layer was proven empty or unshared. No non-zero handlers were found, and no handler sharing could be tested. Residual #1 stays open at full strength.

## Residuals / gaps carried forward

1. R4 fallback-handler half UNCOMPUTABLE — no retained capture includes the slot (the weld computed the slot address; no leg retained its values). One bounded storage-read pass over 54 Safes closes it. **A first pass was attempted 2026-12-12 and stopped on its first call (see Addendum above); the retry needs a fresh provider window and an instrumented script that logs raw HTTP status/body.**
2. C01 Tokemak module edges absent-by-gap (NOT_CHECKED stands).
3. Codehashes are `latest`-block reads (RE_DERIVED_UNFINALIZED weight, same convention as Lane I); module sets are pinned to the Lane I / C5b blocks. A module added after those pins is invisible to this graph.
4. The five 45-byte module contracts are minimal-proxy-shaped (each a unique codehash — distinct targets); their *implementation* code was not read, so R3 sees their proxy code only, not the code they delegate to. Two could share an implementation without this graph seeing it.
