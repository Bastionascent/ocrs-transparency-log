# Great Node — Signing Key Rotation Note (v0.1.2, Phase 3)

Date prepared: 2026-12-11 (America/Chicago)
Issuer: Great Node (Bastion Ascent Group DAO LLC)
Context: Phase 3 rainbow cutover from treaty-0.1.1 (deployment
lunar-fern, #1796961242480) to treaty-0.1.2. SETTLE_LIVE remains 0.

## Retired key
- kid: sandbox-dev-f023eb6a16f6
- pubkey_hex: cc799f30286bd3a30ee3cbc5ad8365bd8d61444046980198a9ce34696a3962b1
- status: retired at this rotation; remains published in the keys[]
  v2 document (via GREATNODE_RETIRED_KEYS_JSON) indefinitely so all
  receipts it signed — including receipt-a26d5103ade638d5 (GnosisDAO
  Safe, Ethereum block 26,604,533) — verify forever.
- NOTE: the retired key was a deploy-time throwaway generated inside
  the Akash deployment; its private key was never exported or
  retained, so this note cannot be countersigned by the old key.
  Lineage is carried by (a) continuous publication of the retired
  pubkey in keys[] v2 and (b) the Phase 4 Check 5b lineage
  assertion, which fails closed if the retired kid is missing.

## New active key
- kid: sandbox-dev-383357a2699e
- pubkey_hex: b1e9439c5cb3ff495470b4efd8cd6d8cea50b61190af82760ad9ebdb98136043
- status: active from the v0.1.2 deployment.
- effective block: 26609878 (first independently verified receipt
  under this kid — Phase 4 witness run 3, Check 5, Dec 11, 2026;
  the key was live from the v0.1.2 deployment earlier that day)
- key_role: SANDBOX_DEV (throwaway operational key; production key
  ceremony remains a separate, later gate)

## kid derivation (server convention, verify_safe.py)
kid = "sandbox-dev-" + sha256(raw pubkey bytes).hexdigest()[:12]
Verified against the retired key: sha256(cc799f30...62b1)[:12] =
f023eb6a16f6, matching the deployed kid sandbox-dev-f023eb6a16f6.

---
Countersignature: this note is signed by the NEW key above
(Ed25519, over the UTF-8 bytes of the note text preceding this
block), proving the rotation was issued by the holder of the new
operational key.
new-key signature_hex: 825fcc56cd76937e386aa8fab131c4e4484d28617be4be6b2c7ca0133d194c8b1e94df09663b55521c91b19539591a4af21f91f3cc298fcf500c1a94101a5301
