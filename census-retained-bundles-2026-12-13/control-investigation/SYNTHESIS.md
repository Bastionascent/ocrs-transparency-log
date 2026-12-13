# CONTROL-CONCENTRATION INVESTIGATION — SYNTHESIS (Dec 12, 2026, ~23:00–23:20 CST)

Question: has ONE actor used ownership complexity to obscure concentrated control
across the 54-Safe census universe? Read-only, $0 spend, zero external contact.
A key is not a person: everything below is measured control geometry, no human
identity or intent is asserted from graph facts.

Computation: full minimal-winning-coalition (MWC) enumeration over Lane A's
67-node resolved graph (54 census Safes + 13 nested Safes), pins Eth
26,618,977 / Base 69,730,900. Script + actor table: /tmp/pivot.py,
/tmp/actor_pivotality.json (run record; recompute from
`deep-discovery-2026-12-12/work/laneA-nodes.json` reproduces every number).

## 0. Failures / gaps first

1. **Pivotality does not discriminate in this universe.** Every terminal signer
   belongs to at least one MWC in every Safe it serves (pivotal-count
   distribution is identical to safes-touched distribution). Presence ⇒ some
   pivotality, always. The discriminating metrics are therefore **veto**
   (member of EVERY winning coalition) and **single-key reach** (a winning
   coalition of size 1). Any future "pivotality" headline without those two
   is noise.
2. **S-9 remains unidentified.** The joint-top cross-family key `0xb8dcad00…`
   (Lido + Uniswap seats) has no primary-source identity. It stays a key.
3. **C08's terminal contract is still unnamed** (Sourcify match exists; name
   not retrieved — carried from Lane A).
4. **Module-axis control is not in the MWC computation.** The graph computed
   here is the signer axis only. Module privilege (Lane B: 9 of 54 Safes carry
   a module-layer path around the guard/owner set; C05's module is a 2-owner
   Safe with full generic exec over C05) is a parallel axis, cited from
   Lane B, not recomputed here.
5. **External literature is thin.** The loudest "multisig centralization"
   sources (ChainScore Labs series) publish no dataset — commentary grade,
   no figures imported. The one directly comparable measured study is
   CoinPaprika's Nov 2026 on-chain read of 25 DAO committee multisigs
   (secondary, methodology stated).

## 1. Verdict (one sentence, graded)

