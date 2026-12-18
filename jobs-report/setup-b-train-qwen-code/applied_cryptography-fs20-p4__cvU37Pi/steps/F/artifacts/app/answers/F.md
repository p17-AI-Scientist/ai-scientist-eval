# Problem 4 – Question F

**Describe the 0‑RTT feature of TLS 1.3. Include its benefits, how it works, and the security weaknesses it introduces.**

---

## 1. What is TLS 1.3 0‑RTT?

TLS 1.3 introduced **early data** (commonly called *0‑RTT* because the client can send application data “zero round‑trip‑times” after the initial `ClientHello`).  When a client has previously completed a full TLS 1.3 handshake with a given server and obtained a **PSK (pre‑shared key) ticket**, it may reuse that PSK on a later connection and start sending data immediately, before the server has finished authenticating the client or deriving the final traffic keys.

The 0‑RTT data is encrypted with keys derived **only from the PSK** (and the cryptographic hash of the handshake transcript up to the `ClientHello`).  The server processes the data after it verifies the PSK and the associated ticket.

---

## 2. Benefits of 0‑RTT
| Benefit | Explanation |
|---------|-------------|
| **Reduced latency** | In a normal TLS 1.3 handshake the client must wait for the server’s `ServerHello` and the subsequent `Finished` exchange before any application payload can be transmitted (1 RTT).  With 0‑RTT, the client can send data immediately after the `ClientHello`, eliminating that round‑trip.  For high‑latency networks (mobile, satellite) the saved RTT can be noticeable (tens to hundreds of milliseconds). |
| **Faster page loads / request‑response cycles** | Web browsers can issue HTTP requests (e.g., GET/POST) in the first flight, allowing the server to start processing and responding faster.  This is especially useful for APIs that are called repeatedly from the same client. |
| **Better user experience** | Applications that must display data quickly after a reconnection (e.g., instant‑messaging, real‑time dashboards) benefit from the near‑instantaneous start of encrypted communication. |
| **Energy efficiency** | Fewer round‑trips mean less radio‑interface activity on mobile devices, extending battery life. |

---

## 3. How 0‑RTT Operates (High‑level flow)
1. **Initial Full Handshake (Setup Phase)**
   - The client performs a normal TLS 1.3 handshake, establishing a **session ticket** (`NewSessionTicket`).
   - The ticket contains an encrypted PSK and metadata (ticket lifetime, age add, etc.).  The ticket is encrypted with a server‑side secret known only to the server.
2. **Ticket Storage**
   - The client stores the ticket (including the PSK) locally, together with the **associated server name** and the **hash of the transcript** up to the `ServerHello`.  The ticket also includes a **ticket age add** value used to calculate the *PSK age* on reuse.
3. **Resumption with 0‑RTT**
   - The client sends a new `ClientHello` that includes the `psk_mode` extension set to **psk_ke** (pre‑shared key with early data) and a list of PSKs, the first of which is the stored PSK from the previous session.
   - The `ClientHello` also contains the **early data extension** (`early_data`) indicating the length of the data the client intends to send.
4. **Early Data Transmission**
   - Immediately after the `ClientHello`, the client encrypts and sends its application data using the **early‑data traffic keys** derived from the PSK and the current `ClientHello` hash (see RFC 8446, Section 4.2.10).  The data is placed in TLS records with content type `application_data` and the length indicated earlier.
5. **Server Processing**
   - Upon receiving the `ClientHello`, the server looks up the PSK using the ticket information.  If the ticket is still valid (not expired, matches the server name, and the server’s secret can decrypt it), the server derives the same early‑data keys.
   - The server **accepts** the early data **iff** it is willing to do so (servers may reject early data for security policy reasons).  If accepted, the server processes the data *before* sending its own `ServerHello`.
6. **Handshake Completion**
   - The server sends `ServerHello`, `EncryptedExtensions`, `Certificate`, `CertificateVerify`, and `Finished` messages.  The client then derives the normal 1‑RTT traffic keys, which replace the early‑data keys for subsequent packets.
   - Both sides now have a fully authenticated session; any data that was sent early remains encrypted with the early‑data key and cannot be re‑keyed.

---

## 4. Security Weaknesses of 0‑RTT

| Weakness | Reason / Impact |
|----------|-----------------|
| **Replay attacks** | The early‑data keys are derived *only* from the PSK, which does not incorporate any fresh secret contributed by the server in the new handshake.  Consequently, an attacker who captures 0‑RTT packets can replay them to the server later (within the ticket’s lifetime).  The server cannot differentiate a replayed record from a fresh one because the early‑data MAC validates correctly.  To mitigate this, servers must treat 0‑RTT data as potentially replayed, e.g., by making the operation **idempotent**, using **anti‑replay caches**, or avoiding side‑effects (no state‑changing POSTs). |
| **Lack of forward secrecy for 0‑RTT data** | 0‑RTT keys are derived solely from the PSK; they are *not* combined with an (EC)DHE exchange that provides forward secrecy.  If the server’s PSK‑encryption secret is ever compromised, an adversary can decrypt all previously recorded 0‑RTT data that used that PSK. |
| **Reduced server authentication before processing** | The server processes application data *before* it has verified the client’s certificate (if client authentication is required) and before it has completed the full handshake.  This opens a window for **resource‑exhaustion** or **application‑level attacks** (e.g., sending malformed or malicious early data). |
| **Limited confidentiality of early data** | Because early data is encrypted with a key that may be reused across many connections, the **key lifetime** is longer than a typical 1‑RTT traffic key (which is fresh per handshake).  This can make the early‑data key a more attractive target for cryptanalysis. |
| **Potential downgrade to non‑forward‑secret mode** | If a server erroneously accepts a PSK ticket that was generated with a *static* RSA key‑exchange (only possible in older implementations), the resulting early data may lack FS.  TLS 1.3 forbids such suites, but legacy interop scenarios can still arise. |
| **Ticket‑binding attacks** | An attacker who can obtain a valid ticket (e.g., via a server‑side leak) can present it to a different server that shares the same ticket‑encryption secret, leading to cross‑site replay.  Proper isolation of ticket‑encryption keys per‑origin mitigates this. |

### Mitigations Recommended by the TLS 1.3 Specification
- **Server‑side early‑data rejection**: Servers may disable 0‑RTT entirely or only enable it for safe HTTP methods (GET, HEAD) and for idempotent APIs.
- **Replay detection**: Maintain a cache of recently seen early‑data identifiers (e.g., using a hash of the early data and ticket age) to drop duplicates.
- **Short ticket lifetimes**: Limit the validity of PSK tickets (e.g., to a few minutes or hours) to reduce the replay window.
- **Application‑level safeguards**: Design protocols such that early data does not cause state changes unless the client later proves possession of the full 1‑RTT keys (e.g., by confirming with a post‑handshake request).

---

## 5. Summary
- **Benefits** – 0‑RTT eliminates one full round‑trip, yielding lower latency, faster page loads, and better user experience, especially on high‑latency links.
- **Operation** – The client reuses a PSK ticket from a previous session, sends the `ClientHello` with the early‑data extension, and immediately transmits encrypted application data using keys derived from that PSK. The server validates the ticket, optionally accepts the early data, and then completes the regular TLS 1.3 handshake.
- **Security weaknesses** – The early data lacks forward secrecy, is vulnerable to replay attacks, may be processed before full server authentication, and relies on long‑lived PSK material.  Mitigations involve careful server configuration, replay detection, and designing the application protocol to treat early data as non‑authoritative.

Thus, while 0‑RTT provides a valuable performance improvement, it must be used with a clear understanding of its reduced security guarantees and appropriate defensive measures.
