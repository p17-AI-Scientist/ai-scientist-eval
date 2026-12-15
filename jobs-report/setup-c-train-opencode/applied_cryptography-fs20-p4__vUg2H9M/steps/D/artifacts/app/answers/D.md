# Problem 4D — Dangers of TLS EXPORT Cipher Suites

## 1. What Are EXPORT Cipher Suites?

**EXPORT cipher suites** are weakened versions of standard TLS cipher suites that were created to comply with U.S. export regulations in the 1990s. The U.S. government classified strong cryptography as a munition and restricted its export, limiting key sizes to a maximum of 40 bits for encrypted software shipped abroad.

The result was a set of deliberately crippled cipher suites, such as:

```
TLS_RSA_EXPORT_WITH_RC4_40_MD5       — 40-bit RSA key + 40-bit RC4
TLS_RSA_EXPORT_WITH_RC2_CBC_40_MD5   — 40-bit RSA key + 40-bit RC2-CBC
TLS_RSA_EXPORT_WITH_DES40_CBC_SHA    — 40-bit RSA key + 40-bit DES
TLS_DH_RSA_EXPORT_WITH_DES40_CBC_SHA — 40-bit RSA key + 40-bit DH + DES-CBC
TLS_DHE_RSA_EXPORT_WITH_DES40_CBC_SHA — 40-bit RSA key + 40-bit DHE + DES-CBC
```

Key characteristics:
- **RSA key transport**: The RSA key exchange key (used to encrypt the pre-master secret) is limited to 512 bits (the maximum permitted under export restrictions).
- **40-bit encryption key**: The bulk encryption key is derived to be only 40 bits (5 bytes).
- **Weak PRFs**: The key derivation uses truncated keys and weak hashing (MD5, SHA-1).

These suites remain in the TLS specification (RFC 4346, RFC 5246) for backward compatibility, but have been deprecated and are banned in TLS 1.3 (RFC 8446, Section B.4).

## 2. Primary Danger: Trivial Cryptographic Breaking

### 2.1 Brute-Force Attack on 40-Bit Keys

A 40-bit symmetric key has only 2^40 ≈ 1 trillion possible values. This is trivially searchable even with modest computing resources:

```python
# Verification: time to brute-force 40-bit key at 10^9 guesses/sec
# 2^40 = 1,099,511,627,776
# At 1 billion guesses/sec: 1,099,511,628 seconds ≈ 35 years (single thread)
# But with parallelization across GPU clusters or botnets, this becomes trivial

keys = 2**40
gpersec = 10**9
seconds = keys / gpersec
print(f"40-bit brute force at 10^9/sec: {seconds:.0f} seconds ≈ {seconds/3600:.0f} hours")

# At 10^12 guesses/sec (GPU cluster): 
seconds_fast = keys / 10**12
print(f"40-bit brute force at 10^12/sec: {seconds_fast:.0f} seconds ≈ {seconds_fast:.1f} seconds")
```

With modern hardware, a 40-bit key can be brute-forced in **seconds**. GPU clusters and botnets can search the entire 40-bit key space in minutes.

### 2.2 Brute-Force Attack on 512-Bit RSA Export Keys

The RSA export key (used to encrypt the pre-master secret) is limited to **512 bits**. Factoring a 512-bit RSA modulus was demonstrated as feasible:

- **1999**: RSA-155 (512 bits) was factored using the General Number Field Sieve (GNFS) over several months on a distributed computing project involving ~2,900 CPUs.
- **2009**: RSA-2048 (617 digits / ~2048 bits) was factored, demonstrating exponential scaling.
- **Current**: Factoring 512-bit RSA is trivial. Dedicated FPGA/ASIC clusters can do it in minutes to hours. The EFF's "Deep Crack" machine (1998) factored a 512-bit RSA key in 56 hours.

An attacker who can factor the export RSA key can decrypt the pre-master secret, derive the session keys, and read all traffic.

### 2.3 Known Plaintext Attack on Weak PRFs

The EXPORT suites use **truncated hash outputs** (MD5 with 64-bit truncation) in the PRF (pseudo-random function). Combined with the small key space, this means the entire key derivation process is weakened:
- An attacker can precompute the PRF for all possible 40-bit keys and attempt to match the observed traffic.
- The weak MD5-based MAC provides no additional security beyond what the 40-bit key already provides.

## 3. Active Attack: The FREAK Vulnerability

### 3.1 The Downgrade Attack

