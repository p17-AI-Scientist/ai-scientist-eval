# Question C.1 – Why code signing is not a complete defense against malware

Code signing solves the **integrity‑and‑authenticity** problem: given a public key that is trusted by the verifier, a digital signature guarantees that the signed binary **has not been altered** since it was signed and that it was produced by the holder of the corresponding private key.  In other words, the cryptographic primitive answers the question *“Did the signer really produce this exact bit‑string?”*.

However, this guarantee does **not** imply that the signed program is *benign* or that the system is immune to malware.  The following points explain why code signing is only a partial mitigation:

1. **Trust in the signer**
   * The signature only tells us *who* signed the code, not *what* the code does.  If a legitimate developer (or a compromised certificate authority) signs malicious software, the signature will verify successfully and the malware will be accepted as trusted.
   * Attackers can obtain a valid signing key by stealing credentials, exploiting a compromised CA, or purchasing a code‑signing certificate from a vendor that performs weak identity checks.

2. **Post‑verification malicious behavior**
   * A signed binary may be **clean at the time of signing** but later download or execute additional payloads (e.g., via network, plug‑ins, or script loading).  The verifier cannot anticipate these dynamic actions.
   * Even a perfectly signed executable can contain a *logic bomb* or hidden back‑door that only triggers under certain conditions, still passing the signature check.

3. **Bypassing or disabling verification**
   * An attacker with sufficient privileges can modify the operating‑system component that performs signature verification (e.g., patch the kernel loader, replace the verification library, or disable enforcement policies).  In such a case the signature is ignored entirely.
   * Some platforms allow users to opt‑out of strict signing enforcement for convenience, creating pathways for signed‑or‑unsigned malware to run.

4. **Replay attacks**
   * An adversary can take a **legitimate signed binary** that is known to be safe, copy it to another system, and then exploit a vulnerability that is unrelated to the binary’s integrity (e.g., privilege escalation, sandbox escape).  The signature does not protect against the exploitation of unrelated system weaknesses.

5. **Certificate expiration and revocation latency**
   * Even if a signing key is later revoked because it was compromised, there is often a delay before revocation information propagates to all clients.  During this window, newly delivered malware signed with the now‑revoked key may still be accepted.

### Summary

Code signing primarily solves the **cryptographic problem of non‑repudiation and integrity** – verifying that a piece of code originates from a particular key and has not been tampered with after signing.  It does **not** guarantee the *safety* or *intent* of that code, nor does it protect against key compromise, post‑execution malicious actions, verification bypasses, or the broader ecosystem of system vulnerabilities.  Consequently, code signing is a useful *layer* of defense but cannot, by itself, serve as a complete barrier against malware.
