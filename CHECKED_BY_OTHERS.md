# Checked by others

Our artifacts are meant to be checked by people who do not trust us. This page lists the independent runs of **our** artifacts that we know of: who ran what, at which published version, and what it gave, each linked to the runner's own report. A failure reported by someone else is listed the same way as a pass.

To add a row, report a run of anything in this repository (the OCRS-1 vectors, the verifier, the index data) in an issue, with the file hash, your setup, and the output. We add it with a link to your report.

| Date | Who | What of ours | Version | Result, as reported | Report |
|---|---|---|---|---|---|
| 2026-12-12 | Brennan Zambo (zambodotdev, AER-1) | `ocrs-1/vectors.json` — 9 vectors for shape `onchain-control-mpt-v1` | v1, sha256 `0c95ab34…d8` | 9 of 9 vectors land on their expected outcomes under his independent implementation of the envelope checks (canonical JSON, SHA-256 chain, Ed25519 with small-order key and R rejections applied before signature verification). Scope stated by the runner: the envelope verifies end to end; the verdict class rests on the issuer's MPT evaluation at the pinned block (`stapled_proofs` is empty in the live vector), so PASS and EXPOSURE are confirmed as the issuer's signed verdicts, not re-derived. One residual raised by the runner (UNRESOLVABLE on the class axis for uncompleted checks) was accepted and fixed in vectors v1.1. | [x402#4695](https://github.com/x402-foundation/x402/pull/4695) |

<!-- STAGED Dec 12, 2026 — publish with the PR reply, on Mike's tap. -->
