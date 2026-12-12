#!/usr/bin/env python3
"""OCRS-1 offline verifier — zero dependencies (Python 3 standard library only).

Verifies a Great Node signed receipt envelope (envelope_version
"great-node-signed-receipt-v1", receipt schema "treaty-receipt-v1")
completely offline:

  1. payload_sha256  == SHA-256 of the canonical receipt bytes
  2. receipt seal    == SHA-256 of the canonical receipt with
                        sec_17a3.transaction_hash_or_comparable_id nulled
                        and receipt_id / sha256 removed; receipt_id must be
                        "receipt-" + seal[:16]
  3. signed SHA      == SHA-256 of the canonical signing_payload bytes
  4. Ed25519         == signature_hex verifies under pubkey_hex over the
                        canonical signing_payload bytes (pure-Python
                        RFC 8032 verification below — no PyNaCl needed)
  5. consistency     == envelope decision / payload hash / chain block agree
                        with the receipt body

Canonical bytes: JSON, keys sorted, separators (",", ":"), UTF-8,
ensure_ascii=False — exactly as produced by the issuer.

Usage:  python3 verify.py <envelope.json>
Exit:   0 = every check passed, 1 = at least one check failed.
"""

import hashlib
import json
import sys


def canonical(obj) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False).encode("utf-8")


# --- Pure-Python Ed25519 verification (RFC 8032 reference mathematics) ---
_Q = 2 ** 255 - 19
_L = 2 ** 252 + 27742317777372353535851937790883648493


def _inv(x):
    return pow(x, _Q - 2, _Q)


_D = (-121665 * _inv(121666)) % _Q
_I = pow(2, (_Q - 1) // 4, _Q)


def _xrecover(y):
    xx = (y * y - 1) * _inv(_D * y * y + 1) % _Q
    x = pow(xx, (_Q + 3) // 8, _Q)
    if (x * x - xx) % _Q != 0:
        x = (x * _I) % _Q
    if x % 2 != 0:
        x = _Q - x
    return x


_BY = (4 * _inv(5)) % _Q
_B = [_xrecover(_BY) % _Q, _BY]


def _edwards(P, Q):
    x1, y1 = P
    x2, y2 = Q
    den = _inv(1 + _D * x1 * x2 * y1 * y2)
    x3 = (x1 * y2 + x2 * y1) * den % _Q
    den2 = _inv(1 - _D * x1 * x2 * y1 * y2)
    y3 = (y1 * y2 + x1 * x2) * den2 % _Q
    return [x3, y3]


def _scalarmult(P, e):
    if e == 0:
        return [0, 1]
    Q = _scalarmult(P, e // 2)
    Q = _edwards(Q, Q)
    if e & 1:
        Q = _edwards(Q, P)
    return Q


def _decode_point(s: bytes):
    if len(s) != 32:
        raise ValueError("point must be 32 bytes")
    y = int.from_bytes(s, "little") & ((1 << 255) - 1)
    sign = (s[31] >> 7) & 1
    x = _xrecover(y)
    if (x % 2 == 0) == bool(sign):  # x_0 bit must equal the sign bit
        x = _Q - x
    return [x, y]


def ed25519_verify(pubkey: bytes, message: bytes, signature: bytes) -> bool:
    if len(pubkey) != 32 or len(signature) != 64:
        return False
    try:
        R = _decode_point(signature[:32])
        A = _decode_point(pubkey)
    except Exception:
        return False
    s = int.from_bytes(signature[32:], "little")
    if s >= _L:
        return False
    h = int.from_bytes(hashlib.sha512(signature[:32] + pubkey + message).digest(),
                       "little") % _L
    return _scalarmult(_B, s) == _edwards(R, _scalarmult(A, h))


# --- Envelope checks -------------------------------------------------------

def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f"  ({detail})" if detail else ""))
    return bool(ok)


def main(argv):
    if len(argv) != 2:
        print("usage: python3 verify.py <envelope.json>")
        return 1
    with open(argv[1], "rb") as fh:
        envelope = json.load(fh)

    results = []
    receipt = envelope.get("receipt") or {}
    signing_payload = envelope.get("signing_payload") or {}

    results.append(check(
        "envelope_version is great-node-signed-receipt-v1",
        envelope.get("envelope_version") == "great-node-signed-receipt-v1",
        str(envelope.get("envelope_version"))))
    results.append(check("alg is Ed25519", envelope.get("alg") == "Ed25519"))

    # 1. payload hash over the canonical receipt bytes
    payload_sha = hashlib.sha256(canonical(receipt)).hexdigest()
    results.append(check(
        "payload_sha256 == sha256(canonical(receipt))",
        payload_sha == envelope.get("payload_sha256")
        and payload_sha == signing_payload.get("payload_sha256")
        and (signing_payload.get("receipt_ref") or {}).get("receipt_sha256_file") == payload_sha,
        payload_sha))

    # 2. receipt seal (v0.1.2 semantics; see README §4)
    sealed = json.loads(canonical(receipt))  # deep copy via canonical round-trip
    sec = sealed.get("sec_17a3")
    if isinstance(sec, dict):
        sec["transaction_hash_or_comparable_id"] = None
    sealed.pop("receipt_id", None)
    sealed.pop("sha256", None)
    seal = hashlib.sha256(canonical(sealed)).hexdigest()
    results.append(check(
        "receipt sha256 seal recomputes",
        seal == receipt.get("sha256")
        and (signing_payload.get("receipt_ref") or {}).get("receipt_sha256_field") == seal,
        seal))
    results.append(check(
        "receipt_id == receipt- + seal[:16]",
        receipt.get("receipt_id") == "receipt-" + seal[:16],
        str(receipt.get("receipt_id"))))

    # 3. signed-message hash
    msg = canonical(signing_payload)
    msg_sha = hashlib.sha256(msg).hexdigest()
    results.append(check(
        "signed_message_canonical_sha256 == sha256(canonical(signing_payload))",
        msg_sha == envelope.get("signed_message_canonical_sha256"), msg_sha))

    # 4. Ed25519 signature over the canonical signing_payload bytes
    try:
        pub = bytes.fromhex(envelope.get("pubkey_hex", ""))
        sig = bytes.fromhex(envelope.get("signature_hex", ""))
        sig_ok = ed25519_verify(pub, msg, sig)
    except Exception as exc:  # malformed hex etc.
        sig_ok = False
        print(f"      signature parse error: {exc}")
    results.append(check("Ed25519 signature verifies under pubkey_hex", sig_ok,
                         f"kid={envelope.get('kid')}"))

    # 5. cross-field consistency
    chain = signing_payload.get("chain") or {}
    block = receipt.get("block") or {}
    subject = receipt.get("subject") or {}
    results.append(check(
        "decision consistent (envelope == signing_payload == receipt.verdict)",
        envelope.get("decision") == signing_payload.get("decision") == receipt.get("verdict"),
        str(receipt.get("verdict"))))
    results.append(check(
        "chain/block consistent (signing_payload.chain == receipt block+subject)",
        chain.get("block_number") == block.get("number")
        and chain.get("block_hash") == block.get("hash")
        and chain.get("safe_address") == subject.get("safe_address")
        and chain.get("chain_id") == subject.get("chain_id"),
        f"block {block.get('number')}"))
    results.append(check(
        "policyHash consistent",
        envelope.get("policyHash") == signing_payload.get("policyHash") == receipt.get("schema_sha256"),
        str(envelope.get("policyHash"))))

    print("VERDICT:", "PASS — envelope verified offline" if all(results)
          else "FAIL — do not rely on this envelope")
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
