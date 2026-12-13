# DEEPEST DISCOVERY PASS — SYNTHESIS (Dec 12, 2026, ~22:34–23:05 CST)

Read-only, $0 spend, SETTLE_LIVE = 0, zero external sends. Five lanes (A actor layer, B module capability, C perishability clock, D Part 350 population, E our own machine). Lane reports: lane-A.md … lane-E.md in this folder. Restatements of tonight's known list are marked [RESTATEMENT]; everything else is new.

---

## 0. FAILURES, GAPS, AND DISCLOSED DEFECTS FIRST

1. **Lane B's headline count has one unread configuration inside it.** The generalized "watcher-rewritable" total (9 of 54, below) includes three Roles-module Safes (C08, C10, C21) whose guard-replacement path is a *contract capability*; whether any live role is scoped to target the Safe itself was NOT read. If no role scopes the avatar, the live total is 6, not 9. Same class: SaferSafes (C40) and LivenessModule (C41) *arming* state NOT_CHECKED — capability is source-proven, "armed today" is not claimed.
2. **Lane A could not name C08's owner contract.** `0x0bcc3da6…` (10,974 B) has a Sourcify exact runtime match (matchId 43143990) but the name was not retrievable via the cheap route. It is reported by size + codehash only. This is the same item as Exception Batch #3 (ENS Endowment Safe owner identity unresolved) — now narrowed to one unnamed contract.
3. **Lane E breached rate discipline inside its own scan (disclosed by the lane).** Its PublicNode scan absorbed 12 HTTP 429s via built-in retry across 414 attempts before chunks returned 200. The zero result stands on all-200 finals + an independent balanceOf method, but the retry-into-429 pattern is the forbidden one; also the scan's positive control (unfiltered Transfer query) could not be completed on free plans.
4. **Historical balances are unreadable with our providers — proven, not assumed.** Lane E's discriminator test: the Base bridge returned exactly 5.011232407245237 ETH at latest, at block 68,850,000, and at block 60,000,000. Free dRPC ignores the block parameter and returns latest. Any past "historical balance" read from it is void.
5. **Lane C's whole window is 5.28 hours.** Every perishability bound is weak for that reason alone; the lane states bounds, not rates.
6. **Lane D's seam fraction is UNRESOLVED** (see D-3) — no numerator or denominator exists in the corpus.
7. **Two modules remain INFERENCE-grade** (C44's `991c8581` BORG sibling, C17's `d2d29464` claim module — no Sourcify records; classification rests on fresh bytecode selector scans).
8. **Lane A's first fresh-read attempt failed on transport** (urllib to dRPC dropped; recovered via curl). Zero 429s in Lane A's fresh reads; Lane B zero 429s.

---

## 1. THE NEW DISCOVERIES

### LANE A — THE ACTOR LAYER

**A-1. The ENS Endowment Safe (C08) has zero terminal keys.** Its recorded "1-of-1" sole owner is a 10,974-byte non-Safe contract (`0x0bcc3da6…`, codehash `0x8cc4f7b6…`); whoever controls that contract controls the Endowment, and no key count describes it.
- *Numbers:* C08 face 1/1 → effective threshold 1, terminal EOAs **0**, terminal contracts **1**. (Live read, Eth pin 26,618,977; retained EXP-2 owner set.)
- *Importance:* the registry's threshold-1 story ("single bare key") is wrong for C08 in kind, not degree — the risk is contract-control opacity, not key custody. Exception Batch #3 narrows from "owner/module identity unresolved" to "one unnamed contract."
- *Leverage:* a measured fact about a named institution's endowment that no face-value tool reports; it is the cheapest demonstration that terminal resolution changes verdicts.
- *Falsifier:* a pinned read showing `0x0bcc3da6…` answering Safe `getOwners()`, or C08's owner set differing.

