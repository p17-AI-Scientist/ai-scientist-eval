**/app/answers/E.md**

# Question E – TLS 1.3: Why a major overhaul and what the new version adds  

TLS 1.3 was published in 2018 as a clean‑room redesign of the Transport Layer Security protocol.  
The redesign was driven by both **security** and **performance** shortcomings that had accumulated in the legacy (TLS 1.0–1.2) specifications after more than two decades of incremental extensions.  

Below we first explain why the overhaul was necessary, then enumerate the most important enhancements introduced by TLS 1.3.

---

## 1. Why a major overhaul was needed?  

| Reason | What went wrong in earlier versions | Consequence for security or performance |
|--------|-------------------------------------|------------------------------------------|
| **Handshake complexity and latency** | TLS 1.0–1.2 required **2–3 round‑trips** (≈ 2 RTT) to finish the handshake when using RSA‑key‑exchange, and even more when using (EC)DHE with client authentication. The protocol also carried many optional extensions (renegotiation, session tickets, fallback, etc.). | Each extra RTT adds ∼ 100 ms on a typical wide‑area network, which hurts latency‑sensitive applications (web, VoIP). |
| **Lack of mandatory forward secrecy** | RSA key‑exchange (still permitted in TLS 1.2) yields a *pre‑master secret* that is encrypted with the server’s long‑term RSA key. If that private key is ever compromised, all past sessions encrypted with it can be decrypted. | Violates the modern expectation that compromise of a long‑term key must not endanger past traffic. |
| **Legacy cryptographic primitives** | TLS 1.2 still allowed MD5, SHA‑1, RC4, CBC‑mode block ciphers, non‑AEAD constructions, and EXPORT‑strength suites. Many of these have been broken (e.g., BEAST, Lucky 13, RC4 biases). | Presence of weak algorithms left implementations vulnerable to downgrade or “fallback” attacks. |
| **Insecure downgrade and renegotiation mechanisms** | The *fallback* signaling (RFC 7507) and the *Renegotiation Indication Extension* (RFC 5746) were added as patches after attacks had already been demonstrated (e.g., the “TLS downgrade” attack, “TLS renegotiation” attack). | Protocol state‑machine became fragile; implementers had to patch multiple edge‑cases. |
| **Unclear key‑schedule and replay protection** | Earlier versions mixed several key‑derivation functions (PRFs) and did not bind the transcript of handshake messages tightly to the traffic keys. 0‑RTT data (added in TLS 1.3) needed a clean, formally‑verified key schedule. | Potential for replay attacks and for attackers to tamper with handshake transcripts without detection. |
| **Feature bloat** | Optional constructs such as **secure renegotiation**, **client‑certificate authentication**, **session‑ticket** handling, *ALPN*, *SNI*, *OCSP stapling*, etc., were scattered throughout the spec and often interacted in surprising ways. | Hard for implementers to reason about correctness; many implementations shipped with bugs that were later exploited (e.g., Heartbleed, POODLE). |

Because the TLS specifications had grown **incrementally** rather than being refactored, fixing one problem often required adding another compatibility shim, which in turn introduced new attack surfaces.  The IETF concluded that a **clean redesign** would be simpler, safer, and enable a modern performance profile.

---

## 2. Main enhancements of TLS 1.3 compared with TLS 1.0–1.2  

### 2.1. Drastic reduction of handshake latency  

* **1‑RTT full handshake** – The client sends a *ClientHello* containing a random, a list of supported groups and signature algorithms, and a **key‑share** (ECDHE public value). The server replies with a *ServerHello* that selects a group, provides its own key‑share, and immediately derives the handshake traffic keys. Application data can be sent after the server’s **Finished** message, i.e. after **one** round‑trip.  
* **0‑RTT early data** – If a session is resumed with a previously issued *PSK*, the client may encrypt application data *immediately* in the first flight (no waiting for the server’s Finished). Replay resistance is provided by the server’s anti‑replay cache.  

Result: typical HTTPS page loads shrink by ~ 30 % on high‑latency links.

### 2.2. Mandatory forward secrecy  

