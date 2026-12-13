# Question A: Weak vs. Strong Authentication (2 points)

## 1. Definitions

**Authentication** is the process by which a party (the *verifier*) establishes the claimed identity of another party (the *claimant*) through the exchange of cryptographic proof.

An authentication protocol typically relies on one or more of the following factor categories:

- **Something you know** — e.g., a password or PIN.
- **Something you have** — e.g., a hardware token, smart card, or mobile device holding a private key.
- **Something you are** — e.g., a biometric trait such as a fingerprint or iris scan.
- **Somewhere you are** — e.g., a specific network location (geographic IP).

---

## 2. Weak Authentication

**Definition.** Authentication is classified as *weak* when it relies on a **single factor** that is either:

1. **Knowledge-based and non-cryptographic** (e.g., a plaintext or poorly-hashed password sent over the wire), or
2. **Knowledge-based alone without protection against offline or replay attacks**, or
3. **Lacking mutual authentication** — only the claimant proves identity to the verifier, but the verifier's identity is not cryptographically established (leaving the claimant vulnerable to impersonation by a malicious server / man-in-the-middle).

**Key properties that make authentication weak:**

- The secret is **transmitted in the clear** (or with only trivial encoding).
- The protocol is **susceptible to replay attacks** — an adversary who intercepts the authentication exchange can re-transmit it.
- There is **no bound to a specific context** (no nonce, timestamp, or session key), so the proof does not prove *freshness*.
- The verifier's identity is **not authenticated** back to the claimant.

**Example: Basic HTTP Digest Authentication (or even simpler, basic password authentication).**

Consider a naive password authentication scheme where the client sends a password \( P \) to the server in plaintext over an unencrypted channel:

\[
\text{Client} \xrightarrow{\text{"username: } P \text{"}} \text{Server}
\]

This is weak because:

1. **Eavesdropping**: An adversary on the network can passively capture \( P \).
2. **Replay**: The captured message can be re-sent by the adversary to gain access.
3. **No mutual authentication**: The client has no way to verify that the server is legitimate.
4. **No session key**: There is no establishment of a fresh symmetric session key, so subsequent communications are not protected.

Even a slightly improved version — sending the MD5 hash of the password (without a server nonce) — remains weak because an offline brute-force or dictionary attack can recover the password from the hash value.

---

## 3. Strong Authentication

**Definition.** Authentication is classified as *strong* when it satisfies **all** of the following:

1. **Mutual authentication**: Both parties cryptographically verify each other's identity.
2. **Resistance to replay attacks**: Each authentication exchange is bound to a fresh value (nonce, timestamp, or counter), ensuring the proof is recent.
3. **Use of cryptographic primitives**: The protocol relies on well-established, cryptanalytically sound constructions (e.g., asymmetric cryptography with certified keys, symmetric MACs or authenticated encryption).
4. **Establishment of a session key**: Upon successful authentication, a fresh session key is derived for protecting subsequent communication.
5. **Resistance to man-in-the-middle (MITM) attacks**: The protocol binds the authentication proof to the identities of both parties, so a man-in-the-middle cannot forge a valid proof for a third party.

In practice, *strong* authentication typically employs **public-key cryptography** (digital signatures or key exchange protocols such as Diffie–Hellman with authentication) or **HMAC-based challenge–response** protocols with proper nonces.

**Example: Mutual authentication via public-key infrastructure (PKI) — as used in TLS 1.3.**

In TLS 1.3, both the server (and optionally the client) authenticate each other:

1. The server presents a **digital certificate** signed by a trusted Certificate Authority (CA), proving possession of the private key corresponding to the public key in the certificate.
2. The server signs (or proves knowledge of) a **server nonce**, which is bound to the handshake transcript, preventing replay.
3. If mutual authentication is enabled, the client similarly presents a certificate and proves possession of its private key.
4. Both parties derive a **shared secret** via an authenticated Diffie–Hellman exchange (ECDHE), from which all session keys are derived.

Formally, let:

- \( ID_A, ID_B \) be the claimed identities.
- \( Cert_A \) be the certificate of party A (containing public key \( pk_A \)).
- \( n_A, n_B \) be nonces exchanged during the handshake.

A strong authentication protocol ensures:

\[
A \text{ knows } \{ID_B, Cert_B, pk_B, n_B\} \quad \text{and} \quad B \text{ knows } \{ID_A, Cert_A, pk_A, n_A\}
\]

and both parties derive the same session key:

\[
SK = KDF(\text{ECDH}(sk_A, pk_B), \text{ECDH}(sk_B, pk_A), n_A, n_B)
\]

where \( KDF \) is a key derivation function, and \( ECDH \) is the elliptic-curve Diffie–Hellman key agreement.

**Why this is strong:**

- **Mutual**: Both A and B verify each other's identity.
- **Replay-resistant**: Nonces \( n_A, n_B \) ensure freshness.
- **MITM-resistant**: The certificates anchor trust to the CA; the DH exchange proves possession of the corresponding private key.
- **Forward secrecy**: Because the DH parameters are ephemeral, compromise of long-term keys does not reveal past session keys.

---

## 4. Summary Table

| Property                        | Weak Authentication | Strong Authentication |
|---------------------------------|---------------------|-----------------------|
| Number of factors               | Single (usually "known") | Multi-factor or crypto-based |
| Mutual authentication           | No                  | Yes                   |
| Replay resistance               | No                  | Yes (nonces/timestamps) |
| Man-in-the-middle resistance    | No                  | Yes (digital signatures / authenticated DH) |
| Session key derivation          | No                  | Yes                   |
| Forward secrecy                 | N/A                 | Yes (ephemeral keys)  |
| Example                         | Plaintext password  | TLS 1.3 with ECDHE    |

---

## 5. Conclusion

The distinction between weak and strong authentication lies not merely in the *type* of secret (password vs. key), but in the **protocol-level guarantees**. A password can be part of a strong authentication scheme if used correctly (e.g., within an EAP-TLS or SRP-based protocol with mutual authentication, nonces, and session key derivation). Conversely, even a cryptographic key is insufficient for strong authentication if the protocol does not enforce mutual verification, freshness, and key establishment. Strong authentication protocols provide provable security properties — mutual identity assurance, freshness, confidentiality, and integrity of subsequent communications — that weak schemes fundamentally lack.
