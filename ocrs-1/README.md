# OCRS-1 — Open Control-State Receipt Specification, v1 (DRAFT)

**Status: DRAFT — prep only. Not published. Nothing in this folder has been
deployed, registered, or sent anywhere.**

OCRS-1 packages the exact receipt format the live Great Node v0.1.2 verify
plane already issues, as an open specification any examiner, auditor, or
counterparty can verify offline with zero trust in Great Node's servers.

- Machine-readable schema: [`schema.json`](schema.json) (JSON Schema 2020-12)
- Offline verifier: [`verify.py`](verify.py) (Python 3 standard library only,
  no third-party packages, no network)
- License: [Apache-2.0](LICENSE)

Source of truth for every field below: the live code in
`~/treaty-nhi/deploy/wt-v012/verify_safe.py` (`build_receipt()` +
`sign_receipt()`, `SCHEMA_VERSION = "treaty-receipt-v1"`,
`ENVELOPE_VERSION = "great-node-signed-receipt-v1"`), cross-checked against
the recorded fixture envelope `~/treaty-nhi/v4_sample_receipt.json`.

---

## 1. Shape of a receipt

A receipt is a signed **envelope** wrapping a **receipt** body and a
**signing_payload**. The signature covers the signing_payload only; the
receipt body is bound to it by two SHA-256 hashes (§4).

### 1.1 Envelope fields

| Field | Type | Meaning |
|---|---|---|
| `envelope_version` | string, const | `"great-node-signed-receipt-v1"` |
| `issuer` | string, const | `"Great Node"` |
| `key_role` | string | Role of the signing key (live: `"SANDBOX_DEV"`) |
| `alg` | string, const | `"Ed25519"` |
| `kid` | string | Key id: `"sandbox-dev-"` + first 12 hex chars of SHA-256 of the 32-byte public key |
| `pubkey_hex` | string (64 hex) | Ed25519 public key |
| `signature_hex` | string (128 hex) | Ed25519 signature over the canonical signing_payload bytes |
| `signed_message_canonical_sha256` | string (64 hex) | SHA-256 of the canonical signing_payload bytes |
| `decision` | verdict | Copy of `receipt.verdict` |
| `payload_sha256` | string (64 hex) | SHA-256 of the canonical receipt bytes |
| `chain` | object | `{chain, chain_id, label, safe_address, block_number, block_hash}` |
| `policyHash` | string (64 hex) | SHA-256 of the frozen receipt schema file (Kit B `receipt_schema_v1.json`): `01477e3b78f88a1e1994f9fbeff6b30cca2d2fc25fb38f75c4215c86b61f7f59` |
| `receipt_ref` | object | `{receipt_id, receipt_sha256_file, receipt_sha256_field}` — the file hash is `payload_sha256`; the field hash is the receipt seal (§4) |
| `signing_payload` | object | The exact object that was signed (§1.3) |
| `receipt` | object | The receipt body (§1.2) |
| `signed_at_utc` | string (ISO 8601) | Envelope signing time |
| `cached`, `cache_block_number` | optional | Added by the serving layer when a block-pinned cached envelope is returned |

### 1.2 Receipt body fields