**No single actor holds concentrated control over this universe: measured
geometry is dispersion with intra-organization clustering — the most pivotal
key in 54 Safes is pivotal in 4 (all inside its own organization's Safes),
there are zero cross-Safe veto players, and every single-key reach is
confined to one Safe each.** Evidence grade: **retained-bundle recompute +
live read** (full MWC enumeration over the pinned resolved graph).

## 2. The control map (exact numbers)

Universe: 364 chain-scoped terminal actors, 335 unique addresses, 67 Safe nodes.

| Metric | Value |
|---|---|
| Max pivotality, any single key (chain-scoped) | **3 of 54 Safes** (three keys tie) |
| Max pivotality, cross-chain merged | **4 of 54** — Olympus key `0x680ff9bd…`, in C14/C26/C27/C33, all Olympus's own Safes |
| Top-5 actors' combined reach (merged) | **13 of 54 Safes (24.1%)**; chain-scoped top-5: 10 of 54 |
| Actors pivotal in exactly 1 / 2 / 3 Safes (chain-scoped) | 317 / 44 / 3 |
| **Cross-Safe veto players** | **0** |
| All veto players | 6, each inside one Safe only: C08's sole contract (in C08); Synthetix C22's three owners (C22 is 3-of-3 — veto by design, that Safe only); Sentora's two sole keys (each in its own Safe only) |
| Single-key reaches | 9 actors over 4 Safes: C36 key `0x295df6b7…bd7e9`, C37 key `0x992592e0…d0abe` (two DIFFERENT keys), C08's terminal contract, and C49's six direct EOA owners (C49 is a 1-of-7 pauser — single-key *pause* reach by design) |
| Safes sharing no pivotal actor with any other Safe | **31 of 54** |
| Largest MWC family | C25: 6,006 minimal winning coalitions, every one of size 15 |

### The only cross-organization key links (complete list)

1. **`0xb8dcad00…` (registry S-9)** — pivotal in C07 (Lido Labs Foundation
   BORG, 5-of-9), C13 (Uniswap Council, 3-of-5), C51 (Uniswap Accountability
   Committee, 3-of-5). One vote in each; no veto; no single-key reach.
   Identity UNEXAMINED. Consistent with one professional delegate/service
   seat serving two ecosystems; the graph cannot distinguish that from one
   individual, and neither reading is control.
2. **`0x9f7dfab2…`** — pivotal in C20 + C30 (Balancer DAO multisigs, both
   chains) and, two layers down, in C05 (SafeDAO & GnosisDAO Joint Treasury)
   via nested Safe `0x9139b8b3…`. A Balancer-family key seated inside the
   joint treasury's nested layer — a delegate seat by construction, one of
   C05's 14 terminal keys, never sufficient (C05 effective threshold 5).
3. **`0xd757d6a0…`** — pivotal in C49 (EigenLayer Pauser, via nested Safe
   `0xfd636e8e…`) and C55 (Morpho DAO Governance, via nested Safe
   `0xad0e1b38…`, one vote in a 6-of-10). At C49 it holds no special reach:
   C49's threshold is 1, so every direct owner has the same pause reach.

Every other multi-Safe actor is intra-organization: the Olympus cluster
(10 keys appear in ≥2 Olympus Safes; the top key is pivotal in all 4, but
thresholds 2-of-4 / 4-of-8 / 2-of-10 / 2-of-7 mean it never acts alone —
S-5's "score 4" is one org's signer set replicated across its own Safes
and chains), the Curve trio pair (`0xaac0aa43…`, `0xbd0a74e5…` in
C42/C43/C45), CoW's five keys (pivotal in both C11 and C17 because C11's
terminal set IS C17's — S-7's loop is intra-DAO), dYdX's shared key
(C23/C24), Aerodrome's delegated key (C02/C03), and the Optimism councils'
wholesale import into C25 (recursion that *disperses*: effective
threshold 15, the universe's hardest Safe to move).

## 3. The delegates (Lane 2 — both identified from primary sources)

**Mainnet delegate `0x63c0c19a282a1b52b07dd5a65b58948a07dae32b` =
MetaMask's `EIP7702StatelessDeleGator`** (MetaMask Delegation Framework
v1.3.0). Primary sources: explorer-verified source (exact match, contract
name `EIP7702StatelessDeleGator`; core source states "The signer that
controls the DeleGator MUST be the EIP7702 EOA"); MetaMask's own
documentation naming this address as its deployed delegator; ethereum.org's
known-implementations list (audited). Properties that decide the control
question:
- The code at the address is a fixed implementation, not a proxy — no one
  can upgrade it in place.
- A delegation exists only because the EOA's key signed an authorization;
  the key can replace or clear it at will (clearing = sign a delegation to
  the zero address; ethereum.org guide, protocol fact).
- The delegator executes in the EOA's context only on authority the key
  itself granted (its signatures / ERC-7710 delegations). MetaMask holds
  **no signing power** over any delegated account.
- Scale check (published primary datasets): BundleBear's EIP-7702 review
  counts **514,114** accounts authorized to the MetaMask Delegator by end
  of 2025; EIPSInsight's mainnet sample (Dec 2026) puts MetaMask's
  delegator at ~5% of authorizations. Five DAO signer keys using the
  default MetaMask smart-account upgrade is mass-market adoption, not
  coordination.

**Base delegate `0x7702cb554e6bfb442cb743a7df23154544a7176c` = the
`EIP7702Proxy` of the Base Account / Coinbase smart-wallet stack.**
Primary sources: Coinbase Developer Platform docs use this exact address
as the canonical EIP-7702 delegate example; explorer-verified source names
it `EIP7702Proxy` — an ERC-1967 proxy whose implementation is set by the
account's own signed initialization payload (signature-based init). In our
universe it serves exactly one key (`0x509bbaf1…`), seated in Aerodrome's
two Base Safes (C02/C03) — intra-org reuse of a Coinbase Wallet account.

**A-6 therefore resolves as shared wallet infrastructure, not a control
node.** What survives of it is a *code-dependency* fact (a defect in one
audited, mass-market contract would touch all five keys' accounts
simultaneously — the signer-layer twin of the S-2 defaults monoculture),
not a control fact. The falsifier that would reopen it: verified source
showing any third-party admin/upgrade path over delegated accounts. None
exists in the verified source read.

## 4. Published research comparison (graded; nothing imported without its grade)

- **CoinPaprika, "SubDAOs & Working Groups" (Nov 2026)** — own on-chain
  read of 25 DAO committee multisigs: 176 signer seats / 141 addresses,
  median 4-of-7; its stated pattern: "overlap is common inside a DAO and
  absent across DAOs at the address level." Grade: **secondary (own
  measurement, methodology stated)**. Our universe matches that pattern
  with exactly three cross-family exceptions (§2) — i.e., our 54-Safe
  universe is **typical, not an outlier**, and the exceptions are
  enumerable on one hand.
