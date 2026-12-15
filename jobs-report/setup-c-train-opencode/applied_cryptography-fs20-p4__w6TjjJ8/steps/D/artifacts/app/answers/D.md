# Problem 4 – Question D

**TLS in versions prior to TLS 1.3 supports EXPORT cipher suites, for example `TLS_RSA_EXPORT_WITH_RC4_40_MD5`. What dangers do such cipher suites entail?**

---

## 1. Definition of EXPORT Cipher Suites

Export‑grade cipher suites were introduced in the 1990s to satisfy U.S. export‑control regulations that limited the strength of cryptography that could be shipped abroad.  They deliberately use **short‑key primitives** (e.g., 40‑bit symmetric keys, 512‑bit RSA keys) and often pair them with weak hash functions such as MD5.

## 2. Primary Security Risks

| Risk | Explanation |
|------|-------------|
| **Insufficient key entropy** | A 40‑bit symmetric key provides at most \(2^{40}\) possible values.  Modern hardware (GPU/ASIC clusters) can exhaust this key space in hours or less, making **brute‑force decryption** trivial. |
| **Weak public‑key parameters** | Export‑grade RSA keys were limited to 512‑bit modulus.  Factoring a 512‑bit RSA modulus is feasible with publicly available tools (e.g., the Number Field Sieve) in a matter of days on modest cloud resources, allowing an attacker to recover the premaster secret directly. |
| **Insecure hash function** | Suites such as `…_MD5` rely on MD5 for the MAC or the PRF.  MD5 suffers from **collision attacks** and pre‑image attacks that undermine the integrity guarantees of the TLS record MAC. |
| **Known‑plaintext & dictionary attacks** | Because the key space is tiny, an attacker can pre‑compute a table of ciphertext‑plaintext pairs (a *rainbow table*) for the RC4 keystream.  When the same key is reused (as in some TLS implementations), the attacker can recover the key instantly. |
| **Downgrade facilitation** | Export suites are deliberately low‑strength.  An active attacker can force a connection to fall back to an export suite (a *downgrade attack*), thereby weakening the security of an otherwise strong configuration. |
| **Lack of forward secrecy** | Export suites are often paired with RSA key‑exchange, which does not provide forward secrecy.  Compromise of the server’s export‑grade private key immediately compromises all past sessions that used the suite. |
| **Compatibility with modern attacks** | Many modern cryptanalytic attacks (e.g., *Logjam* for weak DH, *FREAK* for export RSA) specifically target export‑grade parameters, showing that they are **cryptographically broken** against contemporary adversaries. |

## 3. Concrete Example: `TLS_RSA_EXPORT_WITH_RC4_40_MD5`

1. **Key‑exchange** – RSA with a 512‑bit modulus.  Factoring this modulus yields the server’s private exponent, allowing the attacker to decrypt the 40‑bit premaster secret.
2. **Bulk encryption** – RC4 with a 40‑bit key.  The effective security is at most \(2^{40}\) and, because RC4 has known biases, the attack complexity can be reduced further.
3. **Integrity** – MD5 MAC.  MD5 collisions can be exploited to forge TLS records when the attacker can control parts of the plaintext.

Combining these three weaknesses means that an attacker who can intercept a handshake can:
* Factor the RSA modulus → obtain the session key.
* Brute‑force the 40‑bit RC4 key (or use pre‑computed tables) → decrypt application data.
* Forge or modify records using MD5 collisions → break integrity.

## 4. Historical Context vs. Modern Threat Model

When export suites were created, the assumption was that **computational power would remain limited** for foreign users.  Today, commodity GPUs and cloud‑based compute make the assumed security margin obsolete.  Consequently, the **risk model** has shifted from “acceptable for export” to “unacceptable for any deployment”.

## 5. Recommendation

All implementations of TLS 1.2 and earlier should **disable export cipher suites** (e.g., by removing them from the server’s `CipherSuite` list and configuring clients not to propose them).  TLS 1.3 removed support for them entirely, reflecting the consensus that they are no longer safe.

---

**In summary**, export cipher suites such as `TLS_RSA_EXPORT_WITH_RC4_40_MD5` are dangerous because they rely on deliberately weak keys and outdated cryptographic primitives, making them vulnerable to trivial brute‑force attacks, easy factoring of RSA keys, collision attacks on MD5, and facilitate downgrade attacks.  Their continued use compromises confidentiality, integrity, and forward secrecy, and therefore they must be disabled in any modern TLS deployment.