| Field | Meaning |
|---|---|
| `schema_version` | `"treaty-receipt-v1"` |
| `schema_sha256` | Same value as envelope `policyHash` |
| `receipt_kind` | `"diagnostic_exposure"` |
| `fee_usdc` | Fee charged for the read (0.0 for diagnostic receipts) |
| `finality` | `"latest"` or `"finalized"` — which block tag the pin used (v0.1.2) |
| `stapled_proofs` | Reserved array (v0.1.2); empty in current receipts |
| `non_collusion_root` | Reserved (v0.1.2); `null` in current receipts |
| `verdict` / `verdict_tag` | See §3 |
| `reasons` / `findings` | Machine-readable finding codes, e.g. `EXPOSURE_NO_ONCHAIN_TRANSACTION_GUARD`, `NOTE_ENABLED_MODULES_PRESENT:1`, `OFAC_SANCTION_BLOCK:<n>`, `REJECT_UNVERIFIED_DELEGATION`, `EXPOSURE_KNOWN_VENDOR_PROXY` |
| `generated_at_utc`, `generator` | Issuance time and generator string |
| `subject` | `{chain, chain_id, label, safe_address}` |
| `block` | `{number, hash, state_root, timestamp, timestamp_iso}` — the single pinned block the receipt is true at |
| `quorum` | `{method: "eth_getBlockByNumber", agreeing_rpcs[], k, n}` — k-of-n independent RPCs agreed on the pinned block (v0.1.2 hedged reader closes on the first 2 agreeing) |
| `usdc_coin_state` | `{token_address, paused, rescuer, zeppelin_os_impl, zeppelin_os_admin, eip1967_impl, eip1967_blind_spot_confirmed, mpt_account_proof_verified, mpt_storage_proofs_verified}` — coin control state read with Merkle-Patricia account/storage proofs against the pinned block's state root |
| `safe_audit` | `{safe_address, subject_kind, threshold, owner_count, owners[], modules[], delegated_owners, delegated_modules, eip7702_tiers, guard_present, guard_address, guard_slot_proof_verified, account_proof_verified, modules_next, safe_code_bytes, safe_code_class, safe_code_hash, findings}`; each owner/module entry is `{address, class, code_bytes, code_hash, eip7702_delegate, eip7702_tier, ofac_sanctioned}` |
| `ofac` | `{source, feed_sha256, feed_date_of_issue, feed_address_count, lazarus_ronin_in_feed, screened_addresses[], hits[]}` — sanctions screening against a hash-pinned OFAC SDN extract; the feed hash and issue date are recorded in every receipt |
| `pre_signing_guard` | `{checked, delegated_owner_found, delegated_module_found, sanctioned_owner_found, sanctioned_module_found, would_refuse, refusal_reason}` |
| `sec_17a3` | Books-and-records block (§5): `{transaction_hash_or_comparable_id, wallet_addresses[], smart_contract_addresses[], block_creation_timestamp, digital_token_identifier, crypto_asset_pair_and_amounts}` |
| `receipt_id` | `"receipt-"` + first 16 hex chars of the seal |
| `sha256` | The receipt seal (§4) |

### 1.3 signing_payload fields

`{issuer, key_role, receipt_ref, decision, payload_sha256, chain,
policyHash, schema_version, schema_sha256, merkle_leaf_hash,
agent_identity, control_state}` — the last three are reserved and `null`
in current receipts.

## 2. Canonicalisation

Canonical bytes are: JSON serialised with **keys sorted**, separators
`(",", ":")`, `ensure_ascii=False`, encoded UTF-8. This is the issuer's
`canonical_bytes()` and is reproduced byte-for-byte by `verify.py`.

## 3. Verdict vocabulary

| Verdict | Tag | Condition (deterministic, in code order) |
|---|---|---|
| `REJECT` | `vni:x-treaty:reject:ofac` | Any screened address is on the pinned OFAC feed |
| `REJECT` | `vni:x-treaty:reject:eip7702` | An owner/module carries an EIP-7702 delegation tier `REJECT_UNVERIFIED_DELEGATION` |
| `EXPOSURE_KNOWN_VENDOR_PROXY` | `vni:x-treaty:exposure:known-vendor-proxy` | Every delegation resolves to a verified known-vendor delegate |
| `EXPOSURE` | `vni:x-treaty:exposure:no-guard` | Subject is a Safe with no on-chain transaction guard |
| `PASS` | `vni:x-treaty:pass` | None of the above |

A receipt is a statement about **one address at one block**. It is not a
rating, an opinion, or a warranty, and it says nothing about any other block.

## 4. Seal and verification algorithm

1. `payload_sha256` = SHA-256 of the canonical **receipt** bytes. It must
   equal `envelope.payload_sha256`,
   `signing_payload.payload_sha256`, and
   `signing_payload.receipt_ref.receipt_sha256_file`.
2. **Seal:** copy the receipt, set
   `sec_17a3.transaction_hash_or_comparable_id` to `null`, remove
   `receipt_id` and `sha256`, canonicalise, SHA-256. The result must equal
   `receipt.sha256` and `receipt_ref.receipt_sha256_field`; `receipt_id`
   must equal `"receipt-" + seal[:16]`, and after sealing the issuer sets
   `sec_17a3.transaction_hash_or_comparable_id` to the seal.
3. `signed_message_canonical_sha256` = SHA-256 of the canonical
   **signing_payload** bytes.
4. **Ed25519:** `signature_hex` must verify under `pubkey_hex` over the
   canonical signing_payload bytes. `verify.py` does this with a
   pure-Python RFC 8032 implementation (standard library only) — PyNaCl is
   **not** required. (The issuer signs with PyNaCl/libsodium; both are the
   same deterministic RFC 8032 construction and cross-verify.)
5. **Consistency:** envelope `decision`, signing_payload `decision`, and
   receipt `verdict` agree; signing_payload `chain` block number/hash and
   subject address agree with the receipt body; `policyHash` agrees in all
   three places.

`verify.py` performs all five steps and exits 0 only if every check passes.

