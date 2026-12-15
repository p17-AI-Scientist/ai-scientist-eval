# Question D – Dangers of EXPORT Cipher Suites in TLS

## 1. Historical Background: What Are EXPORT Cipher Suites?

EXPORT cipher suites are a class of deliberately weakened cryptographic algorithms that were introduced in the mid-1990s in response to U.S. government export restrictions on strong cryptography. At the time, U.S. law classified cryptographic software with key lengths above 40 bits as a "munition" and required a license for export. To allow U.S. companies to export TLS-enabled software internationally, the government permitted an exception for "export-grade" cryptography with severely limited key sizes.

The resulting cipher suites — such as `TLS_RSA_EXPORT_WITH_RC4_40_MD5` and `TLS_RSA_EXPORT_WITH_RC2_CBC_40_MD5` — used:

- **Key lengths of only 40 bits** (or, in some variants, 56 bits for DES-EDH_EXPORT).
- **Weak ciphers** such as RC4 (a flawed stream cipher) and RC2 (a block cipher with small effective key size).
- **Weak hash functions** such as MD5 for both the MAC and the key exchange.

Although the export restrictions were relaxed and ultimately lifted (the U.S. eliminated most export controls on cryptography in 2000), these cipher suites remained in TLS implementations for backward compatibility, creating a persistent and severe security risk.

---

## 2. Fundamental Danger: Extremely Short Key Length

The most critical weakness of EXPORT cipher suites is their **40-bit symmetric key length**. This is catastrophically insecure by any modern standard.

### 2a. Brute-Force Feasibility

A 40-bit key space contains only $2^{40} \approx 1.1 \times 10^{12}$ (about one trillion) possible keys. This can be exhaustively searched in seconds to minutes using:

- A modern multi-GPU workstation (e.g., with several NVIDIA A100 or RTX 4090 GPUs) can perform billions of decryption attempts per second.
- Custom hardware (FPGA or ASIC) can test even more keys in parallel.

For comparison, TLS 1.2 and 1.3 mandate a minimum of 128-bit keys for AES, giving a key space of $2^{128}$, which is computationally infeasible to brute-force even with all of Earth's computing resources over the lifetime of the universe.

The ratio between the two key spaces is $2^{128} / 2^{40} = 2^{88}$, meaning the EXPORT key space is $2^{88}$ times smaller — a factor of approximately $3 \times 10^{26}$ — making EXPORT brute-force trivially feasible while AES-128 brute-force is effectively impossible.

### 2b. Precomputation and Rainbow Tables

For symmetric ciphers with fixed or predictable parameters, an attacker can precompute lookup tables (or rainbow tables) for all $2^{40}$ possible keys. Once the precomputation is done, any captured ciphertext can be decrypted almost instantaneously, regardless of the target.

---

## 3. The FREAK Attack (Factoring RSA EXPORT)

One of the most well-known and devastating attacks exploiting EXPORT ciphers is **FREAK** (Factoring RSA EXPORT, CVE-2015-0204).

### Mechanism

In the EXPORT cipher suites that use RSA key transport (e.g., `TLS_RSA_EXPORT_WITH_RC4_40_MD5`), the client's `ClientKeyExchange` message contains a **pre-master secret encrypted with the server's RSA public key**. In EXPORT mode, the RSA key size is also reduced to **512 bits**.

A 512-bit RSA modulus can be factored using the General Number Field Sieve (GNFS) in a matter of **minutes to hours** on a moderate cluster of machines — or in hours on a single modern machine. Once the attacker factors the server's 512-bit RSA modulus, they can derive the private key and decrypt the pre-master secret.

With the pre-master secret, the attacker can derive the full session keys (via the PRF combined with the ClientRandom and ServerRandom values), and therefore decrypt the entire session in real time.

### Why FREAK Is Particularly Dangerous

1. **Downgrade capability**: A MITM attacker can intercept the `ClientHello` and modify the client's advertised cipher suite list to remove all non-EXPORT ciphers. The server, seeing only EXPORT suites available, is forced to negotiate one. This is a **man-in-the-middle downgrade attack**.
2. **Silent decryption**: The attacker can passively decrypt all traffic from that point on without either party's knowledge.
3. **Widespread vulnerability**: At the time of the FREAK disclosure (February 2015), the majority of TLS servers and clients were vulnerable because both supported and accepted EXPORT cipher suites.

---

## 4. The Logjam Attack (Weak Diffie-Hellman EXPORT)

The **Logjam** attack (CVE-2015-4000) targets EXPORT cipher suites that use ephemeral Diffie-Hellman key exchange (e.g., `TLS_DHE_EXPORT_WITH_RC4_40_MD5`).

### Mechanism

In DH key exchange, the shared secret is computed as:

$$s = g^{ab} \pmod p$$

where $g$ is a generator and $p$ is a prime modulus. In EXPORT mode, the prime $p$ used is often a **well-known 512-bit prime** (a standardized "export-grade" DH group), not a random prime chosen per session.

