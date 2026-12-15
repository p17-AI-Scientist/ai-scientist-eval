**Answer – C.2**

When you request a certificate from *CAsimple* you generate a **Certificate Signing Request (CSR)** according to PKCS‑#10.  
A CSR consists of three logical parts:

1. **Subject (metadata)** – the distinguished name (CN, O, …) that identifies the entity.  
2. **SubjectPublicKeyInfo** – the *public* key together with an algorithm identifier.  
3. **Signature** – a digital signature over the preceding two parts, created with the *private* key that corresponds to the public key in the CSR.

Hence, the **only key material that is actually transmitted to the CA** is the **public key** (together with the algorithm identifier, e.g. `rsaEncryption`, `id‑ecPublicKey`, `ed25519`).  

The private key is never sent to the CA; it remains on the requester’s side and is used solely to compute the signature that authenticates the CSR. The CA verifies this signature to be sure that the applicant indeed holds the private key matching the public key in the request.

Consequently, the type(s) of key(s) that appear in a CSR are:

| Component | Key type included in the CSR | Details |
|-----------|-----------------------------|---------|
| **Public key** | **RSA, EC (e.g., P‑256, P‑384), DSA, EdDSA, …** – whichever algorithm you chose when generating the key pair. | Encoded as a `SubjectPublicKeyInfo` structure containing the algorithm OID and the public‑key bit string. |
| **Private key** | *Not* included. | Used locally to sign the CSR; the CA only sees the resulting signature (a cryptographic proof that the requester possesses the private key). |

In summary, a CSR carries **one public key** (of the algorithm you selected) and a signature generated with the matching private key, but the private key itself is never part of the request sent to the CA.
