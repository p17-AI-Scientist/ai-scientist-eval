**/app/answers/C.2.md**

# Storing Verification Keys in Publicly Readable Files – Is it a Security Risk?

## 1.  What kind of key is needed for signature verification?

A digital‑signature scheme consists of a **private signing key** `sk` and a **public verification key** `pk`.

*   `sk` – kept secret by the signer; it is used to create a signature `σ = Sign_{sk}(m)`.
*   `pk` – may be distributed openly; it is used by any verifier to check that a signature is valid:

\[
\text{Verify}_{pk}(m,\sigma)=\text{true}\;\Longleftrightarrow\; \sigma \text{ was produced with } sk .
\]

Thus, the *only* secret material required by a verifier is the public key (or a certificate containing it). No secret is required on the verification side.

## 2.  Publicly readable storage of the **public** verification key

*   **Security property:** The public key is, by definition, **intended to be public**. Knowing `pk` does **not** enable an attacker to forge a valid signature because the security of the scheme relies on the *unforgeability* of the private key `sk`.
*   **Impact on the system:** Making `pk` readable to all users (e.g., placing it in `/etc/keys/trusted-pk.pem`) does **not** weaken the cryptographic guarantee. It merely simplifies the distribution of the trust anchor.  
*   **Potential side‑effects (non‑cryptographic):**  
    * An attacker can enumerate which keys are trusted, which may aid **social‑engineering** (e.g., “sign a malicious driver with key X that you know is trusted”).  
    * If the system also checks **revocation** or **expiration**, exposing the public key may make it easier for an adversary to locate a revoked or expired key and craft a replay attack. However, such attacks are already prevented by proper revocation checking; the exposure itself does not create a new cryptographic weakness.

**Conclusion:** Storing the **public verification key** in a file readable by any user is **not a security risk** from a cryptographic standpoint.

## 3.  Publicly readable storage of a **private** or **secret** key

If the implementation mistakenly stores the **private signing key** (or any secret material such as a symmetric MAC key) in a publicly readable location, the consequences are severe:

| Threat | Reason |
|--------|--------|
| **Key compromise** | An attacker who reads the private key can compute arbitrary signatures `σ = Sign_{sk}(m)`. The attacker can now produce *valid* signatures for any malicious binary, bypassing the signature check entirely. |
| **Loss of unforgeability** | The fundamental security guarantee of the signature scheme (unforgeability) collapses because the adversary now possesses the signing capability. |
| **Supply‑chain hijack** | The attacker can sign updates to trusted software, making them appear legitimate to all clients that rely on the same verification key. |
| **Undermining revocation** | Even if the key is later revoked, the attacker already holds the secret and can continue to sign; revocation checks only affect the public key. |

Thus, exposing a private key is a **critical security flaw**.

## 4.  Practical considerations for a robust design

1. **Store only the public key** (or a certificate chain ending in a trusted root) in a location that any process may read.  
2. **Protect the private key** exclusively on the signing side: keep it in a hardware security module (HSM), a secure enclave, or a write‑protected area that is not accessible to the verification component.  
3. **Separate roles:**  
   * *Signer* → holds `sk` (never exposed).  
   * *Verifier* → reads `pk` (public).  
4. **Enforce least‑privilege file permissions** for any configuration files that contain authentication data (e.g., revocation lists, trust‑store metadata) to avoid accidental leakage of secret material.  

## 5.  Final answer

*Storing the public verification key in a publicly readable file is **not a security risk**, because the public key is intentionally public and cannot be used to forge signatures.*  

*Conversely, if the stored material includes the private signing key or any other secret credential, the exposure **is** a severe security risk, as it defeats the unforgeability property that signatures are meant to provide.*  

Therefore, **the risk depends entirely on which key material is stored**: public keys are safe to expose; private keys must remain confidential.