- **BundleBear EIP-7702 2025 Year in Review** — primary dataset (own
  chain counts): 6.6M+ EOAs authorized; MetaMask Delegator 514k accounts.
  Grade: **primary dataset**. Used only for the delegate scale check.
- **EIPSInsight, "EIP-7702, past the headlines" (Dec 8, 2026)** — own
  mainnet data: 9.3M set-code txns all-time; top-delegate shares from a
  4,000-tx sample (MetaMask ~5%). Grade: **primary dataset, sample-based
  shares**. Same use.
- **ChainScore Labs multisig-centralization series** — argument, no
  dataset, unsourced percentage claims. Grade: **commentary — not
  imported**. Its thesis (signer sets are the real board) is the
  qualitative frame our numbers test — and at the cross-Safe level, our
  numbers do not support its strong form.

## 5. The inversion (strongest innocent explanations, tested)

| Concentration candidate | Innocent explanation | Test against graph facts | Survives? |
|---|---|---|---|
| Olympus key in 4 Safes | One org's own signer set across its own Safes/chains | All 4 Safes are Olympus's; key never sufficient alone (thresholds ≥2) | Innocent reading **wins** — intra-org replication |
| 47 shared terminal EOAs | Nested Safes import whole signer sets mechanically | C25 alone imports 20; reuse count is an artifact of recursion, and resolved pivotality stays ≤4 | Innocent reading **wins** |
| Five keys → one 7702 delegate | MetaMask wallet default upgrade | Delegate identified (MetaMask, 514k accounts ecosystem-wide); delegator holds no signing power; revocable by each key alone | Innocent reading **wins**; residue = code-dependency, not control |
| C25 owned by two Safes | Deliberate defense-in-depth for an upgrade admin | Effective threshold 15 — the recursion makes C25 the hardest Safe to move, opposite of a capture vehicle | Innocent reading **wins** |
| Sentora's two sole keys (S-11) | Small curator operation, two separate vaults | Two DIFFERENT keys, one per Safe; no other Safe touched; but each is a true single-key reach over a Morpho vault owner/curator — the fact is operational thinness, not cross-Safe concentration | **Concentration reading fails; the S-11 fact stands as-is** (single-Safe, single-key) |
| S-9 key in Lido + Uniswap Safes | Professional delegate/service seat | One vote in 5-of-9 and two 3-of-5s; no veto, no single reach | Neither reading is control; **the seat itself is the finding** — a cross-ecosystem human/service dependency no per-Safe check shows |
| C49's six single-key reaches | A pauser is designed to be triggerable by any one guardian | Threshold 1-of-7 is the published design pattern for pausers; reach is pause-only in purpose (the Safe's function), though the key reach itself is total over that Safe | Innocent reading **wins** with a note: design intent is off-chain knowledge; the on-chain fact is 1-of-7 |

**Nothing survives the inversion as cross-Safe single-actor control.**
What survives as findings: (i) the three enumerable cross-family seats
(§2); (ii) the delegate code-dependency (A-6 residue); (iii) single-Safe
single-key facts (S-11, C08's contract, C49's design); (iv) the module
axis (Lane B), which this investigation did not recompute.

## 6. Importance

