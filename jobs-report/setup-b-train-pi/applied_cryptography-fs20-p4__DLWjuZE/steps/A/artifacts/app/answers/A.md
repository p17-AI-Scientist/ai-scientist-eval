# Question A: Main Security Goals of the TLS Protocol

The Transport Layer Security (TLS) protocol, defined primarily in [RFC 5246 (TLS 1.2)](https://datatracker.ietf.org/doc/html/rfc5246) and [RFC 8446 (TLS 1.3)](https://datatracker.ietf.org/doc/html/rfc8446), is a cryptographic protocol designed to provide secure communication over a computer network. Its main security goals are as follows.

---

## 1. Confidentiality (Privacy)

**Goal:** Prevent unauthorized parties from reading the data exchanged between the client and the server.

**How TLS achieves it:**
During the TLS handshake, the client and server negotiate a symmetric session key (or, in TLS 1.3, derive one via the TLS1-SSS secret). All application data is then encrypted using a symmetric cipher in an authenticated encryption mode (e.g., AES-GCM, ChaCha20-Poly1305) or, in older versions, in combination with a MAC (Encrypt-then-MAC or MAC-then-Encrypt). An eavesdropper on the network thus sees only ciphertext.

**Threat modeled against:** Passive adversaries (eavesdroppers, sniffers) who observe network traffic but cannot modify it.

---

## 2. Data Integrity

**Goal:** Ensure that data transmitted between the client and server has not been altered in transit by an active adversary.

**How TLS achieves it:**
TLS uses message authentication codes (MACs) or, in modern AEAD ciphersuites, the built-in authentication tag (e.g., in AES-GCM). Every record carries a MAC or tag that is computed over the plaintext (and associated metadata such as the epoch and sequence number). Any modification of the ciphertext or the associated data by an attacker causes the MAC/tag verification to fail, and the connection is terminated.

**Threat modeled against:** Active adversaries (man-in-the-middle) who may modify, inject, or reorder data in transit.

---

## 3. Authentication

**Goal:** Allow the parties to verify the identity of the other party (or parties) before establishing a secure channel.

**How TLS achieves it:**
Authentication is performed via public-key cryptography during the handshake:

- **Server authentication** is mandatory in TLS (unless in special configurations). The server presents a X.509 certificate containing its public key, signed by a trusted Certificate Authority (CA). The client verifies the certificate chain against its trust store.
- **Client authentication** is optional (mutual TLS / mTLS). The client may also present a certificate signed by a trusted CA, and the server verifies it.

Additionally, the handshake itself is authenticated: the Finished messages, which contain a MAC over all prior handshake messages, ensure that the key exchange and certificate exchange have not been tampered with.

**Threat modeled against:** Impersonation attacks, where an adversary pretends to be the legitimate server (or client).

---

## 4. Replay Protection

**Goal:** Prevent an adversary from recording and retransmitting previously valid messages to trick a party into acting on them.

**How TLS achieves it:**
- Each TLS record carries a **sequence number** that is included in the MAC/AEAD computation. Sequence numbers are monotonically increasing and never reset during a connection, preventing replay of individual records.
- The handshake uses **random values** (ClientHello.random and ServerHello.random) and verifies the **Finished** message (a keyed hash of the entire handshake transcript). A replayed handshake will have different random values or an invalid Finished, causing it to be rejected.
- In TLS 1.3, the handshake transcript hash (the "handshake hash") is used to derive the Finished message, ensuring any replay is detectable.

**Threat modeled against:** Replay attacks where captured handshake or application data is re-sent.

---

## 5. Forward Secrecy (Perfect Forward Secrecy — PFS)

**Goal:** Ensure that the compromise of long-term keys (e.g., a server's private key) does not allow an adversary to decrypt previously recorded session traffic.

**How TLS achieves it:**
This goal is achieved by using **ephemeral key exchange** methods such as:
- **ECDHE** (Elliptic Curve Diffie-Hellman Ephemeral)
- **DHE** (Diffie-Hellman Ephemeral)

In these schemes, each session generates fresh, short-lived ephemeral keys. The session key is derived from a combination of the ephemeral DH shared secret and the server's long-term identity key. Because the ephemeral private keys are discarded after the session, compromising the server's long-term private key does not reveal past session keys.

> **Note:** Forward secrecy is *not* provided by static key exchanges (e.g., RSA key transport or static ECDH). Its inclusion is therefore a *design goal* of modern TLS (and is mandatory in TLS 1.3, which removed all non-ephemeral key exchange suites).

**Threat modeled against:** Compromise of long-term private keys and past-tape decryption attacks.

---

## Summary Table

| Security Goal         | Mechanism(s)                                  | Adversary Model          |
|-----------------------|-----------------------------------------------|--------------------------|
| Confidentiality       | Symmetric encryption (AES-GCM, ChaCha20…)    | Passive (eavesdropper)   |
| Integrity             | MAC / AEAD tags                               | Active (MITM)            |
| Authentication        | X.509 certificates, digital signatures        | Impersonator             |
| Replay Protection     | Sequence numbers, handshake transcript hash   | Replayer                 |
| Forward Secrecy*      | Ephemeral key exchange (ECDHE, DHE)           | Long-term key compromise |

*\*Forward secrecy is a goal of modern TLS; in TLS 1.2 it is an optional property achieved by choosing appropriate key exchange suites, whereas in TLS 1.3 it is mandatory.*

---

## Conclusion

The TLS protocol is designed to provide a secure communication channel over an insecure network by guaranteeing **confidentiality**, **data integrity**, **authentication**, **replay protection**, and (in modern deployments) **forward secrecy**. These goals work in concert: the handshake establishes authenticated identities and a shared secret, while the record layer protects all subsequent application data from both passive and active adversaries.