**A-2. C25, the "2-of-2" Optimism L1 ProxyAdmin owner, is the hardest Safe in the universe to move: effective threshold 15.** It needs 5-of-7 from C40 **and** 10-of-13 from C41, across a 20-key terminal set.
- *Importance:* face-value "2-of-2" reads as fragile; resolved, it is the strongest control in the census. Any risk ranking built on face thresholds inverts here.
- *Leverage:* proof that our verdicts survive resolution in both directions — we downgrade the weak-looking and upgrade the strong-looking; the method, not the headline, is the product.
- *Falsifier:* pinned `getThreshold()` on C40 < 5 or C41 < 10.

**A-3. The true 1-key population is 3, not 5.** C11 (face 1-of-1) is really **3-of-5** — its sole owner is C17. C08 is one-contract (A-1). What remains genuinely 1-key: **C36, C37 (Sentora), C49**.
- *Importance:* the registry's "exactly 5 at threshold 1" (repeated in the leverage ledger and Monday context) is falsified at the terminal layer. S-11 (Sentora) is *confirmed* by the same correction — C36/C37 stay bare 1-key after full resolution.
- *Leverage:* self-correction before external citation; and S-11 emerges *stronger* — it is now one of only three true 1-key Safes in a 54-Safe universe, not one of five.
- *Falsifier:* a pinned read showing C11 with any owner other than C17, or C17's threshold ≠ 3.

**A-4. C05 (SafeDAO/GnosisDAO Joint Treasury), face "2-of-2," is really 5-of-14 across three layers** (owners 2-of-6 and 3-of-6; a depth-2 Safe 2-of-3 inside). Combined with Lane B: C05 also carries a module that is itself a 2-owner Safe with full generic exec over C05 (B-6).
- *Falsifier:* any layer's pinned owners/threshold differing from 2-of-6 / 3-of-6 / 2-of-3.

**A-5. Resolution raises cross-Safe key reuse from 39 shared face addresses to 47 shared terminal EOAs**, and creates links face analysis cannot see — e.g., a Balancer DAO key (`0x9f7dfab2…`) sits inside C05's terminal set two layers down; C49↔C55 share a terminal key through different nested Safes.
- *Importance:* contagion paths (the H¹ story) run through the resolved graph, not the face graph; face-level reuse *understates* coupling by 8 shared keys and misses cross-family links entirely.
- *Falsifier:* recompute the union from retained sets + pinned nested walks and get a different count.

**A-6. Signer-layer monoculture: five mainnet owner keys across four unrelated DAOs (Balancer, Gitcoin, Uniswap ×2 Safes, Curve ×2 Safes) have delegated their accounts under EIP-7702 to one and the same delegate contract** (`0x63c0c19a282a1b52b07dd5a65b58948a07dae32b`); a sixth (Base, C02+C03) delegates to a second contract. All five mainnet instances are terminal keys in census Safes.
- *Importance:* the defaults monoculture (S-2) has a signer-layer twin: one delegate contract's code now stands behind keys that co-sign for four DAOs' treasuries. A defect or upgrade in that one contract touches all of them at once — a correlation no owner list shows.
- *Leverage:* a named, pinned, population-level finding in exactly the class our census exists to surface; nobody publishes signer-delegation concentration.
- *Falsifier:* a pinned `eth_getCode` on any of the five showing a different delegate or no delegation. *Weak link for external use:* the delegate contract's identity is not yet established by us (do not name it externally until identified from a primary source).

**A-7. [Measured null] No Safe in the universe is weaker than it looks.** Nesting never reduced any Safe's effective threshold below face value; no two Safes collapse to the same single terminal key. 43 of 54 resolve trivially (all-EOA owners); 67 total Safe nodes in the resolved graph (54 + 13 nested).
- *Importance:* kills the "hidden 1-key" hypothesis for this universe — the actor-layer risk is concentration and opacity (A-1, A-5, A-6), not hidden fragility.

**A-8. [Record defect] C28's retained name says "Gitcoin CSDO (4-of-6)"; the storage-proof-verified walk measured 2-of-4.** The walk governs. Any citation of C28 as 4-of-6 is wrong.

### LANE B — MODULE CAPABILITY

