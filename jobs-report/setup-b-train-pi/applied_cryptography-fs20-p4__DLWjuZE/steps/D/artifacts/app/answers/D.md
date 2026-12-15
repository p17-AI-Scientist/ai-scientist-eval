# Question D: Dangers of TLS EXPORT Cipher Suites

## 1. What Are EXPORT Cipher Suites?

**EXPORT cipher suites** are a class of deliberately weakened cryptographic suites that existed in SSL 3.0 and TLS 1.0/1.1/1.2. They were introduced in the mid-1990s to comply with **US export controls** on cryptography, which restricted the export of strong encryption (via the **Crypto Wars** and regulations such as **ITAR** and **EAR**).

The EXPORT designation forced implementations to reduce key sizes to approximately **40 bits** (sometimes 56 bits, as with DES) so that encryption software could be exported legally. Examples include:

| Cipher Suite                              | Key Exchange | Encryption    | Key Size | MAC  |
|-------------------------------------------|-------------|---------------|----------|------|
| `TLS_RSA_EXPORT_WITH_RC4_40_MD5`          | RSA         | RC4           | 40-bit   | MD5  |
| `TLS_RSA_EXPORT_WITH_DES40_CBC_SHA`       | RSA         | DES           | 40-bit*  | SHA1 |
| `TLS_RSA_EXPORT_WITH_RC2_CBC_40_MD5`      | RSA         | RC2           | 40-bit   | MD5  |
| `TLS_RSA_EXPORT_WITH_DES_CBC_SHA`         | RSA         | DES           | 56-bit   | SHA1 |

*\*The 40-bit DES suite uses a 56-bit DES key with 16 bits stripped (set to a known value).*

In TLS 1.3, **all EXPORT cipher suites have been removed** — the standard only permits strong AEAD suites (AES-GCM and ChaCha20-Poly1305).

---

## 2. Dangers of EXPORT Cipher Suites

### 2.1 Extremely Weak Keys: Trivially Breakable by Brute Force

The most fundamental danger is the **minuscule key space**. A 40-bit symmetric key has $2^{40} \approx 10^{12}$ possible values. This is trivially exhaustive:

- In the early 2000s, a 40-bit DES key could be brute-forced on a **single desktop PC in minutes**.
- A modern GPU cluster can exhaust a 40-bit key space in **seconds**.
- A 56-bit DES key ($2^{56} \approx 7.2 \times 10^{16}$) is also breakable: the **EFF Deep Crack machine** (1998) could brute-force DES in ~56 hours. Today, cloud GPU fleets can do it in **minutes**.

An attacker who captures a TLS session using an EXPORT suite can **break the encryption of that session** with negligible resources, read the plaintext, and potentially forge messages.

### 2.2 Downgrade Attacks (FREAK, Logjam, POODLE)

EXPORT cipher suites enable **protocol downgrade attacks**, where an active man-in-the-middle (MITM) attacker manipulates the cipher suite negotiation to force the use of an EXPORT cipher suite, even when both parties support strong ciphers.

The attack proceeds as follows:

1. The client initiates a handshake and sends a `ClientHello` listing strong ciphersuites (e.g., AES-256-GCM).
2. The MITM intercepts the message, **modifies the `cipher_suites` field** to include *only* EXPORT suites (or removes the strong suites), and forwards the tampered message to the server.
3. The server, believing the client only supports EXPORT ciphers, selects an EXPORT suite.
4. The MITM intercepts the server's `ServerHello` and restores the original strong suite (or modifies as needed).
5. The MITM then **breaks the weak encryption** and decrypts/rewrites messages between client and server transparently.

This attack has been given several names depending on the context:

