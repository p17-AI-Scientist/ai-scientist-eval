**Answer to Question C.2**  

The security of a signature‑based execution guard depends on **who holds which part of the key pair**.

| Key material | Intended use in a verifier | Should be public? | Consequence of being publicly readable |
|--------------|----------------------------|-------------------|----------------------------------------|
| **Public verification key** (or certificate) | Used only to *verify* a digital signature on the executable. | **Yes** – by definition the public key can be distributed openly. | No direct security loss. An attacker who knows the public key can only verify signatures; they cannot create a valid signature for new malware unless they also have the corresponding private key. |
| **Private signing key** (or any secret used to generate signatures) | Used *only* by the trusted developer to *sign* his binaries. | **No** – must be kept secret. | If the private key were stored in a world‑readable file, any attacker could read it, produce arbitrarily many signatures that appear authentic, and thereby bypass the guard entirely. This would completely defeat the defense. |

Hence, whether the practice is a security risk depends on **which key(s)** are stored in the publicly readable files.

---

### 1. Storing the **public verification key** (or a certificate chain)

* The verifier needs the public key to check signatures.  
* The public key can be freely distributed; its confidentiality is not required for security.  
* An attacker learning the public key gains nothing beyond the ability to *verify* signatures that they could not have generated.  

**Conclusion:** Storing only the public verification key in a world‑readable location is **not a security risk**.

---

### 2. Storing the **private signing key** (or any secret material)

* The private key is the solution to the cryptographic problem solved by signatures: **producing a valid signature** that will be accepted by the verifier.  
* If the private key is exposed, an attacker can sign malicious binaries, and the verifier will accept them as legitimate.  
* Even if the verification code itself is correct, the overall system collapses because the trust anchor is compromised.  

**Conclusion:** Storing the private signing key (or any secret needed to create signatures) in a publicly readable file is a **critical security vulnerability**.

---

### 3. Storing a *reference* to the verification key (e.g., a path that can be altered)

Even when only the public key is intended to be public, placing the *key file* in a writable location that any user can replace creates a **integrity risk**:

* An attacker could replace the trusted public key with their own key pair.  
* Subsequent malicious binaries signed with the attacker‑controlled private key would then verify successfully.  

Thus, the **file must be read‑only for untrusted users** (e.g., owned by root and permission 0444). The fact that the content is public is fine, but the ability to *modify* the file undermines trust.

---

## Overall Answer

- If the implementation stores **only the public verification key** (or a certificate chain) in a publicly readable file and the file cannot be altered by untrusted users, this is **not a security risk**; it is the intended deployment model for signature verification.  

- If the implementation stores **any secret material**, most notably the **private signing key**, then exposing it publicly destroys the security guarantees of code‑signing and constitutes a severe security flaw.  

- Even with a public verification key, the file must be protected against tampering; otherwise an attacker could substitute their own key and defeat the system.  

Therefore, the safety of making the key files publicly readable hinges on the **type of key** stored and the **integrity protection** applied to those files.
