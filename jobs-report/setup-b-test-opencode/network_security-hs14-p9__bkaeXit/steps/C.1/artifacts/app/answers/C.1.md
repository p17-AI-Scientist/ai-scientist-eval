# Question C.1 – Why code signing is not a complete defense

Code signing solves the **cryptographic authentication problem**: it allows a verifier to be sure that the binary was produced by an entity that possesses the private key corresponding to a trusted public key, and that the binary has not been altered after signing (integrity).  In other words, a valid digital signature guarantees *who* signed the code **and** that the code has not been tampered with **after** the signature was generated.

However, these guarantees are **insufficient** to prevent malware for several independent reasons.

---

## 1. Trust is placed in the *signer*, not in the *behaviour*
* A signature only says “this was signed by **Key K**”.  It does **not** assert that the code is benign.  If an attacker obtains a legitimate key (see points 2‑4) they can sign arbitrary malicious payloads, and the verifier will accept them as authentic.

---

## 2. Private‑key compromise
* Private keys used for signing are often stored on developer workstations or build servers.  If an adversary steals the key (e.g., via phishing, malware, insider threat) they can produce arbitrarily signed malware.  The signature still verifies correctly, because the cryptographic problem (knowledge of the private key) is solved, but the trust assumption is violated.

---

## 3. Malicious or rogue Certificate Authorities (CAs)
* In the typical PKI model, a hierarchy of CAs vouches for the binding between a public key and an identity.  If a CA erroneously issues a certificate to an attacker, or if a CA is compromised, the attacker can obtain a *legitimate‑looking* code‑signing certificate and sign malware.  The verification process succeeds because the signature validates against a trusted root, but the underlying trust relationship is broken.

---

## 4. Legitimate software can be abused ("trusted‑but‑malicious")
* Even without a key breach, a legitimate developer may intentionally embed malicious functionality (e.g., a backdoor) and sign the binary.  The signature does not detect *intent*; it merely proves authorship.

---

## 5. Signature verification can be bypassed or disabled
* An operating system may allow users to disable signature enforcement (e.g., developer mode, legacy compatibility settings).  Malware can also load unsigned modules or execute code in memory without ever invoking the signature check (e.g., reflective injection).  Hence, the presence of a valid signature does not guarantee that *all* code executed on the system has been verified.

---

## 6. Replay / outdated binaries
* A signed binary is static; if a vulnerability is discovered in that version, an attacker can still distribute the *same* signed binary and exploit the flaw.  The signature verifies, but the code is still unsafe.

---

## 7. No protection against legitimate‑key misuse in supply‑chain attacks
* An attacker can compromise a build system, insert malicious code, and then sign the resulting binary with the legitimate key (a classic *software‑supply‑chain* attack).  The signature remains valid because the private key was used correctly, yet the delivered software is malicious.

---

## Summary

Code signing solves **authenticity** and **integrity**: it verifies that the holder of a private key produced the exact binary that is being executed.  It does **not** solve the problem of **trustworthiness of the code’s behavior**, nor does it protect against key compromise, rogue CAs, policy bypass, or supply‑chain manipulation.  Consequently, while code signing is a valuable layer in a defence‑in‑depth strategy, it cannot, by itself, prevent malware from being executed.