**B-1. A second designed guard-removal path exists: C40's SaferSafes module.** Its `changeOwnershipToFallback` flow ends with a designed `GuardManager.setGuard(address(0))` call through the module path — source text states it removes *whichever* guard is set, intentionally — after removing all owners and installing a fallback owner. Challenge-gated; arming NOT_CHECKED; C40 currently has no guard set, so today's effect would be owner replacement. Strict designed-path Safes: **1 → 2** (C44 sudoImplant, C40 SaferSafes). (Sourcify match + verified source read.)
- *Importance:* the "watcher can be rewritten" story is not a Yearn anomaly; it is an OP Stack design pattern sitting on the Optimism Foundation's upgrade Safe.
- *Falsifier:* deployed codehash mismatch with the verified SaferSafes runtime, or proof no liveness config can ever be stored for C40.

**B-2. The generalized watcher-rewritable population is 9 of 54** — C05, C06, C08, C10, C18, C21, C40, C41, C44 — tiered: designed Safe-admin paths **2** (C40, C44); owner-set rewritable by design **+1** (C41 LivenessModule owner-removal); generic exec gated by oracle/role **+5** (C06, C18 RealityModules; C08, C10, C21 Roles — live role scoping unread, §0.1); Safe-as-module generic exec **+1** (C05). Fund-moving-capable module sets: **10 of 54**. Only C52's module is capable on neither axis.
- *Importance:* "0 of 54 fully behind a guard" [RESTATEMENT of the known headline] now has its mechanism census: for 9 Safes the module layer itself carries a path around or through the guard/owner set. The defensible artefact upgrades from a verdict to a capability map.
- *Falsifier:* the Roles live-scoping read (drops the total to 6 if no avatar-scoped role exists); any module re-read at a new pin with a different surface.

**B-3. [Correction downward] C44's BORG sibling does NOT share sudoImplant's deepest powers.** Fresh bytecode scan (pin 26,618,993): `setGuard` and `enableModule` selector bytes are **absent** from `991c8581`; owner-admin selectors are present. Its rewritability is owner-axis only. This narrows the registry's S-8 sibling inference.
- *Importance:* our own inference, tightened by our own scan before anyone else checked — the registry's S-8 text should carry this bound.

**B-4. C52's module is Arbitrum's L1 UpgradeExecutor behind an upgradeable proxy — inert toward its Safe, and the only census module whose code can change without the Safe.** No `execTransactionFromModule` path into the Security Council Safe exists in its code; its implementation slot can be repointed by its own admin (`0x5613af04…`).
- *Importance:* the one "module-carrying" Safe whose module risk is upgrade-key risk, not Safe-admin risk — a different verdict class the face census cannot express.

**B-5. The AllowanceModule population is 4 Safes, not 3** — C04 (Zora, Base) enables a second deployment (`0xaa467248…`, Sourcify exact_match on Base). S-4's count was address-bound, not family-bound.

**B-6. C05's module is a 2-owner Safe with full generic exec over C05** (fresh `getOwners` read: 2 owners, threshold NOT_CHECKED). Whoever controls that small Safe can call module-install and guard-replacement back into C05. (Extends S-7 with its capability consequence and a fresh datum.)

**B-7. [U-31 CLOSED] All five never-read proxy implementations are Gnosis Zodiac modules** — RealityModuleERC20 (C06), RealityModuleETH (C18), Roles v2 (C21, C08), Roles v1 (C10) — and their internal `setGuard`/`enableModule` functions act on the modules themselves, NOT the Safe (verified from source). The unknown-implementation risk is retired; what remains is the generic-exec surface (B-2).

### LANE C — THE PERISHABILITY CLOCK

**C-1. Measured zero drift on every twice-read axis — over a window of only 5.28 hours.** Eth 1,576 blocks / Base 95,510 blocks: mastercopy 0 changes (54 Safes × 4 intervals), guard 0 (55 then 54 pairs), verdict 0 (55 targets, ~1.53 h), handler 0 and modules 0 (54 pairs, ~1.13 h). Rule-of-three 95% bounds: mastercopy/guard per-Safe change rate < 0.0105/Safe-hour; handler/modules < 0.049/Safe-hour (4.7× weaker — shorter window). **Daily cadence is consistent with the data but not certified by it.** The bound becomes decision-grade (~<1% per-Safe daily change probability at 95%) only after ~300 Safe-days per axis at zero transitions ≈ **Dec 18–19, 2026** of uninterrupted daily seals/drift runs.
- *Importance:* "our verdicts are fresh" currently rests on 5.3 hours of silence. The honest freshness claim has a date on it, and the date is earned only by not missing days.
- *Falsifier:* any future seal/drift run reporting a named transition (the seal ledger requires transitions to be named; a silent root change would itself be a red flag).

