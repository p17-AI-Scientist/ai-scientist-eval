# TLS – Keys in a Certificate Signing Request (CSR)

When you apply to a Certificate Authority (e.g., **CAsimple**) you generate a **Certificate Signing Request (CSR)**.  The CSR is a structured, signed data object (PKCS#10) that conveys the information the CA needs to issue a certificate.

## Keys that appear in a CSR
1. **Subject public key** – The CSR contains the **public portion** of the key pair that will ultimately be bound to the issued certificate.  It is encoded in the `subjectPublicKeyInfo` field (algorithm identifier + public‑key bits).
2. **Proof‑of‑possession signature** – The CSR must be signed with the **private key** that corresponds to the public key included above.  The signature proves to the CA that the requester actually controls the private key.  The private key itself is **never transmitted**; only the resulting digital signature appears in the `signatureAlgorithm` and `signature` fields.

## What is *not* part of the CSR
- The private key itself is never part of the CSR and must remain securely stored by the requester.
- Any auxiliary keys (e.g., a separate signing key for the CA) are unrelated to the CSR content.

## Summary
A CSR carries **one key pair**:
- The **public key** (included in clear text) that the CA will place in the issued certificate.
- The **private key** (used locally) to sign the CSR, proving ownership of the public key.  Only the resulting signature is sent; the private key stays private.

Thus, the only key material that travels to the CA is the **public key**; the **private key** is used only to generate the signature and is never sent.
