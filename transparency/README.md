# OCRS Transparency Log — STAGED (Tier-1 gate: not yet published)

Append-only public log of Great Node snapshot seals. Rules:

1. Entries are numbered monotonically (`0001`, `0002`, …) and are never edited or deleted after publication — corrections are new entries that reference the entry they correct.
2. Each entry records only hashes (snapshot file SHA-256 + SHA-256 Merkle root over the snapshot's receipts and timeout certificates), the sequence number, and the sealing time. No keys, no funds, no personal data.
3. Every Merkle root is independently reproducible from the published snapshot using the stated method: leaf = sha256(canonical JSON of each artifact), leaves sorted ascending, parent = sha256(L||R) with the odd leaf duplicated.
4. Each root is additionally timestamped with OpenTimestamps (Bitcoin) so the seal's existence at time T does not depend on trusting this repository.

Publication target: public GitHub repository `ocrs-transparency-log` under the entity account. Publishing is an irreversible external action — Tier-1 gate under the Sovereign Autonomy Directive v1.0.
