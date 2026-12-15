# Question C.2 — Keys in a Certificate Signing Request (CSR)

## Answer

A Certificate Signing Request (CSR) submitted to the CA **CAsimple** contains the following key material:

### The subject's public key

The **only** key that is part of the CSR itself is the **applicant's public key**. Specifically:

- The CSR carries the **subject's (applicant's) public key**, together with the key's algorithm parameters and encoding (e.g., an RSA or ECDSA public key in SubjectPublicKeyInfo format as defined in RFC 5280 / ITU-T X.690).
- This public key is the one the CA will embed into the issued certificate under the *Subject Public Key Info* field.

### Keys *not* included in the CSR (for completeness)

- The **corresponding private key** is **never** part of the CSR. It remains solely with the applicant and must never be transmitted. The private key is used to create the digital signature that authenticates the CSR, but the key material itself is not included.
- Any CA's keys are not part of the CSR; they reside on the CA side.

### Why the public key (and not the private key) is in the CSR

The CSR is formally defined by RFC 2986 (PKCS#10) and RFC 7468. Its structure includes:

1. **A tbsCertRequest** (to-be-signed certificate request) containing:
   - The **subject's Distinguished Name** (metadata: CN, O, OU, C, etc.).
   - The **SubjectPublicKeyInfo** — i.e., the **public key** and its algorithm identifier.
2. A **signature algorithm** identifier.
3. A **digital signature** over the tbsCertRequest, computed by the applicant using their **private key**.

The purpose of this signature is to prove **key possession**: the CA can later verify (indirectly) that the requester actually holds the private key corresponding to the public key being submitted. However, the private key itself is never revealed.

### Conclusion

The type of key that is part of the Certificate Signing Request is:

> **The applicant's public key** (in SubjectPublicKeyInfo format).

No other keys — not the private key, not any CA key — are included in the CSR.