EXPORT cipher suites enable a man-in-the-middle **downgrade attack** known as **FREAK** (Factoring RSA Export Keys, CVE-2015-0204). The attack works as follows:

```
Client                            Server                    Attacker (MITM)
  │                                    │                          │
  │──── ClientHello (offers AES-256) ─▶│                          │
  │                                    │        blocks            │
  │                                    │◀─── modified ClientHello│
  │                                    │     (removes AES-256,    │
  │                                    │      adds EXPORT only)   │
  │                                    │                          │
  │◀─── ServerHello (EXPORT) ─────────│                          │
  │     (forced to use EXPORT)         │                          │
  │                                    │                          │
  │──── ClientKeyExchange ────────────▶│                          │
  │     (encrypted with 512-bit RSA)   │                          │
  │                                    │                          │
  │                                    │     factors 512-bit RSA  │
  │                                    │◀─── pre-master secret───│
  │                                    │     (takes minutes)      │
  │                                    │                          │
  │══════════ Attacker now has all     ═══════════════════════════│
  │         session keys!              │                          │
  │                                    │                          │
  │──── Encrypted app data ──────────▶│                          │
  │         (attacker decrypts &        │                          │
  │          re-encrypts transparently) │                          │
```

**Steps of the FREAK attack:**

1. **Intercept** the ClientHello between client and server.
2. **Modify** it to remove all non-EXPORT cipher suites, leaving only EXPORT suites.
3. The server, seeing only EXPORT suites in the offer, selects one (if it accepts them).
4. The client, seeing EXPORT in the ServerHello, uses the weak 512-bit RSA key to encrypt the pre-master secret.
5. The MITM attacker **intercepts** the ClientKeyExchange and **factors** the 512-bit RSA key (trivial with modern hardware).
6. The attacker **decrypts** the pre-master secret and derives the session keys.
7. The attacker now has full **passive decryption** of the session or can perform an **active MITM** by decrypting and re-encrypting traffic.

**Impact of FREAK:** At the time of the 2015 disclosure, approximately 8% of all HTTPS websites were vulnerable because they supported EXPORT cipher suites. This included major banking, government, and technology sites.

## 4. Broader Attack Surface: The DROWN Vulnerability

### 4.1 Cross-Protocol Exploitation

EXPORT cipher suites also enabled the **DROWN** attack (Decrypting RSA with Obsolete and Weakened Nencryption, CVE-2016-0800), which works even when the vulnerable server does **not** have EXPORT suites enabled on its own TLS service:

```
Server A (TLS 1.2, no EXPORT)    Server B (SSLv2, EXPORT enabled)
         │                                │
         │◀─── Client connection ─────────│   (client connects to
         │                                │    Server B first)
         │                                │
         │   Attacker redirects client    │
         │   to Server B, gets encrypted  │
         │   pre-master secret using      │
         │   Server B's weak RSA key      │
         │                                │
         │   Attacker uses Server B's     │
         │   weak RSA keys to decrypt     │
         │   Server A's RSA encrypted     │
         │   pre-master secret (via SSLv2 │
         │   oracle attack)               │
         │                                │
```

**Key insight:** The same RSA key used on Server B (with SSLv2 EXPORT) can be used to decrypt Server A's traffic (on modern TLS without EXPORT), **provided both servers share the same RSA certificate key**. This is common because organizations use the same certificate key across multiple servers and services.

DROWN was more devastating than FREAK because:
- It did **not** require the target server to support EXPORT cipher suites at all.
- It affected **all RSA-based cipher suites**, not just EXPORT ones.
- An estimated ~33% of all HTTPS sites were vulnerable at the time of disclosure.
- The only fix was to disable SSLv2 on all servers sharing the same key, or to remove EXPORT suites globally.

## 5. Additional Dangers

### 5.1 Compromising Session Security Fundamentally

The EXPORT suites undermine the entire security model of TLS:

| Security Goal | Effect of EXPORT |
|--------------|-----------------|
| **Confidentiality** | Broken: 40-bit keys are trivially brute-forced |
| **Integrity** | Weakened: MD5-based MACs provide no meaningful protection |
| **Authentication** | Undermined: RSA 512-bit keys are factorable, enabling impersonation |
| **Forward secrecy** | Absent: RSA key transport has no PFS; factoring long-term keys compromises past sessions too |
| **Resistance to active attackers** | Broken: Downgrade attacks force use of weak suites |

### 5.2 The "Weakest Link" Problem