* **Only (EC)DHE key‑exchange** is allowed. RSA key‑transport and static Diffie‑Hellman cipher suites have been **removed**.  
* The handshake always yields an **ephemeral Diffie‑Hellman** secret that is mixed into the key‑schedule via HKDF. Even if the server’s long‑term signing key is compromised later, past session keys remain unrecoverable.

### 2.3. Simplified and safer cryptographic choices  

| Removed from TLS 1.3 | Reason for removal |
|----------------------|-------------------|
| RSA key‑exchange, static DH, DH_DSS, DH_RSA | No forward secrecy |
| MD5, SHA‑1, MD5‑based PRF, RC4, DES, 3DES, CBC‑mode block ciphers | Known practical attacks (BEAST, Lucky13, SWEET32, RC4 biases) |
| EXPORT‑strength suites | Too weak; easy to brute‑force |
| Non‑AEAD modes (CBC with HMAC) | Vulnerable to padding/oracle attacks |
| Legacy renegotiation | Complex, prone to attacks (renegotiation DoS, injection) |

Only **AEAD** ciphers are permitted, currently:

* AES‑128‑GCM / AES‑256‑GCM  
* ChaCha20‑Poly1305 (preferred on platforms without hardware AES)  

All cipher suites are expressed as **TLS\_AES\_128\_GCM\_SHA256**, **TLS\_CHACHA20\_POLY1305\_SHA256**, etc., making the *hash* part of the suite explicit (it is used in the HKDF extract step).

### 2.4. Uniform, formally‑verified key‑schedule  

* TLS 1.3 uses **HKDF‑Extract/Expand** (RFC 5869) with the handshake transcript as input.  
* The transcript (hash of every handshake message seen so far) is **bound** to every derived secret, preventing an attacker from swapping or replaying handshake messages without detection.  
* The schedule produces distinct secrets for: early data, handshake traffic, application traffic (client‑ and server‑side), and resumption (PSK).  

This eliminates the bewildering mixture of PRFs in TLS 1.2 (MD5 / SHA‑1 based) and removes known weaknesses in the older PRF construction.

### 2.5. Integrated support for session resumption and early data  

* **PSK‑based resumption** is now a first‑class citizen. The client can offer a *pre‑shared key* derived from a previous session ticket; the server may accept it and skip the full DH exchange.  
* The same PSK can be combined with a fresh DH share to obtain *PSK‑DHE* mode, offering forward secrecy even when a PSK is used.

### 2.6. Removal of legacy extensions and simplification of the state machine  

* The *secure renegotiation* extension, *fallback* signaling, and many obsolete alert codes have been eliminated.  
* The **record layer** now encrypts **both** the payload *and* the 5‑byte TLS header (except the explicit content type for inner plaintext length). This eliminates the “record‑splitting” attacks that plagued earlier CBC modes.  
* Alerts are now encrypted as regular records, reducing side‑channel leakage.

### 2.7. Post‑handshake authentication (optional)  

* After the 1‑RTT handshake, the server may request a *client certificate* via a **CertificateRequest** in a post‑handshake message. This allows authentication *without* inflating the initial handshake latency, useful for mutual‑TLS scenarios.

### 2.8. Formal security proofs and better spec clarity  

* TLS 1.3 was designed alongside a **provably secure model** (the *authenticated and confidential channel* model). The RFC explicitly states the security properties that have been proven (forward secrecy, authentication, integrity).  
* The specification is considerably shorter (≈ 30 pages) and avoids the “optional‑if‑you‑implement‑it‑else‑ignore‑it” style that made previous versions hard to implement correctly.

---

## 3. Summary  

TLS 1.3’s overhaul was compelled by a **legacy‑laden protocol** that suffered from:

* high latency and handshake complexity,
* optional (often insecure) cryptographic algorithms,
* missing forward secrecy,
* downgrade and renegotiation pitfalls, and
* a fragmented key‑derivation process.

The redesign addresses these issues by **streamlining the handshake**, **forcing forward secrecy**, **restricting cipher suites to modern AEAD constructions**, **eliminating insecure legacy features**, and **introducing a clean HKDF‑based key schedule**. The net effect is a protocol that is **faster (1‑RTT, optional 0‑RTT)**, **simpler to implement securely**, and **more robust against known cryptanalytic and implementation attacks**—the essential improvements required for modern Internet traffic.