| Attack | Year | Technique                                      | Targeted Protocol/Suite           |
|--------|------|------------------------------------------------|-----------------------------------|
| **POODLE** (Padding Oracle on Downgraded Legacy Encryption) | 2014 | SSLv3 CBC padding oracle downgrade             | SSLv3 CBC ciphers (incl. EXPORT)  |
| **FREAK** (Factoring RSA Export Keys) | 2015 | Force client to use 512-bit RSA export key exchange | TLS_RSA_EXPORT_* suites           |
| **Logjam** | 2015 | Force downgrade to 512-bit or 768-bit DH       | TLS_DHE_EXPORT_* suites           |
| **DROWN** | 2016 | Exploit SSLv2 (which only had EXPORT) on servers with the same RSA key | SSLv2 (legacy, but relevant)      |

**The FREAK attack** (Factoring RSA Export Keys) is particularly illustrative:

- EXPORT suites using RSA key exchange used **export-grade RSA keys** of only 512 bits.
- The RSA public key $(n, e)$ is exchanged in the clear during the handshake.
- An attacker intercepts the 512-bit RSA public key and **factors $n$** using modern factoring algorithms (GNFS — General Number Field Sieve). Factoring a 512-bit RSA modulus is feasible in hours on a modest computing cluster (it was done publicly in 2009).
- Once $n$ is factored, the attacker computes the private key $d$, can decrypt the pre-master secret, and thus derives the session keys — **breaking confidentiality retroactively** for that session.

**The Logjam attack** exploits EXPORT suites that use **Diffie-Hellman key exchange with 512-bit or 768-bit primes**:

- An attacker forces the downgrade to DH_EXPORT, then uses the **Logjam method** to factor the small DH prime (or precompute discrete log tables for commonly used groups, leveraging the fact that many servers reuse DH parameters).
- This allows the attacker to compute the shared secret and break the session.

### 2.3 Known Cryptographic Weaknesses in the Underlying Ciphers

Even beyond the small key sizes, EXPORT suites often use ciphers that have **independent, fundamental weaknesses**:

#### RC4

Many EXPORT suites used **RC4** (also known as ArcFour), a stream cipher. RC4 is cryptographically broken:

- **Biased byte distributions** in the initial keystream bytes mean that the first several kilobytes of plaintext are partially revealed.
- **Distinguishers** can identify RC4 output from random with only a few hundred thousand bytes of ciphertext.
- **Plaintext recovery attacks** allow an attacker to recover specific plaintext bytes from encrypted sessions (e.g., HTTPS cookies, CSRF tokens) even without knowing the key.

When RC4 is further weakened to 40-bit keys, it is doubly broken: the key can be brute-forced, *and* even without key recovery, statistical biases in the keystream leak information.

#### DES (Data Encryption Standard)

- DES uses a 56-bit key (or 40 bits in export mode), which is far too small for modern computing.
- DES is vulnerable to **linear and differential cryptanalysis**.
- The 64-bit block size is susceptible to the **Semi-Fixed Point Attack** and the **Sweet32 birthday attack** (when used in CBC mode with long connections).

#### MD5

EXPORT suites often used **MD5** as the MAC/hash algorithm. MD5 is broken:

- **Collision attacks** can be computed in seconds on a laptop.
- While collision attacks do not directly break MAC security, MD5 in TLS (used in the PRF and MAC) has known weaknesses.
- In the context of TLS export, MD5 provides even less security margin.

### 2.4 Retroactive Session Decryption (Past-Tape Attack)

Because EXPORT keys are so weak, an attacker who **monitors traffic** can:

1. Capture the TLS handshake and encrypted application data.
2. Store the encrypted data (even if the protocol appears secure at the time).
3. **Wait months or years** until computing power increases or the attacker has more time.
4. Brute-force the 40-bit or 56-bit key.
5. Decrypt the captured traffic **retroactively**.

This is a form of **past-tape attack** or **harvest-now, decrypt-later** attack. Unlike with strong ciphers (where even future computing advances would not feasibly break a 256-bit AES session), EXPORT suites are vulnerable to this form of attack **today**.

