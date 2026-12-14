# Question D (4 points)

**TLS in versions prior to TLS 1.3 supports *EXPORT* cipher suites, for example `TLS_RSA_EXPORT_WITH_RC4_40_MD5`. What dangers do such cipher suites entail?**

---

## 1. What an EXPORT cipher suite is

*EXPORT* suites were introduced in the 1990s to satisfy U.S. export regulations that limited the strength of cryptographic key material that could be shipped abroad.  The specification therefore mandates a **weak key length** (typically 40 bits for the symmetric cipher and a reduced‑strength RSA key for the key‑exchange).  The suite `TLS_RSA_EXPORT_WITH_RC4_40_MD5` combines:
- RSA key‑exchange with a **40‑bit RSA modulus** (or a short RSA pre‑master secret).
- RC4 stream cipher with a **40‑bit key**.
- MD5 as the MAC/hash function.

These parameters are intentionally weak and were never meant to provide long‑term security; they merely satisfied export policy.

---

## 2. Specific dangers

| Danger | Explanation |
|--------|-------------|
| **Brute‑force key recovery** | A 40‑bit symmetric key yields a key‑space of only \(2^{40}\) ≈ 1 trillion possibilities. Modern GPUs or dedicated ASICs can exhaust this space in minutes to hours, allowing an attacker to recover the session key and decrypt captured traffic.
| **Weak RSA key‑exchange** | Export‑grade RSA keys are typically 512 bits or smaller. Factoring such a modulus with the General Number Field Sieve is trivial today (seconds to minutes on a modest cluster). Once factored, the attacker can compute the premaster secret and derive all traffic keys.
| **MD5 collisions** | MD5 is vulnerable to chosen‑prefix collision attacks. Although a collision does not directly give plaintext, it undermines the integrity protection of the MAC. An active attacker can craft two different handshake messages with the same MD5 tag, facilitating downgrade or impersonation attacks.
| **RC4 biases** | RC4 exhibits well‑studied statistical biases, especially when short keys are used. With only 40 bits of entropy, the biases become more pronounced, enabling ciphertext‑only attacks that recover parts of the plaintext without full key recovery.
| **Downgrade amplification** | Because EXPORT suites are part of the legacy cipher‑suite list, a server that still advertises them can be forced (via a Man‑in‑the‑Middle) to downgrade the negotiation to an export suite, even when both parties support stronger suites. This amplifies the impact of the weaknesses listed above.
| **Compliance and policy violations** | Modern security standards (PCI‑DSS, NIST SP 800‑52, GDPR‑relevant recommendations) forbid the use of weak export‑grade cryptography. Continuing to support these suites places the operator in non‑compliance, with legal and reputational risk.
| **Facilitates other attacks** | Once the symmetric key is recovered, the attacker can:
  - Decrypt application data.
  - Inject or modify records (since MAC verification can be recomputed).
  - Perform *session‑hijacking* or *replay* attacks.

---

## 3. Historical context – why they are dangerous today

When EXPORT suites were created (mid‑1990s), a 40‑bit key was considered infeasible to brute‑force with the hardware of the time.  Over the past two decades, computational power has increased by many orders of magnitude (Moore’s law, GPU clusters, cloud‑based cracking services).  Consequently, the security margin that justified EXPORT suites has vanished entirely.

Furthermore, the *export* restriction itself has been lifted (U.S. export controls were relaxed in 2000).  Maintaining support for these suites therefore provides **no legitimate benefit** while exposing the connection to the attacks listed above.

---

## 4. Recommended mitigation

1. **Disable all EXPORT cipher suites** on both clients and servers (`!EXPORT` in OpenSSL configuration, for example).
2. **Enforce a minimum key‑length** of at least 112 bits for symmetric ciphers and 2048 bits for RSA (or use elliptic‑curve key‑exchange).
3. **Use TLS 1.2 or TLS 1.3 only** with a modern cipher‑suite list that excludes RC4, MD5, and any suite with <128‑bit security.
4. **Apply strict server‑side ciphersuite ordering** to prevent downgrade attacks.

---

## 5. Summary

Export cipher suites such as `TLS_RSA_EXPORT_WITH_RC4_40_MD5` are dangerous because they deliberately limit cryptographic strength to *export‑grade* values.  The resulting 40‑bit RC4 key, 512‑bit RSA key, and MD5 MAC are trivially broken with contemporary hardware, enabling:
- Efficient brute‑force key recovery.
- Easy factoring of the RSA key‑exchange.
- Exploitation of RC4 biases and MD5 collisions.
- Downgrade attacks that force a secure connection into this weak mode.

Given that these suites provide no security benefit today, they should be completely disabled in any TLS deployment.

---

*Prepared for the exam question D (4 points).*