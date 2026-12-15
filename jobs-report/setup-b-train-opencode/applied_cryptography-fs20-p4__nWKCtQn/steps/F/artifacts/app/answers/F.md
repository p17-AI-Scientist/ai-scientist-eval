# Problem 4 – Question F

**Describe the 0‑RTT feature of TLS 1.3.  Your answer should describe its benefits, its operation, and its security weaknesses.**

---

## 1. What is 0‑RTT?

`0‑RTT` (zero‑round‑trip time) is an optional TLS 1.3 extension that allows a client to **send application data on the first flight** of the handshake, i.e. **before the server has finished processing the handshake**.  It is enabled by the **`early_data`** extension (RFC 8446 §2.3) and a **session ticket** that the server previously issued during a full handshake.

The essential idea is:
1. The client and server have previously established a TLS 1.3 session and the server gave the client a **PSK (pre‑shared key) ticket**.
2. When the client later reconnects, it presents the ticket in the `ClientHello` and, together with the ticket, may attach *early data* (the first application payload).
3. The server, after decrypting and validating the ticket, can immediately start processing the early data **without waiting for a full handshake**.

If the server accepts the early data, the connection proceeds as a normal TLS 1.3 session; otherwise the server discards the early data and falls back to a regular 1‑RTT handshake.

## 2. Benefits of 0‑RTT

| Benefit | Why it matters |
|---------|-----------------|
| **Reduced latency** – The client can start sending useful data (e.g., an HTTP request) together with the `ClientHello`.  The round‑trip time between client and server is saved, which is valuable for high‑latency networks (mobile, satellite) and for protocols that require many short connections. |
| **Better user‑experience** – Web browsers can load a page with fewer network round‑trips, leading to faster perceived load time. |
| **Server‑side performance** – The server can pipeline decryption of the early data with ticket validation, potentially decreasing overall processing time. |
| **Stateless resumption** – The server does not need to keep per‑client state between connections; all needed information is encoded in the encrypted ticket, which also carries the PSK used for 0‑RTT. |

## 3. How 0‑RTT works (high‑level flow)

```
Client (has a previous TLS‑1.3 session)                Server
---------------------------------------------------------------
1. ClientHello
   - supported_versions = {TLS1.3}
   - pre_shared_key (PSK) identity = <ticket>
   - early_data extension = { max_early_data_size }
   - (optional) early_data = <application payload>
---------------------------------------------------------------
2. Server processes ClientHello
   - Decrypts ticket, extracts the PSK and the ticket's age.
   - Verifies ticket integrity, lifetime, and that the client IP/ALPN match.
   - If ticket is acceptable, derives the **early secret** from the PSK.
   - Derives the early traffic keys (AEAD key, IV, nonce) using the early secret.
   - Decrypts the early_data (if present).
   - Sends ServerHello (with its own key_share) and possibly a `reject_early_data` alert if it refuses the early data.
   - Sends EncryptedExtensions, Certificate, etc., all encrypted with **handshake traffic keys** (derived from the (EC)DHE exchange).
---------------------------------------------------------------
3. Client receives ServerHello
   - Computes handshake secret, derives handshake traffic keys.
   - Decrypts the server's encrypted messages.
   - Sends Finished (encrypted with handshake keys).
---------------------------------------------------------------
4. Server processes client's Finished, sends its own Finished.
   - At this point the connection is fully established; both sides now use **application traffic keys** derived from the handshake secret.
   - If early data was accepted, the server already delivered it to the application layer; otherwise the client must retransmit the data after the 1‑RTT handshake.
```
**Key points**:
- The **early secret** is derived *solely* from the PSK, not from the (EC)DHE exchange.
- Early data **cannot obtain forward secrecy**, because the PSK is static for the lifetime of the ticket.
- The client must indicate the maximum amount of early data it will send (`max_early_data_size`) – the server may enforce a lower limit.

## 4. Security weaknesses of 0‑RTT

| Weakness | Explanation |
|----------|-------------|
| **Replay attacks** – The early data is encrypted with a key derived only from a **static PSK**.  An attacker who records the early traffic can replay it to the server later (within the ticket’s validity window).  The server cannot distinguish a replay because the early traffic keys are the same for each use of the ticket.  Consequently, TLS 1.3 requires the application layer to treat early data as **non‑idempotent** only if the server explicitly supports anti‑replay mechanisms (e.g., using a nonce or a server‑maintained cache). |
| **Loss of forward secrecy** – Since the early secret does not involve the (EC)DHE exchange, compromising the PSK (or the server’s ticket‑encryption key) reveals **all early data** encrypted with that ticket, even after the connection completes. |
| **Reduced server authentication guarantees** – The server processes early data before it has sent its Certificate and before the client has verified the server’s identity.  If the server later aborts the handshake (e.g., due to an invalid ticket), the early data may have been delivered to a malicious entity that pretended to be the server during the initial flight (a *pre‑authentication* attack). |
| **Increased DoS surface** – A malicious client can send large amounts of early data, forcing the server to allocate resources for decryption before having verified that the client is legitimate.  Servers typically limit the allowed early data size, but the risk remains. |
| **Complexity in application protocols** – Applications must be designed to tolerate **duplicate or missing** early data.  For protocols that are not naturally idempotent (e.g., POST requests that cause state changes), developers must either disable 0‑RTT or implement explicit replay detection. |

### Mitigations prescribed by the spec
- **Ticket lifetime** – Servers should make tickets short‑lived (e.g., a few minutes) to limit replay windows.
- **Replay detection** – Servers may keep a cache of recently seen early-data nonces or hashes (if the application can provide a unique identifier) and reject duplicates.
- **Application‑level idempotency** – Use 0‑RTT only for safe methods (e.g., GET, DNS‑over‑HTTPS queries) that do not cause irreversible side effects.
- **Disable early data** – Many deployments simply turn off the `early_data` extension for sensitive services.

## 5. Summary

- **Benefit**: 0‑RTT removes one network round‑trip, giving faster connection establishment and better performance for short‑lived connections.
- **Operation**: The client presents a previously obtained **PSK ticket** in its `ClientHello`, optionally attaches **early data**, and the server, after decrypting and validating the ticket, can immediately decrypt and process that data before completing the full handshake.
- **Security weaknesses**: The early data lacks forward secrecy and is vulnerable to **replay attacks**, because the encryption key is static.  It also reduces the guarantees of server authentication during the early phase and can increase the server’s exposure to DoS.  Consequently, 0‑RTT should be used only for **idempotent, replay‑tolerant** operations, and servers should enforce short ticket lifetimes and optional replay‑detection mechanisms.