**C-2. [Record integrity] The S4 seq=2 seal and the S4 sweep cumulative are two different objects sharing a seq number.** Root `e12a849d…f24d1` seals **9 timeout certs and nothing else**; "55/55: 20 ok / 35 certs" is the checkpoint cumulative at last_seq=2, preserved only in transparency entry 0002 — and the live checkpoint has since moved to **15 ok + 40 certs** (last_seq 3): the ok count went *down*, proving the checkpoint is mutable working state, not an append-only record. S4 yields zero comparable verdict pairs on every axis (seq≥2 snapshots hold 0 entries).
- *Importance:* any citation of seq=2 as "55/55 sealed" is wrong; the seal proves 9 certs. Our own summary language carried this conflation until tonight.

**C-3. Base's derived block cadence over the window is ~0.2 s/block, not 2 s.** Any perishability statement quoted per-Base-block on a 2 s assumption overstates elapsed chain time 10×.

**C-4. The owners/threshold perishability clock is unmeasurable, with no nameable start date** — no snapshot in the tree reads the axis; measurability begins at the *second* execution of an owner-reading run that does not yet exist. (Lane A has now taken the first full owner reading tonight — pins Eth 26,618,977 / Base 69,730,900 — so a second reading would start this clock; see Action 2.)

### LANE D — THE POPULATION THE RULES CREATED (corpus only; primary text)

**D-1. The Part 350 Subpart B population does not exist yet, and the FDIC's own assumption is ~30 custodians + 5–30 PPSIs within three years — with 0 PPSIs supervised today.** Eligible universe: 2,667 FDIC-supervised IDIs (of 4,247 insured); ~10 applications/year assumed. (91 FR 82424; Forms notice fn. 9, 91 FR 82454.)
- *Importance:* every sizing that assumes an existing custodian installed base contradicts the corpus. The market this rule creates is a 3-year formation, capped by the FDIC's own numbers at roughly 30–60 duty-holders on the FDIC perimeter — plus the uncounted sub-custodian ring (D-5). Small, named-category, and not yet born: the play is position-before-formation, not harvest.

**D-2. §350.103(c)(2) is a negative-universal demonstration with NO prescribed evidence form.** The custodian must be able to "reasonably demonstrate … that **no other party**, including the customer or any affiliate, **can control or transfer** [the stablecoin / tokenized reserve / issuance key] **without the affirmative consent** of the custodian" — and the corpus nowhere says to whom, in what form, how often, or whether third-party/machine-readable evidence counts. The evidence slot is **open**, not filled.
- *Importance:* this is Filing #7's ground stated at full strength from the primary text: the duty is exactly a control-state fact of the kind our method measures, and the rule leaves the proof format vacant.
- *Falsifier:* FDIC guidance, an exam manual, or a custodian reporting form prescribing the method.

**D-3. The on-chain-readable fraction of this population is UNRESOLVED — and the corpus leans against a large one.** §350.4(f) reserves are conventional instruments (currency, Fed balances, deposits, ≤93-day Treasuries, repos, gov MMFs) that reach a chain only in optional "tokenized form"; §350.101(b)(8) defines private keys as material held "in whole, in shares, or reconstructed ephemerally" — sharded/ephemeral keys are not a Safe/EOA control state. The FDIC expressly declined specific technology controls (91 FR 82402, 82415, 82417).
- *Importance:* kills any claim that our census method covers the Part 350 population by default. Where wallets exist, the control half of (c)(2) is measurable; the corpus does not say that subset is large, small, or non-zero.

