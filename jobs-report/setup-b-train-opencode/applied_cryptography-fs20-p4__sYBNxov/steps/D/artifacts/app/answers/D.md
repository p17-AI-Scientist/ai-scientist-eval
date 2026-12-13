# Problem 4, Question D — Dangers of EXPORT Cipher Suites in TLS Prior to TLS 1.3

## Answer

EXPORT cipher suites are a family of weak cryptographic configurations deliberately designed with intentionally reduced key lengths and weakened algorithms to satisfy historical U.S. export regulations. They were permitted under U.S. government export controls that restricted the export of strong encryption to certain countries. These controls were gradually relaxed in the late 1990s and early 2000s, but the EXPORT cipher suites remained in TLS implementations for backward compatibility, introducing severe security vulnerabilities.

Below I describe the specific dangers these suites entail, illustrated with the concrete example **`TLS_RSA_EXPORT_WITH_RC4_40_MD5`**.

---

## 1. What EXPORT Cipher Suites Are

EXPORT cipher suites use intentionally weakened cryptographic parameters:

| Component | Normal Value | EXPORT Value |
|---|---|---|
| Key exchange / encryption key length | 128 bits (RSA) or ≥ 112 bits (DH) | **40 bits** (RSA or DH) |
| Symmetric encryption key length | 128 bits (AES) or 128 bits (DESede) | **40 bits** (RC4) or **56 bits** (DES) |
| Hash / MAC algorithm | SHA-256 or SHA-1 | **MD5** |
| Authentication algorithm | RSA with 2048+ bit key | RSA with 512-bit key (sometimes) |

The specific suite in the question, `TLS_RSA_EXPORT_WITH_RC4_40_MD5`, breaks down as follows:

- **Key exchange / authentication**: RSA (the client encrypts the pre-master secret with the server's RSA public key).
- **Encryption**: RC4 stream cipher with a **40-bit key**.
- **Integrity**: HMAC-MD5.

The "40" in `RC4_40` indicates the 40-bit symmetric key. In practice, the effective RSA key length used in the EXPORT key exchange was also reduced to approximately **512 bits** for the Diffie–Hellman case (via the "FREAK" attack, see below) or the client would encrypt a 40-bit pre-master secret with the server's normal RSA key, but the pre-master secret itself was truncated to 40 bits.

---

## 2. Danger 1: Trivially Brute-Forceable Key Lengths

### 40-Bit Symmetric Keys

A 40-bit key space contains $2^{40} \approx 1.1 \times 10^{12}$ possible keys. This is trivially exhaustible:

- A modern desktop CPU can test billions of keys per second.
- Even a modest GPU cluster or small botnet can exhaust the entire 40-bit space in **seconds to minutes**.
- A single modern GPU can search the full 40-bit RC4 key space in under a second (RC4 key setup is extremely fast, and the keystream can be generated and compared against a known plaintext very quickly).

For the Diffie–Hellman EXPORT variant, the DH modulus is limited to **512 bits**. Breaking a 512-bit DH shared secret is computationally infeasible in theory but has been done in practice: the Logjam attack (Section 4) demonstrated breaking 512-bit DH in minutes using commodity hardware or even less than \$50,000 worth of cloud computing with precomputation.

### 512-Bit RSA Keys (in some EXPORT variants)

If the server's RSA key in the EXPORT exchange is also weakened to 512 bits (as in the FREAK attack), then factoring 512-bit RSA moduli is trivial. This was first demonstrated in 1999 and can now be done in **seconds** using standard factorisation hardware or cloud computing.

### Bottom Line

There is **no practical defender** against brute-force attacks on 40-bit keys or 512-bit RSA. The computation is cheap, fast, and can be performed by anyone with access to a modern computer.

---

## 3. Danger 2: Active Downgrade Attacks (Man-in-the-Middle forcer)

The most dangerous property of EXPORT cipher suites is not just that they are weak, but that they can be used as **attack vectors for active downgrade attacks**. Because EXPORT suites are so weak, an adversary who can observe and modify the handshake messages can **force** the client and server to negotiate using an EXPORT cipher suite — and then decrypt or impersonate the entire session.

Two landmark attacks exploit this:

### 3a. FREAK (Factoring RSA EXPORT Keys) — CVE-2015-0204

**Threat model**: An active man-in-the-middle who can intercept and modify handshake messages.

**Attack flow**:
1. The client sends a `ClientHello` with both normal and EXPORT cipher suites.
2. The MITM intercepts the `ClientHello` and removes all non-EXPORT cipher suites, leaving only EXPORT suites.
3. The server, seeing only EXPORT suites, selects one and sends a `ServerHello` with an EXPORT cipher suite, along with its RSA public key.
4. In some variants, the MITM also replaces the server's RSA key with a **512-bit** EXPORT-grade RSA key (which the MITM controls) before sending it to the server.
5. The client sends its pre-master secret encrypted with the (possibly modified) 512-bit RSA key.
6. The MITM decrypts the pre-master secret by **factoring the 512-bit RSA modulus** (trivially easy).
7. With the pre-master secret, the MITM derives the session keys and can **decrypt all traffic** and even **forge messages**.

The entire attack can be performed in seconds.

### 3b. Logjam — CVE-2015-4000

**Threat model**: Same as FREAK — an active MITM.

**Attack flow**:
1. The MITM modifies the `ClientHello` to offer only EXPORT Diffie–Hellman suites.
2. The server responds with an EXPORT DH `ServerKeyExchange`, using a **512-bit DH group** (which many servers reused from a common set of well-known primes).
3. The MITM performs **precomputation** on the well-known DH prime (a one-time cost of roughly $O(p^{1/4})$ operations, estimated at a few hundred dollars worth of cloud computing for a 512-bit prime, or roughly \$100,000–\$150,000 for a 768-bit prime).
4. For each session, the MITM computes the discrete logarithm of the server's DH public value using the precomputed data (trivial, under a minute).
5. With the DH shared secret, the MITM derives the session keys and can **decrypt and modify the session**.

The Logjam attack was particularly devastating because of the **reusability of well-known DH primes**. Many servers used DH primes from standardized groups (such as the IANA-named "export" groups). Precomputing the index for such a prime makes every session that uses that prime breakable.

### Why Downgrade Attacks Work

EXPORT suites are dangerous precisely because they exist alongside strong suites and can be **activated by an attacker**:
- The protocol allows the server to choose any suite the client offers.
- If the server supports an EXPORT suite, an MITM can delete stronger suites from the client's offer.
- The server is forced into the weak EXPORT mode.
- The attacker then breaks the weak cryptography.

This means that **even a single vulnerable server that supports EXPORT suites** can be used to decrypt traffic to *any* server that also supports EXPORT suites, provided the attacker is in a MITM position.

---

## 4. Danger 3: Weak Hash Functions (MD5)

The EXPORT suite `TLS_RSA_EXPORT_WITH_RC4_40_MD5` uses **MD5** for the MAC function. MD5 is known to be cryptographically broken:

- **Collision attacks** on MD5 can be computed in seconds on commodity hardware (2004, Wang et al.), meaning two different inputs can produce the same MD5 hash.
- While collision resistance is not directly the same as preimage resistance (which is what HMAC needs), the use of MD5 in a MAC degrades the security margin significantly.
- MD5 has a 128-bit output, but due to collisions, the effective security is far lower.

Using MD5 alongside other weaknesses compounds the vulnerability: even if the symmetric key were somehow strong, the integrity guarantee is compromised.

---

## 5. Danger 4: Weak Stream Cipher (RC4)

RC4 (the Rivest Cipher 4) is a stream cipher that has suffered from numerous **statistical biases** in its keystream:

- The first bytes of the keystream are biased and can reveal plaintext bytes after observing enough ciphertext (Alfred et al., 2013).
- In the context of HTTPS, RC4 biases allow attackers to recover session cookies or other sensitive data from many connections to the same site (McGuire et al., 2013).
- RFC 7465 (2014) explicitly forbids the use of RC4 in TLS.

In EXPORT suites, RC4 is additionally weakened to a 40-bit key, compounding the problem: the key space is tiny, and the cipher itself is fundamentally broken.

---

## 6. Danger 5: Compromising All Sessions, Not Just EXPORT Sessions

This is the most insidious danger:

An attacker who can perform a downgrade attack to force an EXPORT session only needs to establish **one** EXPORT session with a server to derive the session keys. But if the attacker can also observe or influence other sessions (e.g., through cookie theft or session prediction), the compromised session keys may reveal information about normal sessions.

More importantly, if the server's long-term key used in the EXPORT key exchange is the **same** RSA key used for normal sessions (as was common), and that RSA key is factored (as in FREAK), then the attacker can **impersonate the server for any future session** — not just the EXPORT session. The server's entire identity is compromised.

---

## 7. Summary of Dangers

| Danger | Mechanism | Impact |
|---|---|---|
| Trivial key brute force | 40-bit keys, 512-bit RSA | All traffic is decryptable by anyone |
| Active downgrade (FREAK) | MITM forces RSA-EXPORT with weak keys | Pre-master secret is factored; session keys derived |
| Active downgrade (Logjam) | MITM forces DH-EXPORT with weak groups; precomputation | Shared secret is computed; session keys derived |
| Weak hash (MD5) | MD5 collisions and biases | Integrity of MAC is weakened |
| Weak cipher (RC4) | Statistical keystream biases | Plaintext recovery from ciphertext |
| Long-term key compromise | Factoring server's RSA key | Server can be impersonated indefinitely |

---

## 8. Remediation

These dangers are so severe that:

1. **RFC 7525 (2015)** deprecated all EXPORT cipher suites.
2. **RFC 7465 (2014)** prohibited RC4 in TLS.
3. **TLS 1.3** eliminated all EXPORT cipher suites entirely — it supports only three cipher suites, all of which use ephemeral Diffie–Hellman key exchange with strong keys and AEAD ciphers.
4. Major browsers and operating systems removed support for EXPORT cipher suites from their default configurations, effectively making these suites unusable in practice.

**In summary, EXPORT cipher suites are one of the most dangerous features in TLS history because they are not merely weak by design — they are *actively exploitable* by man-in-the-middle attackers through downgrade attacks that compromise every session involving a server that supports them.**