The danger arises from the fact that computing the discrete logarithm in a fixed group modulo a 512-bit prime is **cheatable through precomputation**:

1. **Group-level precomputation**: An attacker can perform the expensive precomputation step of the Number Field Sieve once for the shared prime $p$ (and generator $g$). This precomputation takes weeks on a cluster of machines but becomes reusable for **every** session using the same prime.
2. **Per-session computation**: Once the precomputation is done, the attacker can compute each session's shared secret in seconds by solving a single discrete logarithm.

### Why Logjam Is Particularly Dangerous

- Like FREAK, an attacker can force a **DH downgrade** by stripping non-EXPORT cipher suites from the `ClientHello`.
- The use of **well-known primes** means that intelligence agencies or well-resourced attackers can perform the group precomputation once and then decrypt any number of sessions.
- The attack reveals not only the pre-master secret but also enables the attacker to inject traffic (since they can compute the session keys).

---

## 5. RC4 and MD5 Weaknesses

Even beyond the short key length, the cipher algorithms used in EXPORT suites are themselves broken:

### 5a. RC4 Stream Cipher

RC4 has multiple known biases in its keystream output, especially in the first several thousand bytes of the keystream. These biases allow statistical attacks that can recover plaintext without knowing the key, given enough traffic encrypted under the same key. The **RC4Bias** and **Bar-Mitzvah** attacks demonstrated practical plaintext recovery from RC4-encrypted SSL/TLS traffic. Additionally, RC4 is vulnerable to the **Bar-Mitzvah attack**, which can recover plaintext from 6 KB of traffic in about one minute given the key.

### 5b. MD5 Hash Function

MD5 is cryptographically broken for collision resistance (Practical Collisions, 2004) and is not suitable for any integrity or authentication purpose. Using MD5 as the MAC in EXPORT cipher suites means that the integrity protection of the TLS records can be compromised.

---

## 6. The POODLE-Related Concern

While POODLE (CVE-2014-3566) specifically targets CBC-mode ciphers in SSL 3.0 via padding oracle attacks, it also highlights the dangers of weak cipher suites. EXPORT cipher suites often used weak block ciphers (RC2-CBC-40) that were vulnerable to similar padding oracle attacks or differential cryptanalysis due to their tiny key sizes.

---

## 7. Summary of Dangers

| Danger | Description | Impact |
|--------|-------------|--------|
| **Trivial brute-force** | 40-bit keys can be exhaustively searched in seconds on modern hardware. | Complete confidentiality breach. |
| **FREAK (RSA EXPORT)** | 512-bit RSA keys in EXPORT cipher suites can be factored, revealing the pre-master secret. | Complete session decryption. |
| **Logjam (DH EXPORT)** | Well-known 512-bit DH primes allow precomputation-based discrete logarithm attacks. | Complete session decryption with reusable precomputation. |
| **Downgrade attacks** | MITM attacker strips non-EXPORT ciphers from ClientHello, forcing the use of EXPORT. | Forces the victim into a broken cipher suite. |
| **RC4 weaknesses** | RC4 has known statistical biases enabling plaintext recovery. | Additional route to confidentiality breach. |
| **MD5 weaknesses** | MD5 is broken for collision resistance, undermining MAC integrity. | Integrity protection is unreliable. |
| **False sense of security** | Export suites may be negotiated unknowingly, giving users a "green padlock" while traffic is easily decrypted. | Users believe they are protected when they are not. |

---

## 8. Mitigation

The TLS community has taken the following measures:

- **TLS 1.3 removed all EXPORT cipher suites entirely.** TLS 1.3 only allows AEAD ciphers (AES-GCM, ChaCha20-Poly1305) with minimum 128-bit keys, and key exchange must use ephemeral DH (DHE or ECDHE), making downgrade to EXPORT impossible.
- **Servers should disable EXPORT cipher suites** in all TLS versions. Modern servers (nginx, Apache, HAProxy, etc.) default to excluding EXPORT suites.
- **Clients should reject downgrade attempts** by including the `supported_versions` extension and the `status_request` extension, and by verifying the negotiated parameters match expectations.
- **Browsers block EXPORT cipher suites.** All major browsers (Chrome, Firefox, Safari, Edge) have disabled support for EXPORT cipher suites for many years.

---

## Summary

EXPORT cipher suites are dangerously weak by design. Their 40-bit key lengths and 512-bit RSA/DH parameters render them trivially breakable via brute-force, factorization (FREAK), or precomputation-based discrete logarithm attacks (Logjam). The existence of these suites also enables man-in-the-middle downgrade attacks that force even well-configured connections into broken cryptography. The algorithms themselves (RC4, MD5, RC2) are individually broken, compounding the risk. The lesson is clear: deliberately weakened cryptographic primitives create exploitable backdoors, and any cipher suite with key sizes below 128 bits should be considered catastrophically insecure.
