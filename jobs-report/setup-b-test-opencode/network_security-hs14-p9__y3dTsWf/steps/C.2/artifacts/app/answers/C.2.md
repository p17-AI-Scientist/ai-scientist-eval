# Question C.2: Security Risk of Publicly Readable Signature Verification Keys

## Short Answer

**No, this is not inherently a security risk** — provided the files are **readable** but **not writable** by attackers. The keys used to **check** (verify) code signatures are **public keys**, which are by design of public-key cryptography intended to be publicly available.

---

## Detailed Justification

### 1. Public Keys Are Meant to Be Public

In a public-key (asymmetric) signature scheme, the key pair consists of:

- A **private key** (\( sk \)), which must remain **secret** and is used to **create** signatures.
- A **public key** (\( pk \)), which is explicitly meant to be **public** and is used to **verify** signatures.

The security of the entire system rests on the computational infeasibility of deriving \( sk \) from \( pk \). Therefore, storing \( pk \) in publicly readable files is not only safe — it is **necessary**. Any entity that needs to verify a code signature must have access to the corresponding public key.

Formally, a signature scheme \( (\textsf{KeyGen}, \textsf{Sign}, \textsf{Verify}) \) satisfies:

\[
\textsf{Verify}(pk, \sigma, m) = 1 \iff \exists\, sk \text{ s.t. } \sigma = \textsf{Sign}(sk, H(m))
\]

The definition of \( pk \) inherently assumes public availability; the hardness assumption only requires that \( sk \) be secret.

### 2. What Would Be a Security Risk?

The risk arises if:

- **Private keys** are stored in publicly accessible files — this would allow an attacker to forge signatures.
- The publicly readable files are also **publicly writable** — an attacker could **replace** the legitimate public key with a key pair under their control. In that case, the attacker could:
  1. Generate their own key pair \( (sk_{\text{attacker}}, pk_{\text{attacker}}) \).
  2. Sign their own malware with \( sk_{\text{attacker}} \).
  3. Replace the stored \( pk \) with \( pk_{\text{attacker}} \).
  4. The verification would then succeed for the attacker's malware, because:

\[
\textsf{Verify}(pk_{\text{attacker}}, \sigma_{\text{attacker}}, m_{\text{malware}}) = 1
\]

This is not a problem of the public key being readable; it is a problem of the public key being **modifiable**. Read-only access is harmless.

### 3. Key Distribution and Trust

A subtle but related concern: if the public key files are obtained over an untrusted channel (e.g., downloaded from the Internet), a man-in-the-middle attacker could supply a **rogue public key** during the initial key provisioning. This is the classic key distribution problem in public-key cryptography. However, this is a general concern about **how the keys were initially obtained**, not a consequence of storing them in publicly readable files afterward. Mechanisms such as certificate pinning, out-of-band key verification, or a chain of trust (certificate authorities) are the appropriate mitigations.

---

## Conclusion

Storing **public keys** in publicly readable files is **not a security risk** in itself. Public keys are designed for public distribution, and the security of signature verification depends solely on keeping the **private keys** secret and the **integrity** of the public key files intact (i.e., preventing substitution). If the files are truly read-only for untrusted parties, no compromise occurs.
