# Question C.1 – Why code signing is not a complete defense

Code signing provides **authentication** and **integrity** of the binary that is being executed:

* The signer’s private key creates a digital signature on the program’s hash.
* A verifier, using the signer’s public key (or a trusted certificate chain), can be sure that the program originated from the claimed entity **and** that it has not been altered since signing.

The cryptographic problem solved by a digital signature is the **existential forgery problem** for a public‑key scheme: given a public key, it should be computationally infeasible for an attacker to produce a valid signature on a message that the legitimate private‑key holder has not signed.

### Why this does not stop all malware
1. **Compromise of the signing key** – If an attacker obtains the private signing key (through theft, insider threat, weak key protection, or side‑channel attacks) he can sign arbitrary malicious binaries.  The verification step will succeed because the signature is mathematically correct.
2. **Mis‑issued or stolen certificates** – A Certificate Authority may erroneously issue a certificate to an attacker, or an existing certificate may be revoked too late.  The system trusts the certificate chain, not the *intent* of the signer.
3. **Unsigned/legacy code execution** – Many environments allow execution of unsigned binaries (e.g., user‑land programs, scripts, or software installed without a trusted signer).  Malware can simply avoid signing and run under those policies.
4. **Run‑time modification / injection** – Even if the initial executable is signed, an attacker can modify the process after launch (DLL injection, memory patching, reflective loading).  The signature only covers the on‑disk file, not the in‑memory state.
5. **Social engineering and supply‑chain attacks** – An attacker may convince a legitimate developer to sign a malicious version (e.g., via compromised build servers).  The resulting signature is legitimate, yet the code is malicious.

### Summary
A digital signature solves the **authenticity/integrity** problem for a *static* artifact, but it does **not** guarantee that the code is *benign* or that the signing key remains uncompromised.  Consequently, code signing alone cannot be considered a complete defence against malware; it must be combined with runtime integrity checks, sandboxing, revocation mechanisms, and supply‑chain security.
