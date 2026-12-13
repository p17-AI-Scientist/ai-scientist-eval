# Problem 4D — Dangers of EXPORT Cipher Suites in TLS

## 1. What Are EXPORT Cipher Suites?

EXPORT cipher suites were a special class of TLS cipher suites introduced in the mid-1990s to comply with U.S. government export restrictions on cryptographic software. At the time, the U.S. government classified strong cryptography as a "munition" and restricted its export. To allow cryptographic software to be exported, the law permitted the use of **"export-grade"** cryptography with key lengths not exceeding 40 bits.

The most prominent EXPORT cipher suite is:

```
TLS_RSA_EXPORT_WITH_RC4_40_MD5
```

which specifies:

| Component | Value |
|---|---|
| Key Exchange | RSA |
| Encryption | RC4 with 40-bit key |
| MAC / Hash | MD5 |

Another common example:

```
TLS_RSA_EXPORT_WITH_RC2_CBC_40_MD5
```

These suites are fundamentally distinguishable from standard TLS cipher suites because they impose **artificially constrained key lengths** (typically 40 bits for the symmetric encryption key) and, in the case of RSA-based EXPORT, an **artificially constrained RSA modulus** (512 bits).

## 2. Danger 1: Trivially Breakable Encryption

### 2.1 40-Bit Symmetric Keys

A 40-bit key space contains only 2<sup>40</sup> ≈ 1.1 × 10<sup>12</sup> possible keys. This is trivially exhaustive.

- A modern desktop GPU can brute-force a 40-bit key in **seconds or minutes**.
- Even in the late 1990s, 40-bit keys were considered breakable with specialized hardware.
- Today, brute-forcing a 40-bit key is trivial even for an adversary with no specialized equipment.

In practice, this means that an adversary who captures the TLS traffic does not need to break the protocol — they can simply **brute-force the session key** after recording the encrypted communication.

### 2.2 512-Bit RSA Keys

EXPORT cipher suites that use RSA key exchange (all of them) also use an **artificially truncated RSA modulus of 512 bits**. A 512-bit RSA key was considered insecure as early as 1999, when the RSA Factoring Challenge demonstrated that 512-bit moduli could be factored in hours using a distributed effort. By 2009, even 768-bit RSA keys had been factored.

- Factoring a 512-bit RSA modulus gives the attacker the server's private key directly.
- This breaks **both confidentiality and authentication** for the session.
- Because RSA EXPORT is typically RSA key transport (not ECDHE), breaking the RSA key also defeats forward secrecy — even if the server had ECDHE enabled for non-EXPORT suites, the EXPORT session provides none.

### 2.3 RC4 Stream Cipher

RC4 is a stream cipher that was never designed for modern TLS-level security. It has well-known biases in its output keystream that can be exploited to recover plaintext without even knowing the key, given enough ciphertext. Combined with a 40-bit key, RC4 is doubly broken.

### 2.4 MD5 Hash

MD5 is cryptographically broken for collision resistance and has known prefix collision attacks. While the MAC in EXPORT suites uses HMAC-MD5 (which is less vulnerable than plain MD5), using MD5 in any cryptographic context is a significant weakness, especially when paired with other broken components.

## 3. Danger 2: Forced Downgrade Attacks

The most dangerous aspect of EXPORT cipher suites is not their inherent weakness but the fact that their existence enables **active downgrade attacks**. An adversary on the network path can intercept the TLS handshake and manipulate the `cipher_suites` list in the `ClientHello` to **remove all strong cipher suites**, forcing the client and server to fall back to an EXPORT suite.

This class of attack has been demonstrated in the wild multiple times:

### 3.1 FREAK Attack (Factoring RSA Export Keys, 2015)

The **FREAK** attack exploits the EXPORT cipher suites that use 512-bit RSA key exchange. An active attacker performs a downgrade, replacing the client's offered strong cipher suites with EXPORT-only alternatives in the `ClientHello`. The server, seeing no non-EXPORT suites, selects an EXPORT cipher suite. The attacker then factors the server's 512-bit RSA key (a computation that takes a few hours on a modern GPU cluster or minutes on cloud infrastructure) and intercepts the session.

