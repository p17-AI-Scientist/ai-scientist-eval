# Question A.2 — RSA vs. DH-Based Key Exchange in TLS

## Overview

Both RSA and Diffie–Hellman (DH) based key exchange are used in TLS to establish shared secret key material between client and server, but they differ fundamentally in **mechanism**, **authentication role**, and **forward secrecy**.

## RSA Key Exchange (Static RSA Key Transport)

In TLS's RSA key transport (the legacy `TLS_RSA_*` cipher suites, deprecated in TLS 1.3):

1. The client generates a random **pre-master secret** (48 bytes of random data).
2. The client encrypts this pre-master secret with the server's **long-term RSA public key** (from the server's certificate).
3. The client sends the encrypted value to the server.
4. The server decrypts it with its **long-term RSA private key**.
5. Both sides derive the master secret and session keys from the pre-master secret.

**Key characteristic:** The server's long-term private key is directly used in the key exchange computation — it decrypts the pre-master secret.

## DH-Based Key Exchange (Static and Ephemeral)

In DH-based key exchange, there are two variants:

### Static DH
Both parties already have long-lived DH key pairs. Each party sends its static DH public key (or signs it), and the shared secret is computed as $g^{ab} \pmod{p}$.

### Ephemeral DH (DHE or ECDHE) — the common TLS variant
1. Each side generates a fresh, random **ephemeral** DH key pair (temporary private key $a$ or $b$, and ephemeral public value $g^a$ or $g^b$).
2. Each side sends its ephemeral public value to the other party.
3. The shared secret is computed as $g^{ab} \pmod{p}$ (or the elliptic-curve equivalent).
4. The server **signs** its ephemeral public value with its long-term RSA/ECDSA private key for authentication.

**Key characteristic:** The server's long-term private key is used **only for signing** (authentication), not for computing or revealing the shared secret.

## Main Differences

| Aspect | RSA Key Transport | DH-Based Key Exchange (Ephemeral) |
|---|---|---|
| **How the shared secret is established** | Client encrypts a random pre-master secret with the server's long-term public key; the server decrypts it with its long-term private key. | Both parties contribute ephemeral random values; the shared secret is computed as $g^{ab}$ from both sides' ephemeral public values. |
| **Role of the server's long-term key** | **Directly involved in key exchange** — it decrypts the pre-master secret. | **Only for authentication** — it signs the handshake (e.g., the ephemeral public value), proving identity. |
| **Perfect forward secrecy (PFS)** | **Not provided.** If the server's long-term private key is compromised, all past sessions can be decrypted (an attacker records the ciphertext and decrypts it later with the stolen key). | **Provided (for ephemeral DH).** Ephemeral keys are discarded after each session. Compromising the long-term key does not allow recovering past session secrets, since that would require solving the discrete logarithm problem. |
| **Computational cost** | Server performs one RSA decryption per handshake (moderate cost). | Both parties perform modular exponentiation (or EC scalar multiplication) in both directions (higher cost, but parallelizable and faster with ECC). |
| **Key material randomness** | Only the client's random pre-master secret contributes entropy. | **Both parties contribute random ephemeral keys**, combining their entropy — a stronger property that limits damage from partial key compromise. |
| **Status in TLS 1.3** | **Removed entirely.** TLS 1.3 no longer supports static RSA key transport. | ECDHE is the **only** key exchange mechanism supported by TLS 1.3. |

## Summary Statement

> The fundamental difference is **what the server's long-term key does**. In RSA key transport, the long-term private key directly decrypts the pre-master secret, making it a participant in the key exchange and eliminating perfect forward secrecy. In DH-based key exchange (particularly ephemeral DH/DHE/ECDHE), the long-term key is used only for authentication via digital signatures, while the shared secret is derived from independently generated ephemeral keys. This design ensures perfect forward secrecy and makes DH the preferred mechanism — it is the sole key exchange in TLS 1.3.
