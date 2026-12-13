# Problem 4 – Question F

**Describe the 0‑RTT feature of TLS 1.3.  Include its benefits, its operation, and its security weaknesses.**

---

## 1. What is 0‑RTT?

In TLS 1.3 *0‑RTT data* (also called **early data**) is application payload that the client may send **in the first flight** of the handshake, i.e. **before the server has finished its cryptographic handshake**.  The client can therefore transmit request data without waiting for the usual round‑trip that establishes the shared secret.

The feature is optional; a client only uses it when it possesses a *valid PSK* (pre‑shared key) derived from a previous TLS 1.3 session with the same server.

---

## 2. Benefits (Why 0‑RTT is attractive)

| Benefit | Explanation |
|---------|-------------|
| **Reduced latency** | The client can send the HTTP request (or any application payload) together with the `ClientHello`, eliminating the extra RTT required for the normal TLS handshake.  This is especially valuable for high‑frequency, short‑lived connections (e.g., REST APIs, multiplexed HTTP/2 or HTTP/3). |
| **Improved user‑experience** | For interactive web browsing, the perceived page‑load time drops because the TLS handshake no longer adds delay after the TCP three‑way handshake. |
| **Better utilization of high‑latency networks** | In satellite or mobile networks where each RTT may be hundreds of milliseconds, 0‑RTT can cut the total connection establishment time roughly in half. |
| **Stateless server support** | Because the client holds the PSK, the server need not retain per‑client state between connections; the PSK can be stored in a cookie or token and validated on each new connection. |

---

## 3. How 0‑RTT Works (Operational Steps)

### 3.1. Prerequisite: PSK Establishment

1. **Full Handshake (Initial Connection)** – The client performs a regular TLS 1.3 handshake (1‑RTT) with a server that supports session tickets.
2. **Ticket Issuance** – After the handshake, the server sends a **NewSessionTicket** containing:
   - `ticket` (encrypted PSK material).
   - `ticket_lifetime` and `ticket_age_add` (used to compute ticket age).
   - Optional *early data* indication (`early_data` extension) that the server is willing to accept early data in future resumptions.
3. **Client Stores PSK** – The client stores the ticket together with the selected cipher suite and the server’s identity.

### 3.2. 0‑RTT Handshake (Resumed Connection)

| Message | Direction | Contents | Notes |
|--------|-----------|----------|-------|
| **ClientHello** | Client → Server | - `supported_versions = 0x0304` (TLS 1.3)<br> - `pre_shared_key` extension containing the PSK (derived from the ticket)<br> - `early_data` extension (indicates amount of early data the client intends to send) | The PSK is bound to the chosen cipher suite and to the hash of the transcript (which at this point is empty). |
| **Early Application Data** | Client → Server (same UDP/TCP packet as ClientHello) | Application payload (e.g., HTTP request) encrypted with **early‑data keys** derived from the PSK. | The keys are computed **before** the server’s `ServerHello` because the PSK already supplies the secret. |
| **ServerHello** | Server → Client | - Echoes the chosen cipher suite (must match the one used for the PSK).<br> - `key_share` for the (EC)DHE exchange (used for *handshake* traffic).
| Server processes the PSK; if it accepts the ticket, it can immediately decrypt the early data using the early‑data keys. |
| **Encrypted Extensions / Certificate / …** | Server → Client | Handshake messages protected with the newly derived *handshake* traffic keys (from the DH exchange). |
| **Finished** (both sides) | Server → Client, then Client → Server | Verify that the entire handshake transcript (including the early data) matches the authentication tags. |

### 3.3. Key Derivation Details

1. **Early‑Secret** – `early_secret = HKDF‑Extract(0, PSK)` (the PSK is the input keying material; the salt is zero).
2. **Derived‑Secret for Early Data** – `early_data_secret = HKDF‑Expand‑Label(early_secret, "c e traffic", Hash(empty))`.
3. **Early Traffic Keys** – From `early_data_secret` the client derives `client_early_write_key` and `client_early_write_iv` (used to encrypt the early data).
4. **Handshake‑Secret** – After the server’s DH share is received, both parties compute the DH shared secret and then derive the *handshake secret*.  This secret is **independent** of the early secret, providing forward secrecy for the rest of the session.

---

## 4. Security Weaknesses of 0‑RTT

### 4.1. Replay Attacks

- **Stateless nature** – Early data is encrypted with keys derived solely from the PSK; the server does **not** have a fresh handshake secret that binds the data to the current handshake.
- An active attacker who can capture the early data packet can **re‑inject** it on a later connection (or on a different connection to the same server) because the server will derive the same early‑data keys from the same PSK.
- Mitigation: Servers must treat early data as **replay‑prone** and either:
  - **Reject** all early data (disable 0‑RTT),
  - **Make it idempotent**, or
  - **Maintain a replay cache** keyed by a unique identifier (e.g., a nonce inside the application payload).  This defeats the stateless advantage.

### 4.2. Lack of Forward Secrecy for Early Data

- The early‑data keys are derived **only** from the PSK, not from the (EC)DHE exchange.  If the PSK is ever compromised (e.g., the server’s ticket‑encryption key is leaked), **all early data encrypted with that PSK can be decrypted**, even if the DH secret for the handshake remains secret.
- Thus, 0‑RTT data does **not** enjoy the forward‑secrecy guarantee that the rest of the TLS 1.3 session provides.

### 4.3. Downgrade / Version‑Rollback Attacks

- An attacker could attempt to *strip* the `early_data` extension from the `ClientHello`, forcing the server to fall back to a full 1‑RTT handshake.  This does not give the attacker direct advantage, but it removes the performance benefit and may lead the client to send sensitive data in later retransmissions.
- The protocol mitigates this with the `supported_versions` extension and by requiring the server to explicitly indicate acceptance of early data via the `early_data` extension in the `NewSessionTicket`.

### 4.4. Amplification Risks

- Because the client can send a large amount of early data before the server has verified the ticket, an attacker can use a **reflector** to cause the client to send large payloads to a victim server (amplification).  This is less severe than typical DoS because the server still must process the early data, but the attacker can inflate traffic volume.

### 4.5. Compatibility and Deployment Caveats

- Not all servers support 0‑RTT; a client must gracefully fall back to a normal handshake.
- Some middleboxes erroneously buffer early data or mishandle the `early_data` extension, causing connection failures.
- The `NewSessionTicket` may have a limited lifetime; using an expired ticket for 0‑RTT is prohibited and leads to handshake failure.

---

## 5. Summary

- **Benefits:** 0‑RTT removes one round‑trip from the TLS handshake, lowering latency and improving performance for short‑lived connections, especially over high‑latency links.
- **Operation:** The client resumes a previous TLS 1.3 session by presenting a PSK (derived from a server‑issued ticket) in the `ClientHello`.  It can then encrypt and send application data using *early‑data keys* derived solely from that PSK, before the server’s `ServerHello` is received.  After the server accepts the ticket, it processes the early data and proceeds with a normal 1‑RTT handshake to establish forward‑secrecy for the remainder of the session.
- **Security Weaknesses:** Early data lacks forward secrecy, is vulnerable to replay attacks, may be replayed by an active adversary unless the server implements additional replay protection, and can be used for amplification attacks.  Consequently, servers often restrict the kinds of operations that may be performed with 0‑RTT (e.g., read‑only HTTP GET, idempotent APIs) or disable the feature entirely.

Understanding these trade‑offs allows engineers to decide whether the latency gains of 0‑RTT outweigh the reduced security guarantees for a given application.
