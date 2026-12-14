# Question C.1: Why Code Signing Is Not a Complete Defense Against Malware

Code signing provides two cryptographic guarantees:

1. **Integrity** — the code has not been modified since it was signed.
2. **Authenticity** (non-repudiation) — the code was signed by the holder of a specific private key, which is cryptographically linked to a digital certificate identifying the signer.

These guarantees, however, do **not** extend to the content or behaviour of the program itself. Code signing is **not** a complete defense against malware for the following fundamental reasons.

---

## 1. Code Signing Attests to Provenance, Not Benignness

A digital signature answers the question *"Who wrote this code, and has it changed?"* but it does **not** answer the question *"Is this code safe?"* Any party — including a malicious actor — can obtain a code-signing certificate and sign their own malware. The signature will verify correctly, but the signed program can still be entirely malicious.

**Cryptographic perspective:** A code signature proves that for the signed message \( m \) and the signer's public key \( pk \), the verification equation holds:

\[
\textsf{Verify}(pk, \sigma, m) = 1
\]

where \( \sigma = \textsf{Sign}(sk, H(m)) \) is the signature produced with the private key \( sk \). The verification equation tells us nothing about the semantics of \( m \); it only tells us that \( m \) was signed by the holder of \( sk \) and has not been altered. A program \( m \) that opens a reverse shell is indistinguishable from a program \( m \) that prints "Hello, World!" from the signature's perspective.

---

## 2. Malicious Developers Can Legitimately Sign Malware

Code-signing certificates are issued by Certificate Authorities (CAs) after a vetting process that confirms the **identity of the applicant** — not the **benignity of their software**. A fraudster can:

- Register a legitimate-looking company or individual identity, obtain a code-signing certificate, and sign malware with it.
- Compromise or steal a legitimate certificate from an unwitting developer and sign their own malware with it.
- Use stolen code-signing certificates (e.g., from the Microsoft incident in 2020) to sign and distribute malware that appears to come from a trusted source.

In every case, the operating system or security software will verify the signature successfully and allow execution, even though the program is malicious.

---

## 3. Code Signing Cannot Prevent Runtime Exploits Within Legitimate Software

Even software from genuinely trustworthy developers may contain vulnerabilities (buffer overflows, use-after-free, logic bugs). These can be exploited by attackers to execute arbitrary code at runtime. Code signing does not mitigate this class of attacks because:

- The **signed code is the vehicle**, not the problem. The vulnerability exists *within* the signed program, and the signature vouches for the program's existence — not its correctness or absence of vulnerabilities.
- An attacker who exploits a vulnerability in signed software bypasses any need to inject or replace code; the trusted program executes the malicious payload directly.

---

## 4. Revocation and Time-Limited Certificates Create Practical Gaps

- A code-signing certificate can be **revoked** (e.g., if the private key is compromised), but not all systems enforce real-time revocation checking. Some will accept signatures even after revocation.
- Signatures are typically only verified **at load time** or **installation time**, not continuously during execution. Malware signed with a valid certificate can run freely once loaded, with no further cryptographic checks.

---

## Conclusion

Code signing solves the **integrity and authenticity** problems — it ensures that a program has not been tampered with and identifies its signer. It does **not** solve the **trustworthiness** problem — it cannot determine whether the code performs legitimate functions or malicious ones. Because anyone with a valid certificate can sign any code, and because the signature verifies only against cryptographic properties (not behavioural semantics), code signing alone is insufficient as a malware defense. It is best understood as a **layered** control that works alongside behaviour-based detection, least-privilege enforcement, and application allowlisting.