For anyone pricing these Safes' control risk, the face-value numbers
mislead in both directions and the resolved geometry corrects them:
"shared owners everywhere" (47) sounds like capture and is mostly
recursion arithmetic; "2-of-2" (C25) sounds thin and is 15 keys deep;
"1-of-1" (C11) sounds critical and is 3-of-5. The risk that actually
exists is narrower and more specific than the monopoly shape: three
cross-family seats, two mass-market code dependencies (one wallet
delegate, one Safe singleton family — S-1/S-2), and a handful of
single-Safe single-key facts. **Control concentration — pivotality, veto,
single-key reach, computed over the resolved graph — is a registry-grade
axis**: it is computable from data already held, it produced a verdict
(negative) that face-value analysis could not reach, and it is exactly
the layer the drift watch does not yet read (the actor layer, C-4 in the
deep pass).

## 7. Leverage (causal)

Because the monopoly reading is the story the market's loud commentary
already tells (ChainScore-grade narrative), a *measured negative* is
differentiating in a way a measured positive would not be: Great Node can
publish "we resolved the full signer graph of 54 institutional Safes;
here is the exact control geometry; the capture story is false, and here
are the three seats and two code dependencies that are real" — a claim
no commentary outlet can make, because none of them computed the graph.
The asymmetry: the falsification IS the product demonstration. Every
future concentration claim by anyone about these Safes is now checkable
against our published geometry, which makes the census the reference —
the same citability mechanics as S-A, one layer deeper.

## 8. Causal actions

1. **Tier 0 — Register the control-geometry axis.** Add to the Singularity
   Repository a new axis entry carrying tonight's numbers (max pivotality
   4/54 merged, 0 cross-Safe vetoes, 9 single-key reaches over 4 named
   Safes, 31/54 disjoint). *Cause → effect:* registering the negative
   verdict with its numbers prevents the 47-shared-keys figure from being
   quoted — by us or anyone citing us — as concentration evidence,
   because the registry is the document our other artefacts cite. Weak
   link: none.
2. **Tier 0 — Wire pivotality/veto/single-key computation into the
   actor-layer drift work (deep-pass Action 2).** *Cause → effect:* the
   verdict is perishable exactly like the census; computing it on each
   actor-layer re-read turns a one-night finding into a watched
   invariant, and the first future cross-Safe veto player or ≥5-Safe
   pivotal key becomes a seal-ledger event instead of a silent change.
   Weak link (named in the deep pass): owner-walk call cost; a rotating
   subset lengthens the window.
3. **Tier 0 — Identify the S-9 seat or close it as unidentifiable.** One
   bounded pass over primary sources (the Safes' own published
   delegate/council rosters on Lido and Uniswap governance forums/docs).
   *Cause → effect:* the seat is the single remaining cross-family fact
   without a label; naming it from a primary roster either converts it
   to a disclosed service relationship (finding closed) or confirms an
   undisclosed cross-ecosystem seat (finding upgraded). Weak link: the
   rosters may not map addresses to seats — then it closes as
   UNRESOLVED, which is also a result.
4. **Tier 1 (publish tap) — Include the control-geometry layer in the
   census supplement (deep-pass Action 7).** *Cause → effect:*
   publishing the resolved geometry alongside the terminal-layer
   supplement makes the public record match the measured record on the
   axis where our own face-value feed is most misleading (47 shared
   keys). Gate: same Tier 1 tap as Action 7; delegate named (MetaMask /
   Coinbase — primary-sourced, safe to name); S-9 key NOT named beyond
   its address and seats.
5. **Monday-bound — none.** No packet changes; S-11's framing is
   *supported* by this pass (Sentora's keys are the universe's only true
   single-key custody reaches — C49's are a designed pauser, C08's is a
   contract) if Mike opens that door, per deep-pass Action 8. Weak link:
   unchanged — Mike's Monday-morning decision gates it.

## 9. What would falsify the whole reading

- A pinned re-walk showing any key pivotal in ≥5 Safes, or any actor
  holding veto in ≥2 Safes — either reopens the concentration question.
- Primary-source identification of the S-9 seat as a single undisclosed
  operator simultaneously seated by design in both ecosystems' Safes
  *with* any additional reach (module, guard, or admin role) — would
  upgrade §2.1 from seat to node.
- Verified source for either delegate showing a third-party admin or
  upgrade path over delegated accounts — would convert A-6's residue
  from code-dependency to control.
- Discovery of a module-axis path (Lane B axis) by which one actor's
  module positions reach across multiple census Safes — the signer-axis
  verdict does not cover the module axis, and a cross-Safe module node
  would be a separate concentration finding.
