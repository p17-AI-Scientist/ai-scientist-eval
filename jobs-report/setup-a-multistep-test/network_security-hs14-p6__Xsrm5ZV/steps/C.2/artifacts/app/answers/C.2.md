**/app/answers/C.2.md**

```markdown
## Keys included in a Certificate‑Signing Request (CSR)

When you request a certificate from **CAsimple** you normally create a **PKCS#10** Certificate Signing Request.  
A PKCS#10 CSR consists of three logical parts:

1. **Subject Distinguished Name (DN)** – the meta‑data you supplied (CN, O, C, etc.).  
2. **Subject Public Key Info (SPKI)** – the **public key** that will appear in the final X.509 certificate.  
3. **Signature** – a digital signature over the concatenation of the DN and the SPKI, computed with the **private key** that corresponds to the public key in (2).

Hence the *type(s) of key* that are part of the CSR are:

| Key type | Role in the CSR |
|----------|-----------------|
| **Public key** (e.g., RSA‑2048, ECDSA‑P‑256, Ed25519, …) | Embedded in the *SubjectPublicKeyInfo* field; this is the key that the CA will place in the certificate. |
| **Private key** (the same algorithm as the public key) | **Not transmitted** in clear, but used locally to compute the signature that authenticates the request. The signature proves to the CA that the requester possesses the matching private key. |

### Why both keys matter

* The **public key** is needed by the CA to bind the requested identity to a cryptographic credential that clients will later use (e.g., for TLS).  
* The **private key** never leaves the requester; it is only used to sign the CSR. The CA verifies the signature with the supplied public key. Successful verification guarantees **key‑ownership proof** – the CA can be confident that the applicant controls the private key associated with the public key it will certify.

Therefore, a CSR carries **one public key** (the one to be certified) and a **cryptographic proof of possession** generated with the corresponding private key. No other keys are part of the request.
