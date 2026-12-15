# Problem 4 – Question D

**TLS‑pre‑1.3 EXPORT cipher suites (e.g., `TLS_RSA_EXPORT_WITH_RC4_40_MD5`) – what dangers do they entail?**

---

## 1. Definition of EXPORT Suites

In the 1990s the United States imposed export‑control limits on the strength of cryptographic software that could be shipped abroad.  TLS therefore defined *EXPORT* cipher suites that deliberately **reduce the strength of one or more cryptographic components**:
- **Key‑exchange** limited to a small RSA modulus (often 512 bits) or very short Diffie‑Hellman parameters.
- **Symmetric encryption** limited to a short‑key algorithm (e.g., RC4 with a 40‑bit key, 3DES with 40‑bit keys, or DES‑CBC‑40).
- **MAC** often uses the weak hash function MD5.

A typical example, `TLS_RSA_EXPORT_WITH_RC4_40_MD5`, therefore uses:
- RSA key‑exchange with a **≤ 512‑bit public key**;
- RC4 stream cipher with a **40‑bit symmetric key**;
- HMAC‑MD5 for integrity.

These restrictions are *artificial*; the same algorithmic constructions are available with stronger keys, but the EXPORT suites deliberately downgrade them.

---

## 2. Cryptographic Weaknesses and Their Consequences

### 2.1 Small Key‑Exchange Modulus → Easy Factoring
- A 512‑bit RSA modulus can be factored with modern commodity hardware (sub‑hour to a few days using the General Number Field Sieve).  Once the private exponent is recovered, an attacker can **decrypt the pre‑master secret** and consequently derive the master secret and all traffic keys.
- The same applies to short DH parameters (e.g., 512‑bit groups).  The discrete‑log problem in such groups is trivial for modern computers.
- Hence the *confidentiality* of the entire session collapses as soon as the public key is observed.

### 2.2 Short Symmetric Keys → Brute‑Force Encryption/Decryption
- A 40‑bit key space contains only \(2^{40}\) possibilities (≈ 1 trillion).  At a modest 1 Gbps exhaustive‑search rate, the entire space can be traversed in **≈ 2 seconds** on a modest GPU cluster.  Even with more realistic attack rates (e.g., 10⁸ keys per second), the key can be recovered in a few minutes to hours.
- For stream ciphers such as RC4, a recovered key immediately yields the keystream and thus the plaintext for *any* record encrypted under that key.

### 2.3 Weak MAC (MD5) → Collision and Length‑Extension Attacks
- MD5 is vulnerable to **collision attacks**; an adversary can construct two distinct messages that produce the same MD5 hash.  In a TLS record the MAC is HMAC‑MD5, which mitigates some collisions but still suffers from **length‑extension** and reduced pre‑image resistance compared to SHA‑256.  This weakens *integrity* guarantees.

### 2.4 RC4 Biases → Distinguishing Attacks
- RC4 exhibits **biased output bytes** early in the keystream.  When combined with a short key, these biases become exploitable.  Practical attacks (e.g., the “RC4 bias attack” against TLS) can recover portions of plaintext after observing **hundreds of thousands** of ciphertexts, which is realistic for long‑lived HTTPS connections.

## 3. Protocol‑Level Dangers

### 3.1 Downgrade Attacks
- Because EXPORT suites are *supported* (even if rarely advertised), a malicious active network attacker can **force a client and server to fall back** to an EXPORT suite using a *cipher‑suite downgrade* (e.g., TLS 1.0 fallback or “Truncation” attacks).  The attacker manipulates the `ClientHello` to remove strong suites or adds a fabricated `ServerHello` offering an EXPORT suite.  If the peers accept, the connection is immediately weakened.

### 3.2 Compatibility Traps
- Some implementations (especially older browsers) *prefer* EXPORT suites when they appear early in the list, or they automatically enable them in “compatibility” mode.  This leads to **unintentional exposure** even when the user or administrator thinks a strong cipher is in use.

### 3.3 Export‑Related Policy Violations
- Modern compliance standards (PCI‑DSS, NIST SP 800‑52) forbid the use of keys smaller than 112 bits.  Export suites, by definition, violate these policies, meaning any deployment that accidentally enables them is *non‑compliant* and may incur legal or financial penalties.

---

## 4. Real‑World Impact
- The infamous **“FREAK” attack** (2015) exploited the fact that many servers still supported RSA export keys (1024‑bit, historically considered export‑grade).  An attacker forced the client to accept a weak 512‑bit export RSA key, factored it, and recovered the session keys.
- The **“Logjam” attack** (2015) leveraged export‑grade DH parameters (512 bits) similarly, breaking confidentiality for many TLS 1.2 connections.
- Both attacks demonstrated that *the presence* of EXPORT suites, even if not actively selected by honest parties, provides a *cryptographic back‑door* that can be triggered by an active adversary.

---

## 5. Conclusion

Export cipher suites deliberately weaken **all three TLS security goals**:
1. **Confidentiality** – broken by short RSA/DH keys and 40‑bit symmetric keys that are trivially brute‑forced.
2. **Integrity** – weakened by the use of MD5 and RC4 biases.
3. **Authentication** – compromised indirectly because once the key‑exchange is broken the attacker can impersonate either side.

Because the weakness is *structural* and not merely a matter of computational cost, such suites are **dangerous**: they provide a feasible, low‑cost avenue for an active attacker to downgrade a TLS session and recover the protected data.  Consequently, all modern TLS implementations **disable** export suites by default and the TLS 1.3 specification *removes* them entirely.