**Test record (Dec 11, 2026):** `verify.py` run against the recorded
fixture envelope `~/treaty-nhi/v4_sample_receipt.json` (GnosisDAO Safe,
block 26,602,930, kid `sandbox-dev-83fb95760a43`) — **10/10 checks PASS**,
exit 0, under both the test venv and bare system `python3`. A tampered copy
(verdict flipped to `PASS`) fails 4 checks and exits 1. The historical
receipt `receipt-a26d5103ade638d5` (live, block 26,604,533) cannot be run
through `verify.py` because its full envelope was never stored — only its
appendix scalar fields survive in the filed CFTC comment — so the fixture
envelope is the test vector. Note: the fixture was generated by the
v0.1.1-string generator and therefore lacks the three v0.1.2 receipt fields
(`finality`, `stapled_proofs`, `non_collusion_root`); `schema.json` marks
them required for v0.1.2 receipts, and `verify.py`'s hash/seal/signature
checks are independent of them.

## 5. Regulatory mapping (1:1)

| OCRS-1 element | 12 CFR Part 15 (OCC, GENIUS Act) | Notes |
|---|---|---|
| Whole receipt: block-pinned, quorum-read, hash-sealed, offline-verifiable evidence about a service provider's / issuer's control state | **§ 15.13(a)(7)** — an issuer must exercise due diligence in selecting service providers, require them by contract to implement appropriate measures, and monitor them, including reviewing "audits, summaries of test results, or other equivalent evaluations" | A receipt is exactly an "equivalent evaluation": dated (one block), sourced (quorum + feed hashes), and independently re-verifiable |
| `safe_audit.guard_*`, `owners[]`, `modules[]`, `eip7702_delegate/tier`, `pre_signing_guard` | **Subpart C** control provisions — continuous possession or control of reserve assets, **including private keys** | These fields record who can actually move funds at the pinned block: owners, threshold, guard slot (MPT-proven), modules, and any 0xef0100 delegation that leaves a single key in control |
| `usdc_coin_state.paused / rescuer / *_impl`, OFAC block with pinned `feed_sha256` + `feed_date_of_issue` | § 15.13(a)(7) monitoring, ongoing | Coin control state and sanctions screening are re-issued per block; the feed version is inside the signed record, so an examiner can tell exactly which list version a verdict used |

| OCRS-1 element | ERC-8549 (account-fact taxonomy) |
|---|---|
| `class: "EOA_CLEAN"`, `code_bytes: 0` | Empty account — classical EOA |
| `class: "EIP7702_DELEGATED"`, `code_bytes: 23`, code prefix `0xef0100` + `eip7702_delegate` | Delegated classical account (EIP-7702); still classical — the underlying key retains override power |
| `eip7702_tier: "REJECT_UNVERIFIED_DELEGATION"` / `"EXPOSURE_KNOWN_VENDOR_PROXY"` | The receipt's recorded classification of the delegation target |
| `class: "SMART_CONTRACT"` | Contract account (incl. Safe subjects and modules) |
| (roadmap, not in live receipts) `0xef0101` / EIP-7851 | ECDSA-disabled account class — proposed EIP, protocol-level only; not emitted by v0.1.2 |

| OCRS-1 element | ISO 20022 correspondence (field-level, for message construction) |
|---|---|
| `subject.safe_address`, `sec_17a3.wallet_addresses[]` | Account / wallet identification elements carried in **auth.067**-family account identification reporting |
| `sec_17a3.smart_contract_addresses[]`, `digital_token_identifier` (DTI) | Contract and token identification elements |
| `sec_17a3.transaction_hash_or_comparable_id` (= the seal), `block_creation_timestamp`, `crypto_asset_pair_and_amounts` | Comparable-id, timestamp, and amount elements carried in **auth.071**-family transaction/identification reporting |
| `receipt_id`, `block.hash`, `block.state_root` | Block-pinned provenance references |

The ISO 20022 rows are a field-level correspondence for building messages
from a receipt; OCRS-1 does not claim ISO certification of any kind.

## 6. Key lineage

Keys are published at `/.well-known/greatnode-keys.json` as a `keys[]`
array of `{kid, pubkey_hex, status: active|retired, effective_from_block,
note}`. A verifier should accept an envelope only if its `kid`/`pubkey_hex`
pair appears in the published keys document (active or retired — retired
keys stay published indefinitely so historical receipts remain verifiable).
Rotation is recorded in a signed rotation note naming the old and new kids.

## 7. What a receipt does not prove

- Nothing about any block other than the pinned one.
- Nothing about off-chain facts (who physically holds a key, corporate
  control, intent).
- The `0xef0101` (EIP-7851) class is a draft EIP and is not emitted.
- Balances are read at the pinned block and can move in the next block.
