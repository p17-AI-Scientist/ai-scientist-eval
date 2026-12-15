# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 1

You are taking a written university "Applied Cryptography" exam.

# Problem 4 (25 points)

## Problem context

This question concerns the TLS protocol.

## Question A (4 points)

What are the main security goals of the TLS Protocol?

## How to submit

Write your complete answer to `/app/answers/A.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 1

# Problem 4, Question A — Main Security Goals of the TLS Protocol

## Overview

The Transport Layer Security (TLS) protocol, specified in [RFC 5246] (TLS 1.2) and [RFC 8446] (TLS 1.3), is designed to provide secure communications over a network by establishing an encrypted link between a client and a server. Its security goals can be formally stated as follows.

---

## 1. Privacy (Confidentiality)

**Goal:** Prevent any eavesdropper from learning the content of data transmitted between the client and the server.

**How TLS achieves it:** During the handshake, the parties negotiate a set of symmetric session keys. All subsequent application data is encrypted under these keys using symmetric encryption (e.g., AES in GCM or ChaCha20-Poly1305 mode in TLS 1.3). Since only the authenticated client and server possess the session keys, an adversary who intercepts the traffic cannot decrypt the ciphertext.

**Important notes:**
- Confidentiality is end-to-end for the TLS connection itself (client ↔ server). It does *not* protect against endpoint compromise.
- TLS 1.3 restricts ciphersuites to AEAD modes, strengthening confidentiality guarantees.
- The handshake itself is protected from passive eavesdroppers only in TLS 1.3 (via the PSK and key-share extensions); in TLS 1.2, some handshake messages are sent in the clear.

---

## 2. Data Integrity (Message Integrity)

**Goal:** Prevent any adversary from modifying, inserting, or deleting application data in transit undetected.

**How TLS achieves it:** TLS uses a Message Authentication Code (MAC) in TLS 1.2 (as HMAC computed over the ciphertext, i.e., Encrypt-then-MAC) and AEAD modes in TLS 1.3. Every record sent over the TLS channel includes an integrity tag. Any tampering — even a single-bit flip — causes decryption or verification to fail, and the connection is terminated.

**Important notes:**
- Integrity applies to all TLS records (including application data, alerts, and change_cipher_spec in TLS 1.2).
- TLS guarantees *sequence integrity*: reordering or replaying records is detected via record sequence numbers.

---

## 3. Authentication

**Goal:** Ensure that the communicating parties know the identity of their peer, so they can be confident they are talking to whom they expect.

**How TLS achieves it:**
- **Server authentication (mandatory):** The server presents an X.509 certificate containing its public key, signed by a trusted Certificate Authority (CA). The client verifies the certificate chain up to a trusted root, checks validity dates, and may validate the server identity via the Subject Alternative Name (SAN) field against the expected hostname.
- **Client authentication (optional):** The client may also present a certificate during the handshake (CertificateRequest / ClientCertificate), enabling mutual TLS (mTLS).
- In TLS 1.3, the key exchange mechanism (e.g., (EC)DHE) inherently authenticates the holder of the static private key corresponding to the certificate.

**Important notes:**
- TLS does *not* authenticate the end-application semantics (i.e., it authenticates the transport endpoint, not the logical user or service at the application layer).
- In PSK-only or DTLS-SRTP modes, authentication can rely on pre-shared keys instead of certificates.

---

## 4. Key Exchange and Secrecy (Forward Secrecy)

**Goal:** Establish fresh session keys for each connection, and ensure that compromise of long-term keys does not compromise past session keys (forward secrecy / perfect forward secrecy, PFS).

**How TLS achieves it:**
- The TLS handshake uses asymmetric key exchange to negotiate a shared premaster secret. In TLS 1.2, this can be done via RSA key transport or (EC)DHE. In TLS 1.3, only (EC)DHE key agreement is supported (RSA key transport has been removed).
- Because TLS 1.3 mandates ephemeral Diffie-Hellman for every connection, all TLS 1.3 sessions provide perfect forward secrecy: if a server's long-term private key is compromised in the future, an attacker still cannot decrypt previously captured traffic.

**Important notes:**
- Forward secrecy is a critical property for long-term confidentiality in the face of key compromise.
- TLS 1.3 also achieves *resumption secrecy*: session tickets and PSK resumption keys are derived such that a single long-term ticket key compromise does not retroactively decrypt prior sessions.

---

## 5. Reliability and Ordering

**Goal:** Ensure that data is delivered in the correct order and without duplication.

**How TLS achieves it:** Each TLS record carries a 64-bit sequence number that is used as part of the authenticated encryption input. Because the sequence number is cryptographically bound to the ciphertext, replaying or reordering records causes authentication failures.

**Important notes:**
- TLS is built on top of TCP (in most deployments), which already provides reliability and ordering at the transport layer. TLS's sequence numbers add an additional cryptographic guarantee, protecting against a compromised TCP layer or a malicious intermediate.

---

## 6. Non-Repudiation (Not a Goal of TLS)

**Note:** TLS does *not* provide non-repudiation. Both the client and server share the same symmetric session keys, so either party can generate or forge MAC-encrypted records. Neither party can prove to a third party which side sent a particular message. For non-repudiation, application-layer digital signatures (e.g., S/MIME, detached signatures) are required.

---

## Summary Table

| Security Goal | Achieved? | Mechanism |
|---|---|---|
| **Confidentiality** (Privacy) | Yes | Symmetric encryption with negotiated session keys |
| **Integrity** (Message Authenticity) | Yes | MAC (TLS 1.2) / AEAD (TLS 1.3) on every record |
| **Authentication** | Yes (server mandatory; client optional) | X.509 certificates; optionally pre-shared keys |
| **Forward Secrecy** | Yes (TLS 1.3 guaranteed; TLS 1.2 optional) | Ephemeral (EC)DHE key exchange |
| **Ordering / Replay Protection** | Yes | 64-bit record sequence numbers in AEAD |
| **Non-Repudiation** | No | Symmetric keys — both parties hold the same secrets |

---

## References

- Dierks, T. and Rescorla, E., "The Transport Layer Security (TLS) Protocol Version 1.2," RFC 5246, August 2008.
- Rescorla, E., "The Transport Layer Security (TLS) Protocol Version 1.3," RFC 8446, August 2018.
- Rescorla, E. and Schneider, F., "Securing the Transport Layer in DNS (dns-over-https and dns- over-tilt): Security Considerations," BCP 141.
- Krawczyk, H., "The Order of Encryption and Authentication for Protecting Communications (or: How Secure Is SSL?)," CRYPTO 2001.