This danger is particularly acute for:
- Long-lived secrets (e.g., authentication cookies, session tokens),
- Sensitive data (e.g., financial transactions, personal information) with long-term confidentiality requirements.

### 2.5 Lack of Forward Secrecy in EXPORT Suites

Many EXPORT cipher suites use **RSA key transport** for key exchange (e.g., `TLS_RSA_EXPORT_WITH_RC4_40_MD5`). This means:

- The client encrypts the pre-master secret with the server's **long-term RSA public key**.
- There is **no ephemeral DH key exchange**.
- If the server's long-term private key is ever compromised, **all past sessions** protected by that key can be decrypted (provided the session was recorded).

While static RSA key transport lacks forward secrecy in general, the danger is **exacerbated** in EXPORT suites because:
1. The key exchange key size is tiny (512-bit RSA) and **already breakable** without needing the server's long-term private key.
2. The symmetric encryption key is only 40 bits and also breakable by brute force.

In contrast, even without forward secrecy, a session using strong RSA key transport with a 2048-bit key would not be retroactively breakable by brute force.

---

## 3. Real-World Exploitations

The dangers of EXPORT cipher suites were not merely theoretical:

### FREAK Attack (June 2015)

Research by Nadhem Alfardan, Kenny Paterson, Andrew Poelstra, Julian Waeijckmans, and others demonstrated that **thousands of servers** still accepted EXPORT cipher suites. They showed that an attacker on a network path (e.g., a compromised Wi-Fi router) could force a downgrade and recover session cookies from encrypted HTTPS connections in real time.

### Logjam Attack (May 2015)

Research by Tim Beyne, Johannes Baagøe, Albrecht Becker, et al. showed that:
- Over **16% of TLS sites tested** supported DHE_EXPORT,
- Precomputation of discrete log tables for commonly used 1024-bit DH groups is feasible (costing ~$150K for 1024-bit, ~$50M for 2048-bit),
- Once precomputed, individual sessions can be decrypted in seconds.

### Widespread Vulnerability

A 2015 study found that **hundreds of thousands of servers** and **millions of clients** still accepted EXPORT suites, even though the IETF and major browser vendors had deprecated them for years. The attack was so effective that researchers could recover **HTTPS cookies** (which grant full session authentication) from encrypted connections.

---

## 4. Remediation and TLS 1.3

The dangers outlined above led to:

1. **Browser vendors removing support** for EXPORT cipher suites from their TLS stacks (Chrome, Firefox, Safari, Edge all dropped support between 2015–2016).
2. **Server administrators being forced to disable** EXPORT suites via configuration.
3. **TLS 1.3 eliminating EXPORT cipher suites entirely** — the standard defines only three cipher suites, all using 128-bit or 256-bit keys with AEAD encryption:
   - `TLS_AES_128_GCM_SHA256`
   - `TLS_AES_256_GCM_SHA384`
   - `TLS_CHACHA20_POLY1305_SHA256`
   All three use **ephemeral key exchange** (ECDHE or DHE) with strong groups, providing forward secrecy.

---

## 5. Summary

EXPORT cipher suites are dangerous because they combine **multiple layers of cryptographic weakness**:

| Weakness                           | Consequence                                    |
|------------------------------------|------------------------------------------------|
| 40-bit / 56-bit keys               | Brute-force decryption in seconds/minutes      |
| 512-bit RSA / DH keys              | Key factorization / discrete log attacks       |
| RC4 / DES / MD5                    | Independent algorithmic weaknesses             |
| RSA key transport (no PFS)         | Retroactive decryption if server key compromised |
| Downgrade attack surface           | Active attacker forces use of weak suites      |

The net result is that any TLS session using an EXPORT cipher suite provides **effectively no security** against an active network adversary. The existence of these suites in TLS 1.0–1.2 created a **single weakest link** that could undermine the entire connection, demonstrating the critical importance of **strict cipher suite policies** and the value of TLS 1.3's streamlined, strong-only cipher suite set.