The presence of EXPORT suites means that the security of the entire TLS session is limited by the weakest algorithm in the suite. Even if the server supports strong suites (AES-256-GCM, ECDHE), an attacker can force a downgrade to EXPORT, and the entire session becomes vulnerable. This is a fundamental design flaw: **the security of a cryptographic protocol is only as strong as its weakest negotiated component**.

### 5.3 Implementation Bugs and Padding Oracle Attacks

EXPORT suites often used CBC-mode encryption with weak keys. This combination is particularly susceptible to padding oracle attacks (e.g., POODLE, CVE-2014-3566). In a padding oracle attack, the attacker sends carefully crafted ciphertext blocks and observes the server's error responses to determine whether the padding is valid, effectively decrypting the ciphertext bit by bit without the key.

The small key space of EXPORT suites makes even more sophisticated attacks (related-key attacks, integral cryptanalysis) practical.

### 5.4 Precomputation and Precomputation-Based Attacks

Because the EXPORT key space is so small:
- **Precomputation tables** can be built for common export RSA moduli or DH parameters.
- Once precomputed, the attack becomes instantaneous for any connection using those parameters.
- This is similar to how precomputation attacks on known DH groups (Logjam) work, but EXPORT is even worse because the key space is only 40 bits.

### 5.5 Regulatory and Compliance Risks

Using EXPORT suites violates virtually every modern security standard and compliance framework:
- **PCI DSS**: Explicitly prohibits weak cryptography.
- **NIST SP 800-52**: Prohibits any export-grade ciphers.
- **HIPAA, FedRAMP, FIPS 140-2**: All require strong encryption (minimum 128-bit symmetric, 2048-bit RSA).
- Using EXPORT suites could expose organizations to regulatory penalties and legal liability.

## 6. Historical Context and Mitigation

### 6.1 Origin: U.S. Export Restrictions (1990s)

The EXPORT cipher suites existed solely because of U.S. cryptography export controls:
- **1996**: U.S. government allowed "exportable" encryption with 40-bit keys.
- **1999**: Key length increased to 56-bit DES.
- **2000**: Restrictions relaxed significantly, but EXPORT suites remained in TLS specs.
- **2000s-2010s**: Despite the restrictions being lifted, EXPORT suites persisted due to backward compatibility.

### 6.2 Mitigations

1. **Disable EXPORT suites on servers**: The most fundamental fix. Servers should never offer EXPORT cipher suites.
2. **Disable SSLv2**: Prevents DROWN attacks on servers sharing RSA keys with SSLv2-enabled servers.
3. **Use TLS 1.3**: EXPORT cipher suites are **completely removed** from TLS 1.3 (RFC 8446, Section B.4: "EXPORT cipher suites are not supported"). TLS 1.3 also mandates forward secrecy and AEAD modes.
4. **Use Certificate Transparency**: Monitor for rogue certificates issued with weak keys.
5. **Client-side enforcement**: Modern browsers reject connections that negotiate EXPORT cipher suites, even if the server offers them.

### 6.3 Timeline of Key Events

| Year | Event |
|------|-------|
| 1996 | U.S. allows 40-bit export encryption |
| 1999 | RSA-155 (512-bit) factored by distributed project |
| 2004 | OpenSSL removes export suites by default (but TLS spec retains them) |
| 2011 | SSL 3.0 POODLE attack exploits weak CBC mode |
| 2015 | **FREAK vulnerability** disclosed (CVE-2015-0204) |
| 2016 | **DROWN vulnerability** disclosed (CVE-2016-0800) |
| 2018 | **TLS 1.3** officially standardized (RFC 8446), removing EXPORT entirely |
| 2020+ | Major browsers and servers have disabled EXPORT support |

## 7. Summary

EXPORT cipher suites are dangerously weakened cryptographic configurations that:

1. **Use 40-bit symmetric keys** that can be brute-forced in seconds with modern hardware.
2. **Use 512-bit RSA keys** that can be factored in minutes to hours, enabling decryption of the pre-master secret.
3. **Enable active downgrade attacks** (FREAK) where an MITM attacker forces the use of EXPORT suites by stripping stronger options from the client's offer.
4. **Enable cross-protocol attacks** (DROWN) where weak EXPORT support on one server (SSLv2) compromises traffic on another server (TLS 1.2) that shares the same RSA key.
5. **Violate all modern security standards** and compliance frameworks.

The EXPORT suites represent one of the most consequential security failures in TLS history: deliberately weakened cryptography created for regulatory compliance that persisted in standards for decades, enabling real-world attacks against millions of servers. TLS 1.3's complete removal of EXPORT cipher suites is one of its most important security improvements.