FREAK was particularly insidious because the `ClientHello.cipher_suites` field is a simple list, and there was no mechanism in TLS 1.0–1.2 to prove that the server saw the *original* list.

### 3.2 Logjam Attack (2015)

The **Logjam** attack generalizes FREAK by targeting both:
- **EXPORT RSA** (512-bit moduli, factorable).
- **EXPORT DHE** (768-bit groups, also factorable).

Logjam showed that the widespread use of a single standard-sized DHE prime (RFC 2409 Group 2, 1024 bits) or the even smaller 768-bit export prime meant that adversaries could precompute discrete logarithms for the entire group once, then apply them to any connection using that group. This makes a downgrade to EXPORT DHE **near-instantaneous** — the attacker does not need to factor each connection individually.

### 3.3 How the Downgrade Works

The downgrade attack proceeds as follows:

1. Client initiates handshake with a `ClientHello` containing both strong and EXPORT cipher suites.
2. Attacker intercepts the `ClientHello` and **strips out all non-EXPORT cipher suites**, leaving only EXPORT options.
3. Modified `ClientHello` is delivered to the server.
4. Server sees only EXPORT suites and selects one (often the strongest EXPORT suite).
5. Server responds with `ServerHello` selecting the EXPORT suite.
6. The attacker uses the weakness of the selected EXPORT suite (factoring 512-bit RSA, or precomputed discrete log for 768-bit DHE) to derive the session key.
7. The attacker decrypts the entire session and relays traffic transparently.

## 4. Danger 3: No Forward Secrecy in EXPORT Sessions

All EXPORT cipher suites in TLS prior to 1.3 use either:
- **RSA key transport** (the client encrypts the premaster secret with the server's RSA public key), or
- **DHE with a weak (export-grade) group**.

In the RSA case, there is **no forward secrecy at all**: if the server's long-term private key is ever compromised, all past sessions protected by that key can be decrypted (even non-EXPORT sessions, if the private key is reused).

In the EXPORT DHE case, forward secrecy exists in principle but is **meaningless** because the weak DHE group can be factored, and the exported key constraints make brute-forcing the session key trivial anyway.

## 5. Danger 4: Widespread Implementation Vulnerabilities

The existence of EXPORT cipher suites has led to numerous implementation bugs:

- **SSLv3 POODLE-like attacks**: EXPORT cipher suites use CBC-mode encryption, which has padding oracle vulnerabilities.
- **Incorrect implementation of the key derivation**: Early TLS implementations had bugs in how EXPORT and non-EXPORT key derivation interacted, leading to key reuse or predictable keys.
- **Mixed-strength keys**: Some implementations used the same RSA key for both EXPORT and non-EXPORT sessions, conflating the security levels.

## 6. TLS 1.3's Response

TLS 1.3 **eliminates all EXPORT cipher suites**. There are no export-grade options in TLS 1.3. The three cipher suites in TLS 1.3 all use:
- ECDHE key exchange with groups of at least 256 bits of security.
- AEAD encryption with 128-bit or 256-bit keys.
- This single change effectively closes the entire class of EXPORT-related attacks.

## 7. Summary

| Danger | Explanation |
|---|---|
| **Trivially breakable encryption** | 40-bit symmetric keys can be brute-forced in seconds on modern hardware. |
| **Breakable RSA keys** | 512-bit RSA moduli can be factored in hours on modern hardware. |
| **RC4 weaknesses** | RC4 has known output biases exploitable without even knowing the key. |
| **MD5 weaknesses** | MD5 is cryptographically broken; HMAC-MD5 provides little additional protection. |
| **Downgrade attacks (FREAK, Logjam)** | An active attacker can strip strong suites from the ClientHello, forcing fallback to EXPORT. |
| **No forward secrecy** | RSA EXPORT provides no forward secrecy; the compromised key decrypts all past sessions. |
| **Implementation complexity** | Supporting two classes of cipher suites (EXPORT and standard) introduces bugs and misconfigurations. |

The fundamental lesson is that **EXPORT cipher suites are not merely "weak"** — their existence creates an attack surface for downgrade attacks that can be exploited by any passive recorder of traffic, who can later decrypt the session once computational resources become available. This is why TLS 1.3 eliminated them entirely.
