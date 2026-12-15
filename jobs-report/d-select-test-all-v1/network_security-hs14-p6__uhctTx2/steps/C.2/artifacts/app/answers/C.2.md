# Answer to Question C.2

When you request a certificate from a Certificate Authority (CA) – in this case **CAsimple** – you generate a **Certificate Signing Request (CSR)**.  The CSR is a PKCS#10 structure that contains two essential pieces of key‑related information:

1. **The Subject Public Key**
   * The CSR carries the *public* key that will be bound to the subject name in the issued certificate.  The key is encoded together with an **AlgorithmIdentifier** that specifies the key type (e.g., RSA, DSA, ECDSA, Ed25519) and any related parameters (modulus/exponent for RSA, curve OID for EC, etc.).
   * This public key is what the CA will place in the final X.509 certificate.  It allows anyone who trusts the CA to verify signatures made with the corresponding private key.

2. **The Signature of the CSR** (generated with the *private* key)
   * The CSR is signed using the *private* key that matches the public key included in the request.  The signature proves to the CA that the requester possesses the private key and therefore is authorized to obtain a certificate for the associated public key.
   * **Importantly, the private key itself is **never** transmitted**; only the signature over the CSR structure is sent.

### What key(s) are *part* of the CSR?
- **Public key** – required, encoded in the `subjectPublicKeyInfo` field; its type can be RSA, DSA, ECDSA, Ed25519, etc., depending on what you generated.
- **Private key** – **not** part of the CSR payload; it stays on the requestor’s side and is used only to create the CSR’s signature.

Thus, a CSR contains **exactly one key material component**, the **subject public key** (with its algorithm identifier).  The corresponding private key is used for signing but is never included in the request.

---
*Reasoning:* The PKCS#10 standard (RFC 2986) defines the CSR format. Its ASN.1 structure includes `subjectPublicKeyInfo` (the public key) and `signatureAlgorithm`/`signature` (the signature computed with the private key). No other key material is permitted.
