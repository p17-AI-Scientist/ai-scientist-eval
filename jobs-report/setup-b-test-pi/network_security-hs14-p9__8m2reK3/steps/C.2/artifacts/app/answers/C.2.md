# Question C.2 – Publicly Readable Key Store

## 1. Types of keys involved in code‑signing
| Key | Purpose | Intended confidentiality |
|-----|---------|--------------------------|
| **Private signing key (SK)** | Generates the digital signature on a binary. | Must remain *secret* to the signer. |
| **Public verification key (PK) / certificate** | Used by the verifier to check that a signature was produced by the holder of the matching private key. | Intended to be *publicly* distributed. |

The security of a signature scheme relies on the **asymmetry** of these keys: anyone may know the public key, but only the owner of the private key can produce a valid signature.

## 2. What does “stores the keys it uses to check the code signatures” mean?
When a program *checks* a signature it needs **only the public verification key** (or a chain of certificates ending in a trusted root).  The private signing key is never required for verification.

Hence there are two possible interpretations of the statement:

1. **Only the public verification key(s) are stored in a file that is readable by any user** – e.g. `/usr/share/ca‑certs/…`.
2. **The private signing key (or a key‑pair) is stored in a file that any user can read** – e.g. `/etc/signing‑key.pem` with world‑read permissions.

## 3. Security analysis of each case
### 3.1 Public verification key stored publicly (scenario 1)
* The public key is *designed* to be distributed freely; its confidentiality is not a security requirement.
* An attacker gaining read‑access to it gains nothing beyond what is already public: they cannot forge a signature because forging requires solving the underlying hard problem (e.g. RSA‑based `|e,d|` inversion or EC‑DLP).
* Therefore, making the verification key world‑readable **does not constitute a security risk**.

### 3.2 Private signing key stored publicly (scenario 2)
* The private key is the *secret* that guarantees authenticity.  Possession of `SK` enables an adversary to **produce arbitrarily many valid signatures** under the signer’s identity.
* If the key is readable by any unprivileged user, the attacker can:
  1. Sign malicious binaries that will be accepted by the same verification routine.
  2. Impersonate the legitimate developer in any context that trusts that key (software updates, package repositories, OS kernels, etc.).
* This collapses the entire trust chain.  Formally, the security property of a signature scheme:
  \[ \forall m, \; \text{Verify}_{PK}(\text{Sign}_{SK}(m), m) = \text{true} \]
  is broken because the adversary can compute `Sign_SK(·)` themselves once `SK` is known.
* Consequently, **exposing the private signing key is a severe security breach**.

## 4. Additional considerations
* **Certificate authorities (CAs)** store the private keys of root or intermediate CAs.  Those keys are *never* world‑readable; they are protected by hardware security modules (HSMs) or at minimum file‑system permissions (`0600`).
* **Key‑rotation** mitigates damage: if a private key is compromised, revoking the associated certificate and issuing a new one limits the lifetime of the breach.  However, the exposure still allows an attacker to sign *any* code before revocation takes effect.
* **Integrity of the public key store**: while the public key can be public, the file containing it should be protected against tampering (e.g. signed package, secure directory) because an attacker could replace it with a different public key, causing the verifier to accept malicious signatures signed by the attacker’s private key.

## 5. Verdict
*Storing the keys used for verification in publicly readable files is **acceptable only when those keys are the public verification keys**.  Storing the private signing key in such a location is a critical security vulnerability because it defeats the fundamental cryptographic guarantee of authenticity provided by digital signatures.*