**D-4. The FDIC adopted NO custodian reporting requirement** — "has decided to not adopt reporting requirements in the final rule for FDIC-supervised custodians subject to subpart B at this time" (91 FR 82417). PS-01 forms are PPSI-only. **The regulator will not be collecting custodian control-state data under this rule.**
- *Importance:* there is no official data pipe coming to compete with or substitute for independent measurement; whoever demonstrates control state, demonstrates it with evidence they produce themselves. That is the demand shape: private evidence production, not public data.

**D-5. The duty leaks beyond the counted population: "sub-custodian" is defined as "a person"** (§350.101(b)(9)), (c)(2) applies to "a custodian, or sub-custodian, as applicable," and §350.104(c) governs assets at sub-custodians. The second ring is uncounted, unnamed, and not limited to FDIC-supervised entities.
- *Importance:* the true duty-holder set is ~30 assumed custodians **plus an unbounded ring** — the perimeter cannot be sized from the rule, which is itself a finding for anyone selling coverage of it.

**D-6. [Citation correction] §350.104(a) is segregation only — it contains no key-management language.** Key duties live in §350.103(c) (custodian key control) and §350.6(b)(3) (PPSI safe handling). Any of our work products citing §350.104(a) for key management cites the wrong section.

**D-7. [Scope corrections]** Subpart B binds only FDIC-primary-regulated persons (OCC/FRB/NCUA custodians sit under parallel rules, outside Part 350); its asset reach is broader than reserves/collateral/keys (any other digital asset in PPSI custody; customer cash and property); and the smart-contract carve-out was expressly declined — who controls keys / who can upgrade the contract is the FDIC's stated test (§350.100 discussion), which is a control-state test in the rule's own words.

### LANE E — OUR OWN MACHINE

