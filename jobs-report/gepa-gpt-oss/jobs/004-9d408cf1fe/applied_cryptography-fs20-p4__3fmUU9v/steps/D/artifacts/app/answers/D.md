# Problem 4 – Question D

**Question:** *TLS in versions prior to TLS 1.3 supports EXPORT cipher suites, for example `TLS_RSA_EXPORT_WITH_RC4_40_MD5`. What dangers do such cipher suites entail?*

---

## 1. Definition of EXPORT Cipher Suites

Export cipher suites were introduced in the mid‑1990s to comply with U.S. export regulations that limited the strength of cryptographic keys that could be shipped abroad.  The regulations forced the use of **short‑key** algorithms (typically ≤ 40 bits for symmetric ciphers) and **weak hash functions**.  An example is:

```
TLS_RSA_EXPORT_WITH_RC4_40_MD5
```

* **Key‑exchange:** RSA (no restriction on the RSA key length, but the premaster secret is encrypted with the server’s public key).
* **Bulk cipher:** RC4 with a 40‑bit key.
* **MAC:** MD5 (produces a 128‑bit digest but is vulnerable to collisions).

## 2. Security Dangers

| Danger | Explanation |
|--------|-------------|
| **Insufficient key entropy** | A 40‑bit symmetric key provides at most 2⁴⁰ possible values.  Modern hardware can exhaust this key space in seconds to minutes (e.g., a GPU can try billions of keys per second).  This makes **brute‑force attacks** feasible, allowing an attacker to recover the bulk‑cipher key and decrypt the entire session.
| **Weak stream cipher (RC4)** | RC4 has known biases in its keystream, especially when used with short keys.  The combination of a short key and RC4 biases amplifies attacks such as the **RC4‑bias attack** (e.g., Fluhrer‑Mantin‑Shamir) that can recover plaintext without full key recovery.
| **Broken hash function (MD5)** | MD5 suffers from practical **collision attacks**; an attacker can craft two different messages that produce the same MAC.  In the TLS context this enables **message‑authentication forgery** and can be used to tamper with handshake messages or application data.
| **Lack of forward secrecy** | EXPORT suites are typically paired with **RSA key‑exchange** (as in the example).  The premaster secret is encrypted with the server’s long‑term RSA key.  If the server’s private RSA key is later compromised, all past sessions that used the EXPORT suite become decryptable (no forward secrecy).
| **Protocol‑level downgrade attacks** | Because EXPORT suites are still advertised (or may be forced by a malicious middlebox), an active attacker can perform a **downgrade attack**: intercept the `ClientHello`, strip stronger suites, and cause the server to select an EXPORT suite, thereby weakening the security of the whole connection.
| **Regulatory obsolescence** | Modern export regulations no longer require such weak suites, yet many older implementations continue to support them for legacy compatibility.  Their presence widens the attack surface for the reasons above.

## 3. Practical Exploits

1. **Brute‑Force of the 40‑bit RC4 key**
   * An attacker captures a TLS session that used an EXPORT suite.
   * Using the recorded ciphertext, the attacker performs an exhaustive key search over 2⁴⁰ possibilities.  With contemporary GPUs, this can be completed within hours.
2. **RC4‑bias plaintext recovery**
   * Even without full key recovery, the known biases of RC4‑40 can be exploited (e.g., the **FMS attack**) to recover parts of the plaintext when many encryptions of the same key are observed.
3. **MD5 collision for forged MACs**
   * By generating two different handshake fragments with the same MD5 digest, an attacker can substitute a fraudulent handshake message that will be accepted by the peer.
4. **Downgrade via `TLS_FALLBACK_SCSV` omission**
   * If a client does not send the fallback SCSV, a man‑in‑the‑middle can force the use of an EXPORT suite, opening the door to the attacks above.

## 4. Why Modern TLS Disallows EXPORT Suites

TLS 1.3 removed support for all EXPORT cipher suites.  The specification explicitly requires a **minimum security level** of 112 bits of security for the symmetric key (e.g., AES‑128‑GCM) and mandates AEAD constructions with strong hash functions (SHA‑256 or better).  This eliminates the entire class of vulnerabilities associated with short‑key, weak‑cipher EXPORT suites.

---

### Conclusion

Export cipher suites such as `TLS_RSA_EXPORT_WITH_RC4_40_MD5` are dangerous because they rely on **short symmetric keys**, **weak stream ciphers**, and **broken hash functions**.  These properties enable feasible brute‑force attacks, known‑plaintext attacks exploiting RC4 biases, MAC forgery through MD5 collisions, and make the connection vulnerable to downgrade attacks.  Consequently, they must be disabled in any modern TLS deployment, and TLS 1.3 completely removes them from the protocol.
