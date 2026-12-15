# Problem 4 – Question F

**Describe the 0‑RTT feature of TLS 1.3: its benefits, how it works, and its security weaknesses.**

---

## 1. What is 0‑RTT?

In TLS 1.3 the client may send **application data in the very first flight** of the handshake – *before* the server has finished processing the handshake and before the server’s Finished message is received.  This is called **0‑RTT data** (sometimes "early data").  It is only possible when the client possesses a **pre‑shared key (PSK)** that was obtained from a previous full handshake (via a *session ticket* or an externally configured PSK).

The term “0‑RTT” denotes *zero round‑trip time* latency for sending data on a resumed connection, as opposed to the usual one‑RTT required for a full handshake.

---

## 2. Operational Flow

Below is the high‑level message sequence for a 0‑RTT connection (simplified; extensions omitted).

```
# First (full) handshake – establishes PSK
Client → Server : ClientHello (no PSK) …
Server → Client : ServerHello, EncryptedExtensions, Certificate, …, Finished
Client → Server : Finished, NewSessionTicket (contains PSK)

# Subsequent connection – 0‑RTT
Client → Server : ClientHello (includes pre_shared_key extension with the PSK)
               + EarlyData (application data encrypted with the *early* traffic keys)
Server → Client : ServerHello (rejects or accepts 0‑RTT)
               + EncryptedExtensions, Finished
# If server accepted, it processes the early data after verifying the PSK.
```

### Key‑Derivation Details
1. The client **derives early traffic keys** (`early_secret → client_early_traffic_secret`) from the PSK **before** receiving the server’s `ServerHello`.  These keys are used to encrypt the early data.
2. The server, upon receiving the `ClientHello` with the PSK, **derives the same early secret** (if it still has the ticket and the ticket is still valid) and can immediately decrypt the early data.
3. After the server sends its `Finished`, both sides derive the **handshake traffic keys** and later the **application traffic keys** for the remainder of the session.

---

## 3. Benefits of 0‑RTT
| Benefit | Explanation |
|---------|-------------|
| **Reduced latency** | The client can start sending HTTP requests (or other application payload) without waiting for the server to finish the handshake, improving user‑perceived performance especially on high‑latency networks (mobile, satellite). |
| **Lower handshake overhead** | For repeated connections to the same server, the client reuses a PSK, avoiding the expensive (public‑key) key‑exchange computation. |
| **Energy savings on constrained devices** | Fewer round‑trips translate into less radio‑on time and CPU usage, which is valuable for IoT or battery‑powered clients. |
| **Better utilization of HTTP/2 & HTTP/3** | Early data can carry complete HTTP requests, allowing the server to immediately start processing and possibly respond with data in the same connection.

---

## 4. Security Weaknesses and Trade‑offs

### 4.1 Lack of Forward Secrecy for Early Data
- The early keys are derived **directly from the PSK** (or from a ticket that contains a secret static value).  If an adversary later compromises the PSK (e.g., by stealing the server’s ticket database or the client’s key store), all previously captured 0‑RTT ciphertexts can be decrypted.  By contrast, full handshake data enjoys forward secrecy because the session keys depend on an ephemeral DH exchange.

### 4.2 Replay Vulnerability
- Because the early data is encrypted **before the server authenticates the client**, a passive (or active) network attacker can simply **re‑transmit the same 0‑RTT record** to the server multiple times.  The server may process the request repeatedly, leading to **duplicate transactions** (e.g., double purchases, repeated POSTs).  TLS 1.3 therefore requires the **application layer** to be **replay‑tolerant** for any operation that may be sent as 0‑RTT.
- Some servers implement *anti‑replay* caches keyed by the PSK identifier and a nonce, but this is not part of the core TLS spec and adds state.

### 4.3 Server‑Side Policy and Selective Acceptance
- The server can **reject 0‑RTT** (by not sending the `early_data` extension in `EncryptedExtensions`).  If the server rejects, the client must retransmit the data after the handshake completes, incurring an extra round‑trip.  This conditional acceptance introduces a subtle performance‑security trade‑off.

### 4.4 Reduced Authentication Guarantees
- Early data is encrypted under keys that **do not bind the server’s certificate** (the server’s identity is not yet verified).  An attacker controlling a malicious server could accept the early data and later abort the handshake, causing the client to have sent data to the wrong party.  While the client can detect this after the handshake, the data may already have been processed.

### 4.5 Exposure to Downgrade‑to‑0‑RTT Attacks
- An active attacker could try to **force the use of 0‑RTT** on a connection that the server would otherwise reject (e.g., by stripping the server’s `early_data` rejection).  The specs mitigate this by binding the `early_data` extension to the transcript hash, but the risk remains if the server’s policy is permissive.

---

## 5. Practical Recommendations
1. **Use 0‑RTT only for idempotent, replay‑resistant operations** (e.g., `GET` requests, TLS‑protected DNS queries, or POSTs that include a unique nonce).
2. **Limit the lifetime of PSKs/tickets** (short expiration, bind them to client IP or TLS‑ALPN) to reduce the window of replay and forward‑secrecy loss.
3. **Implement server‑side anti‑replay caches** when feasible, especially for sensitive operations.
4. **Monitor and log early‑data usage** to detect anomalous patterns that could indicate abuse.

---

## 6. Summary
* **Benefit:** 0‑RTT eliminates the initial round‑trip for resumed connections, giving lower latency and reduced computational cost.
* **Operation:** The client encrypts early data with *early traffic keys* derived from a PSK obtained in a prior handshake; the server, if it still holds the matching ticket, can decrypt this data immediately.
* **Weaknesses:** The early keys lack forward secrecy, the data is replay‑able, server authentication is not yet bound, and the feature must be used with caution in applications that can tolerate duplicates.

When used correctly, 0‑RTT provides a valuable performance boost; when misused, it can expose the connection to replay and confidentiality risks.  Therefore TLS 1.3 makes 0‑RTT optional and clearly warns implementers of its security trade‑offs.
