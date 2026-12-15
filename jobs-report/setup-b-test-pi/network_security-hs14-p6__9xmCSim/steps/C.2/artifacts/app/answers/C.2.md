# Certificate Signing Request (CSR) – Keys Involved

A Certificate Signing Request (CSR) is the data structure an applicant sends to a Certificate Authority (CA) such as **CAsimple** to obtain an X.509 certificate.  The CSR contains two distinct key‑related components:

1. **Subject Public Key**
   * The CSR includes the **public key** that will appear in the issued certificate.  It is encoded in the `subjectPublicKeyInfo` field of the PKCS#10 structure and is identified by its algorithm identifier (e.g., `rsaEncryption`, `id‑ecPublicKey`).
   * The type of this key (RSA, DSA, ECDSA, Ed25519, …) is chosen by the applicant and determines the algorithm that will later be used for TLS authentication or signing.
   * Only the **public** part is transmitted; the private key remains on the applicant’s host and will be used later to prove possession of the certificate.

2. **Signing Key (private part)**
   * The CSR itself must be **signed** to prove to the CA that the applicant controls the private counterpart of the public key included in the request.
   * The signature is generated with the **private key** that corresponds to the public key in the CSR (most implementations use the same key pair).  The signature algorithm identifier (e.g., `sha256WithRSAEncryption`, `ecdsaWithSHA256`) is also part of the CSR.
   * **Important:** the private key is **not** part of the CSR payload; only the resulting signature over the CSR’s data is sent.

### Summary of Key Types Present in a CSR
| Component | What is sent to the CA? | What stays private? |
|-----------|------------------------|---------------------|
| **Public key** (RSA/ECDSA/… ) | Yes – `subjectPublicKeyInfo` field | – |
| **Signature algorithm identifier** | Yes – indicates which private key algorithm was used for signing | – |
| **Signature value** (computed with the private key) | Yes – proves possession of the private key | The private key itself (used for signing) stays on the applicant’s machine |

Thus, the **type(s) of key(s)** that are part of your CSR are:
- The **public key** (of the chosen algorithm) that will be bound to the certificate.
- Implicitly, the **private key** of the same algorithm, which is used to sign the CSR (though the private key itself is never transmitted). 

The CA validates the signature using the supplied public key; if the verification succeeds, it knows the applicant possesses the corresponding private key and can safely issue a certificate containing that public key.

---
*References*: RFC 2986 (PKCS#10 Certificate Signing Request Syntax) and RFC 5280 (X.509 Public Key Infrastructure).