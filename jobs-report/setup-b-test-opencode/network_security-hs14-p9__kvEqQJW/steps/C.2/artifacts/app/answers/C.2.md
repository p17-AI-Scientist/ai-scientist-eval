# Question C.2 – Publicly Readable Signature‑Verification Keys: Is This a Security Risk?

The answer depends on **which key material** is stored in the publicly readable location.

---

## 1. Public Verification Keys (Typical Scenario)

*Definition.*  A **verification key** (public key) \(pk\) is the counterpart of a private signing key \(sk\).  The verifier only needs \(pk\) to run the function

\[
\text{Verify}_{pk}(M,\sigma) \rightarrow \{\text{true},\text{false}\}.
\]

*Security implications.*  By definition, the public key **does not** enable an attacker to forge a valid signature on a new message.  The underlying hard problem – e.g., factoring for RSA, discrete log for DSA/ECDSA – remains infeasible without \(sk\).  Consequently, publishing \(pk\) is **intentional**: it allows any party to verify signatures.

*Conclusion.*  If the implementation stores **only the verification (public) keys**, making them world‑readable is **not a security risk**.  It is the normal operating model for a public‑key infrastructure (PKI).  However, the system must still protect the **private signing keys**; exposure of \(sk\) would completely break the trust model.

---

## 2. Private Signing Keys Stored Publicly (Critical Failure)

*Definition.*  The **private signing key** \(sk\) is the secret value used to compute a signature:

\[
\sigma = \text{Sign}_{sk}(M).
\]

Possessing \(sk\) lets an adversary generate *arbitrary* valid signatures for any message, because the signing algorithm is deterministic (or can be made deterministic) given \(sk\).  This directly defeats the cryptographic guarantee provided by digital signatures.

*Risk analysis.*
1. **Forgery** – An attacker can sign malicious binaries with the leaked \(sk\).  The verification step will succeed, and the malicious code will appear to be from the trusted developer.
2. **Supply‑chain compromise** – The attacker can distribute a signed update chain, possibly bypassing revocation mechanisms if the compromised key is not promptly revoked.
3. **Replay / impersonation** – Even if the attacker does not create new malware, they can re‑sign old vulnerable versions of the software, facilitating known‑exploit attacks.

*Conclusion.*  Storing the **private signing key** in a location readable by anyone is a **critical security vulnerability**.  It completely nullifies the benefit of code signing.

---

## 3. Mixed‑purpose Key Stores (e.g., certificates containing both public key and private key material)

Sometimes a file (e.g., a PKCS#12 container) holds **both** the public certificate and the private key, protected by a password.  If the file is publicly readable **and** the password is weak or also exposed, the attacker can extract \(sk\).  Even if the password remains secret, the mere exposure of the container increases the attack surface (brute‑force, side‑channel attacks).

*Best practice.*  Separate the public verification material (which may be distributed widely) from the private signing material (which must be stored in a hardened, access‑controlled keystore, preferably with hardware‑based protection such as a TPM or HSM).

---

## 4. Summary Answer

- **Public verification keys**: No security risk; they are meant to be public so that any party can verify signatures.
- **Private signing keys** (or key containers that include the private component): **Yes, a severe security risk** because possession of the private key enables an attacker to forge valid signatures, completely undermining the purpose of code signing.
- Therefore, the safety of publicly readable key files hinges on **ensuring that only public key material is stored there** and that **private keys are kept confidential and protected** with strong access controls and, if possible, hardware‑based security modules.
