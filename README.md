# Great Node — Public Proof Surface

Public, append-only artifacts for Great Node's OCRS-1 control-state verification:

- **`index.html`** — the OCRS-1 Public Control Index (also served at https://verify.greatnode.org/index): verified finalized-block receipts on top, sweep/RPC telemetry separated below. Strictly factual; no opinions.
- **`ocrs-1/`** — the OCRS-1 open specification, JSON Schema, and zero-dependency offline verifier (Apache-2.0).
- **`transparency/`** — the append-only transparency log: numbered snapshot seals (SHA-256 Merkle roots over signed receipt bundles), each timestamped via OpenTimestamps (Bitcoin). Entries are never edited after publication; corrections are new entries.

Receipts are signed under the current SANDBOX_DEV operational key (see the keys published at https://verify.greatnode.org/.well-known/greatnode-keys.json); the production signing key is provisioned at pilot onboarding (key ceremony).

Great Node provides deterministic cryptographic state-verification software and evidence; it is not an AICPA/PCAOB attest engagement and expresses no audit opinion.

Bastion Ascent Group DAO LLC
