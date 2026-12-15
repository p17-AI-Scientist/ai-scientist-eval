# Problem 4 – Question D

**TLS in versions prior to TLS 1.3 supports EXPORT cipher suites, for example `TLS_RSA_EXPORT_WITH_RC4_40_MD5`. What dangers do such cipher suites entail?**

---

## 1. Definition of EXPORT suites

Export‑grade cipher suites were introduced in the mid‑1990s to satisfy U.S. export regulations that limited the strength of cryptography that could be shipped abroad.  An *EXPORT* suite deliberately restricts the **key length** of the symmetric cipher (often 40‑ or 56‑bit) and sometimes the hash algorithm (e.g., MD5).  The suite identifier encodes the whole construction, e.g.
```
TLS_RSA_EXPORT_WITH_RC4_40_MD5
|   |   |      |          |    |
|   |   |      |          |    └─ MAC algorithm (MD5)
|   |   |      |          └─ Symmetric cipher (RC4) with 40‑bit key
|   |   |      └─ Key‑exchange (RSA) – static RSA encrypted premaster secret
|   |   └─ Export flag – indicates reduced key sizes
|   └─ TLS version prefix
```
The fundamental weakness is the **reduced entropy** of the symmetric key.

## 2. Concrete dangers

| Danger | Explanation |
|--------|-------------|
| **Brute‑force key recovery** | A 40‑bit key space contains only 2⁴⁰ ≈ 1 trillion possibilities.  Modern hardware (GPUs, ASICs) can exhaust this space in seconds to minutes.  Once the attacker recovers the symmetric key, **confidentiality** of all application data encrypted with that suite is lost. |
| **Known‑plaintext attacks** | Export suites were often paired with weak stream ciphers (RC4) and weak hash functions (MD5).  RC4 suffers from key‑stream bias, and MD5 is vulnerable to collision attacks.  An attacker who can inject or observe known plaintext can accelerate key recovery beyond pure brute force. |
| **Downgrade attacks** | Servers that still advertise export suites can be coerced by an active adversary to select the weak suite even when the client originally offered stronger options.  The attacker initiates a normal handshake, then modifies the `ClientHello` (or suppresses higher‑grade suites) so the server picks the EXPORT suite.  This creates a *downgrade* from a strong configuration to a trivially breakable one (similar to the “FREAK” attack on RSA export suites). |
| **Key‑exchange weakness** | In many export suites the RSA encryption of the premaster secret uses **short RSA modulus** (e.g., 512 bits) or the *export* flag can also restrict the length of the encrypted premaster secret.  Short RSA keys are factorable with modern algorithms (e.g., GNFS) in feasible time, allowing an attacker to recover the premaster secret directly. |
| **Protocol‑level attacks** | Export suites enable attacks such as **FREAK** (Factoring RSA Export Keys) and **Logjam** (weak Diffie‑Hellman export parameters).  Although the example suite uses RSA, the same principle applies: the presence of any export‑grade parameters gives the attacker a foothold to break the connection without needing to compromise the full TLS machinery. |
| **Violation of forward secrecy** | Export suites are typically paired with **static RSA** key‑exchange, which does **not** provide Perfect Forward Secrecy.  If the server’s long‑term private key is compromised, all past sessions that used the export suite become decryptable. |
| **Compatibility and policy pitfalls** | Modern security policies explicitly forbid export suites.  If a server still enables them, it may inadvertently accept connections from legacy clients that would otherwise be rejected, expanding the attack surface. |

## 3. Why the danger persists even after the export restriction era

Even though export regulations have been lifted, many old TLS implementations continue to support these suites for backward compatibility.  An attacker can **probe** a server for support (e.g., by sending a `ClientHello` containing only an export suite).  If the server replies with a matching `ServerHello`, the attacker knows the server is vulnerable and can launch the attacks described above.

In practice, the most notorious real‑world exploits were:
- **FREAK (2015)** – exploited the fact that some browsers and servers still accepted RSA export ciphers, allowing an attacker to force a 512‑bit RSA key exchange and factor the modulus in a few hours.
- **Logjam (2015)** – exploited weak DH export parameters (≤ 512 bits) to downgrade a TLS connection and compute the shared secret.
Both attacks demonstrated that the mere *presence* of export suites in a server’s advertised list is a critical security flaw.

## 4. Summary of the dangers

1. **Cryptographic weakness** – drastically reduced key length leads to practical brute‑force attacks.
2. **Active downgrade vectors** – an adversary can force the connection to use the weak suite even when stronger suites are available.
3. **Associated algorithm flaws** – often paired with insecure ciphers (RC4) and hashes (MD5).
4. **Potential for factorisation of short RSA/DH parameters**, enabling recovery of the premaster secret.
5. **Lack of forward secrecy** – static RSA export suites expose past sessions if the server key is later compromised.
6. **Legacy compatibility risk** – supporting export suites expands the attack surface and violates modern security policies.

Consequently, modern TLS deployments (TLS 1.2 and especially TLS 1.3) **disable all export cipher suites** and, in TLS 1.3, completely removed them from the specification.
