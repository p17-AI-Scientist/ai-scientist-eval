# Problem 4 – Dangers of EXPORT Cipher Suites (pre‑TLS 1.3)

**Question D (4 points)** – *TLS in versions prior to TLS 1.3 supports EXPORT cipher suites, for example `TLS_RSA_EXPORT_WITH_RC4_40_MD5`.  What dangers do such cipher suites entail?*

---

## 1. Definition of EXPORT Cipher Suites

Export cipher suites were introduced in the mid‑1990s to satisfy United States export‑control regulations (the *export‑grade* cryptography requirement).  The regulation limited the strength of symmetric keys exported from the US to **≤ 40 bits** (later 56 bits for DES).  An *EXPORT* suite therefore uses:
- A **weak symmetric encryption algorithm** (e.g., RC4‑40, DES‑56, 3DES‑112) whose key space is at most 2^40.
- Often a **weak hash** (MD5) for the MAC.
- A **public‑key algorithm** (RSA) without export restrictions; however the premaster secret is *truncated* to 40 bits before being RSA‑encrypted.

The example `TLS_RSA_EXPORT_WITH_RC4_40_MD5` therefore comprises:
- RSA key‑exchange (server authenticates with RSA, client encrypts a 40‑bit premaster secret).
- RC4 stream cipher with a 40‑bit key for bulk encryption.
- MD5 as the MAC.

## 2. Cryptographic Weaknesses

### 2.1. Small Key Space → Brute‑Force Feasibility
A 40‑bit key yields a key space of only `2^40 ≈ 1.1×10^12` possibilities.  Modern GPUs and ASICs can exhaust this space within hours or even minutes.  An eavesdropper who records a TLS session can perform an offline exhaustive search over the symmetric key or the truncated premaster secret, recover the master secret, and then decrypt all application data.

### 2.2. Weak MAC (MD5)
MD5 has known **collision** vulnerabilities and a relatively small output size (128 bits).  While a collision alone does not directly break HMAC‑MD5, the reduced security margin combined with a weak key makes *length‑extension* and *birthday* attacks more practical, especially when the attacker already possesses the MAC key after breaking the 40‑bit encryption.

### 2.3. Lack of Forward Secrecy
EXPORT suites that use **RSA key exchange** do not provide forward secrecy.  The RSA private key of the server can decrypt the *export‑grade* premaster secret directly (once the weak key is recovered).  Consequently, compromising the server’s RSA key enables decryption of all past sessions that used the same EXPORT suite, even if the server later removes the suite from its configuration.

### 2.4. Stream‑Cipher Weakness (RC4)
RC4 has biases in its early keystream bytes; with a short key (40 bits) these biases are amplified, facilitating **statistical attacks** that recover plaintext bytes without brute‑forcing the full key.

## 3. Operational Risks

| Risk | Description |
|------|-------------|
| **Passive Eavesdropping** | An attacker who merely records traffic can decrypt it offline once the 40‑bit key is recovered.
| **Active Downgrade** | A client that supports both strong and EXPORT suites can be forced (by a man‑in‑the‑middle) to use the EXPORT suite, because the server advertises it for legacy compatibility.  The attacker then exploits the weak suite.
| **Regulatory Irrelevance** | The original export‑control rationale is obsolete; leaving these suites enabled only weakens security without any benefit.
| **Compatibility Trap** | Legacy clients may request an EXPORT suite; if a server does not disable them, it may inadvertently negotiate a weak suite with a modern client that still lists it for backward compatibility.

## 4. Real‑World Attacks Demonstrating the Danger
- **FREAK (2015)** – Demonstrated that many modern servers still honored the *export* flag for RSA key exchange, allowing an attacker to force a 512‑bit RSA key (effectively an export‑grade key) and break the session.
- **Logjam (2015)** – Showed that **DHE_EXPORT** suites with 512‑bit DH parameters could be broken by a precomputation attack, enabling decryption of large numbers of sessions.

Both attacks illustrate that *export* suites are a practical attack surface, not merely a theoretical weakness.

## 5. Conclusion

EXPORT cipher suites endanger TLS in several ways:
1. **Insufficient key entropy** makes exhaustive key search trivial.
2. **Weak MAC and stream‑cipher algorithms** expose additional cryptanalytic avenues.
3. **Absence of forward secrecy** means a compromised RSA private key reveals all past traffic.
4. **Downgrade vectors** permit active attackers to force their use, turning a secure connection into a vulnerable one.

Because these suites provide no security benefit today, they must be disabled in any modern TLS deployment (and have been removed entirely from TLS 1.3).

---

*Answer written in Markdown, with rigorous justification suitable for a university‑level Applied Cryptography exam.*