**E-1. The demand ledger is found, the $0.00 is verified — and the file records zero demand.** `~/workspace/plans/c-hosted-check/ledger.jsonl` (outside the goal tree, which is why the audit's enumeration missed it; "demand_ledger.jsonl" is prose in code comments, never a filename). Full re-parse tonight: **58 lines, seq 1–58, hash chain intact; kinds: `facilitator_health` × 58; payment 0, settlement 0, demand 0, proof 0; every line `settle_live: false`.** Settled income **$0.00 is VERIFIED from the file itself.** But the file is 100% ops-health noise: it proves *no income*, it cannot prove *no demand* — it cannot distinguish "no buyers came" from "buyers came and were never recorded here." The dev tree has the health/demand split (`ops_health.jsonl` 684 lines, demand `ledger.jsonl` 0 lines); the live file predates it. (Also: builder messages citing "unchanged since Dec 7 13:02" are off — last line is 2026-12-08T18:48:23Z.)
- *Importance:* Monday's demand measurement must be read from written artefacts (the locked scoring rule already does this) — never against this file. And any future "demand was N" claim resting on this file is unfounded by construction.

**E-2. The $1.48 "disappearance" is a record defect, closed.** Source recovered (board message, Nov 23, 2026, 21:18 CST): "$1.48 on Base **per Mike's screenshot**" — token unspecified, screenshot not retained, never an independent read. Full Base USDC+USDT Transfer scan, blocks 68,900,000–69,731,739 (336 chunks, all-200 finals): **0 events**; balanceOf at latest: USDC 0 / USDT 0; native ETH 0.000883746936846417. No stablecoin ever left the wallet because none is shown to have arrived; the Dec 12 zero was compared against a screenshot total it was never the same kind of number as. Standing hazard: PayAI charges **1.48 credits** per Base sale (payments.py:456) — an identical figure with an unrelated meaning, waiting to be conflated in a future restatement.
- *Corrected record wording (Lane E's, adopted here):* "Nov 23: $1.48 total shown in Mike's screenshot of the collection wallet on Base (token unspecified, screenshot not retained). Dec 12–13: Base USDC 0 / USDT 0 verified by balanceOf + full Transfer scan of blocks 68,900,000–69,731,739 (0 events)."

**E-3. The organism's only failure mode in 954 entries is a single Dec 1 cluster — and it never recurred.** All **7 refusal_receipts in the ledger's life fall on Dec 1, 2026, rounds 4–10** (seq 53–120); 6 of 7 carry the identical reason ("cannot see: videos_published unknown; refusing rather than guessing"); the 7 missing `proof_simulated` entries are exactly the 7 refused cycles. Decisions lifetime: 72 allowed / 7 refused; **0 refusals in the 69 rounds from Dec 8 onward.**
- *Importance:* the refusal discipline fired exactly when a sense field was unreadable, and the fix held for 12 days of hourly operation — the organism's fail-closed claim is now a measured fact with a denominator, not a posture.

**E-4. Self-healing is arithmetic, not a claim.** Across 15+ recorded VM replacements/restores (timestamps clustering ~:24 UTC; ~2 h spacing Dec 10–11, widening Dec 12), the organism ledger tonight stands at **954 entries, seq 1–954 continuous, hash chain 0 breaks**, and every restore's verified count is exactly what uninterrupted hourly running predicts (+22 per 2 h = 2 rounds × 11 entries). **Restores never ate a round.** Growth: Dec 1: 184 → Dec 2–7: 0 (7.04-day gap) → 22/day (Dec 8–9) → exactly 275/day (Dec 11–12, 24 hourly rounds × 11 entries).

---

## 2. CAUSAL ACTIONS (cause → effect, because — with gates)

**Action 1 — Tier 0 (do now): Correct the registry and ledger numbers the lanes falsified.** Rewrite S-11-adjacent threshold-1 language (5 face → 3 true 1-key C36/C37/C49 + C08 contract-owned + C11 = 3-of-5), C28's name (2-of-4 measured, not 4-of-6), S-4's count (AllowanceModule 4 Safes / 2 deployments), S-8's sibling bound (B-3), and adopt E-2's corrected $1.48 wording in INFRASTRUCTURE.md. *Cause → effect:* correcting the record now, before Monday's sends and any external citation, prevents a falsified number from leaving the building — because every one of these figures sits in a document something else cites. Weak link: none; all corrections are file edits on measured values.

**Action 2 — Tier 0 (build now): Commission the owner/threshold + module-capability drift axes, seeded with tonight's readings as baseline #1.** Lane A took the first full terminal-layer reading (pins Eth 26,618,977 / Base 69,730,900) and Lane B the first capability table. *Cause → effect:* wiring these axes into the daily drift watch causes the owners perishability clock (C-4) to exist — its second run starts measurability — and causes the rewritable count (B-2) to be re-proven daily instead of decaying silently, because an unmeasured axis is the exact blind spot this pass was ordered to close. Weak link: drift watch currently reads storage slots in batches of 3; owner walks cost more calls per Safe (Lane A used 329 pair-reads for one pass) — the daily cadence may need a rotating subset, which would lengthen the owners window proportionally. Name it, don't hide it.

**Action 3 — Tier 0 (one read set): Close Lane B's two NOT_CHECKEDs — Roles live scoping on C08/C10/C21 and SaferSafes/Liveness arming on C40/C41.** *Cause → effect:* these reads convert the rewritable headline from "9, capability-grade" to a live-exposure number (9 or 6, armed or unarmed), because a capability cited as exposure without the configuration read is exactly the overclaim class the audit exists to kill. No weak link; the reads are the same kind Lane B already ran.

**Action 4 — Tier 0 (grep + fix): Sweep every filing, packet, and staged document for "§350.104(a)" cited for key management; correct to §350.103(c) / §350.6(b)(3) (D-6).** *Cause → effect:* a wrong-section cite in a regulator-facing document is a defect the reader can verify cheaper than we can — removing it before Filing #7 moves protects the one asset the filings compound, which is being right in public. Weak link: none.

**Action 5 — Tier 0 (record fix): Restate the demand-ledger line everywhere it appears as "58 ops-health lines, 0 demand lines, $0.00 settled — verified from the file" and point the record at the real path.** *Cause → effect:* Monday's artefact count then stands alone as the demand measurement, because the only other "demand" number in the building will have been honestly relabeled as health noise before it can be quoted against Monday's result. Weak link: the live Akash pod's own ledger (10 lines per /health) is not readable from this VM — Monday's scoring rule (written artefacts only) already routes around it, so the chain holds.

**Action 6 — Tier 0 (discipline): Void all dRPC free-plan historical block-tag reads as evidence, retroactively flagged wherever cited.** *Cause → effect:* Lane E's discriminator proved the endpoint returns latest regardless of the tag, so every historical-balance claim resting on it is unfounded; flagging them now prevents a silent false premise from surviving inside otherwise-verified work. Weak link: none — the discriminator is reproducible in three calls.

**Action 7 — Tier 1 (stage for Mike's tap): Publish a census supplement carrying the terminal layer** — effective thresholds (C25 = 15, C05 = 5-of-14, C11 = 3-of-5), C08's contract ownership, the EIP-7702 delegate monoculture (A-6, delegate unnamed until identified), and the capability tiers (B-2: strict 2 / generalized 9, labeled by tier). *Cause → effect:* publishing the resolved layer causes the public record to match the measured record, because the grid feed as published binds face-value verdicts and the gap between face and terminal is now the largest known error in our public artefact. Gate: Tier 1 publish tap; Actions 1–3 land first (the supplement must not publish the 9 before the scoping read, nor name the delegate before identification).

**Action 8 — Monday-bound: the #15 exhibit is the terminal-layer table, and S-11's framing sharpens.** S-11 survives resolution as one of only **three** true 1-key Safes (A-3). *Cause → effect:* if Mike opens the Sentora door Monday, exhibiting resolved numbers (theirs and the universe's) causes the demonstration to survive the customer's own re-check, because face-value numbers are the kind a competent counterparty falsifies in one call. Gate: Mike's Monday-morning S-11 decision, unchanged. Nothing enters any packet before it.

**Action 9 — Monday-bound / Tier 1: Filing #7's letter gets one Lane-D edit-check before its tap.** Verify the letter's Part 350 sentences against D-2/D-4's primary quotes ("no prescribed demonstration form"; "no custodian reporting adopted"). *Cause → effect:* the letter's strongest true claim is now quotable from the rule itself — the FDIC left the evidence slot open (D-2) and built no data pipe (D-4) — so anchoring the ask to those two sentences causes the filing to argue from the regulator's own text rather than from our characterization of it. Gate: the existing S-C → S-D sequencing and Jan 12/13 clocks govern; this action changes no timing.

**Action 10 — KILLED ACTION, named: do not hunt Part 350 custodians' Safes.** D-1 + D-3 kill it: the population is 0 PPSIs today and ~30 assumed custodians over three years, on technology the corpus leaves UNRESOLVED and leans conventional. *Cause → effect of NOT doing it:* every hour not spent scanning for wallets that may never exist is an hour spent on the demonstration-evidence product (the #5 OCC pack shape), which is the thing D-2 proves the rule actually calls for. The seam re-opens only on D-3's falsifier (corpus-grade evidence of custodian wallet usage).

**Action 11 — Tier 0 (cadence protection): Do not let a daily seal or drift run lapse before Dec 18–19.** *Cause → effect:* C-1's bound becomes decision-grade only through ~5.5 consecutive zero-transition days; a missed day doesn't pause the accumulation, it breaks the consecutiveness the bound's arithmetic assumes. The crons exist; the action is protecting them from the VM-replacement failure mode E-4 measured — which the watchdog already arithmetically survives.

---

## 3. WHAT DID NOT SURVIVE / NULL RESULTS (deliverables, not failures)

- The "hidden 1-key Safe" hypothesis: **dead** (A-7, full 67-node resolution).
- The "seq=2 seals 55/55" reading: **dead** (C-2; the seal is 9 certs).
- The "$1.48 disappeared from the wallet" anomaly: **dead as a fund movement** (E-2; 0 events in 831,740 blocks scanned).
- The "demand ledger missing / 58 lines PRESENCE-ONLY" audit position: **superseded** (E-1; found outside the goal tree, verified — with a worse caveat inside it).
- The assumption that Part 350's population is measurable by our method by default: **UNRESOLVED, leaning negative** (D-3).
- S-10/S-9 and all other previously-registered items not touched by these lanes: unchanged; this pass restates none of them as new.
