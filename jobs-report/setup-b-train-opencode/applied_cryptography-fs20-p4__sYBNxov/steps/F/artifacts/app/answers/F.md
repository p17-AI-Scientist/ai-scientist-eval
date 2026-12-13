# Problem 4, Question F — TLS 1.3 0-RTT (Zero Round-Trip Time)

## Answer

## 1. Overview

**0-RTT** (Zero Round-Trip Time) is a feature introduced in TLS 1.3 (RFC 8446, Section 4.2.10) that allows a client to send application data in the very first message of a resumed session — the `ClientHello` — before any response from the server has been received. This eliminates the latency of a handshake entirely for resumed connections, reducing the connection setup time from 1-RTT (the full TLS 1.3 handshake) or 2-RTT (the TLS 1.2 handshake) to **zero round trips** after the first connection.

The feature is enabled through the **PSK (Pre-Shared Key) key-exchange mode**, which allows session resumption with an early-data option.

---

## 2. Benefits of 0-RTT

### 2.1 Latency Reduction

The most direct benefit is the elimination of handshake latency. For users on high-latency networks (mobile connections, cross-continental links, or networks with significant packet round-trip time), the TLS handshake can dominate the total page-load time. In real-world measurements:

- On a 100 ms RTT network, TLS 1.3's 1-RTT handshake adds **100 ms** of latency before any application data is sent.
- With 0-RTT, that 100 ms is **eliminated** — application data is sent immediately in the first packet.
- This can reduce Time to First Byte (TTFB) by up to 50–80% for resumed connections.

### 2.2 Improved User Experience for Resource-Intensive Applications

For applications that send substantial amounts of data at connection establishment (e.g., loading a web page with many resources, a video stream, or a real-time application that must establish a connection and immediately send data), 0-RTT allows that data to flow without waiting for the server's first response. This improves perceived responsiveness.

### 2.3 Reduced Network Load

Sending data in the first message means the server can begin processing the application request immediately, potentially reducing the total number of packets exchanged and improving throughput on lossy networks where TCP slow-start or TLS key availability limits the initial congestion window.

### 2.4 Enabling Time-Sensitive Applications

Applications that are sensitive to connection establishment time — such as live chat, online gaming, financial trading, or IoT sensor data — benefit from 0-RTT because the application protocol can begin before the full handshake completes.

---

## 3. How 0-RTT Operates

The 0-RTT feature relies on the PSK-based session resumption mechanism introduced in TLS 1.3. The process involves two phases: a **first connection** (which establishes the PSK) and a **resumed connection** (which uses 0-RTT).

### 3.1 Phase 1: Establishing the PSK (Normal Handshake)

On the first connection to a server, the client and server perform a standard TLS 1.3 1-RTT handshake:

1. **Client → Server**: `ClientHello` with a `key_share` extension (ECDHE public value).
2. **Server → Client**: `ServerHello`, `encrypted_extensions`, `certificate`, `certificate_verify`, `finished`.
3. **Client → Server**: `finished`.

During this handshake, both parties derive a **resumption PSK** for the session. Specifically, the PSK is derived from the handshake transcript and the shared secret:

$$
\text{resumption\_PSK} = \text{HKDF-Expand}(\text{resumption\_psk\_key}, \text{"resumption\_psk\_nb"}, \text{label}, 32)
$$

At the end of the handshake, the server sends a **`NewSessionTicket`** message to the client. This ticket contains:

- A **ticket nonce** (used as the PSK identity).
- The **PSK value** (the resumption secret, encrypted under the server's ticket key).
- A **lifetime** (maximum time the ticket is valid).
- A **ticket age_add** value (used to obfuscate the age of the ticket for replay protection).

The client stores this ticket and the associated resumption PSK.

### 3.2 Phase 2: Resuming with 0-RTT (Resumed Handshake)

When the client reconnects to the same server within the ticket's lifetime, it performs a 0-RTT resumed handshake:

1. **Client → Server**: `ClientHello` with:
   - A `psk_key_exchange_modes` extension indicating the client is offering a PSK in both modes (both the PSK-only mode and the PSK+ECDHE mode).
   - A `pre_shared_key` extension carrying the PSK identity (ticket nonce) and an **obfuscated ticket age** (the actual age of the ticket added to `age_add`, then truncated to 32 bits).
   - A `key_share` extension with fresh ECDHE public value (for PSK + ECDHE mode).
   - **Early data** (`early_data` extension): application-layer data sent alongside the `ClientHello`. The early data is encrypted under the resumption keys derived from the PSK.

2. **Server → Client**: The server may respond in one of three ways:

   **(a) Accept the 0-RTT data (successful 0-RTT)**:
   - `ServerHello` with the PSK identity selected.
   - `encrypted_extensions`, `certificate`, `certificate_verify`, `finished`.
   - The server processes the early data.

   **(b) Reject the 0-RTT data (PSK without early data)**:
   - `ServerHello` with the PSK identity selected, but **without** accepting early data.
   - The client then sends the application data normally (in a subsequent record after the handshake completes).

   **(c) Abort the connection (PSK rejected)**:
   - `ServerHello` without the PSK identity selected.
   - The client falls back to a full 1-RTT handshake.

3. **Client → Server**: `finished`. If the server accepted early data, the client also sends any remaining application data (after 0-RTT early data) in subsequent records.

### 3.3 Key Derivation for 0-RTT

The client derives 0-RTT (early-data) keys from the PSK before any server response is available:

$$
\text{early\_secret} = \text{HKDF-Extract}(\text{resumption\_PSK}, \text{0})
$$

$$
\text{derived\_secret} = \text{HKDF-Expand}(\text{early\_secret}, \text{hash("resumption\_psk\_nb" || transcript)}, \text{hash\_length})
$$

$$
\text{early\_traffic\_secret} = \text{HKDF-Expand}(\text{derived\_secret}, \text{"early traffic secret"}, \text{secret\_length})
$$

From the `early_traffic_secret`, the client derives:
- `early_key` — the AEAD encryption/decryption key for 0-RTT data.
- `early_nonce` — the initial nonce for 0-RTT data.

These keys are used to encrypt the early data sent in the `ClientHello`. The server, having stored the PSK from the `NewSessionTicket`, can similarly derive the same keys and decrypt the early data.

### 3.4 PSK + ECDHE Hybrid Mode

TLS 1.3 supports two PSK key-exchange modes:

- **PSK-only**: The resumption key is derived solely from the PSK (no ECDHE). This is faster but does not provide fresh forward secrecy.
- **PSK + ECDHE**: The resumption PSK is combined with a fresh ECDHE key exchange. The derived shared secret is:

$$
\text{shared\_secret} = \text{HKDF-Expand}(\text{shared\_secret}_{\text{ecdhe}} \parallel \text{PSK}, \text{info}, \text{length})
$$

This provides forward secrecy while still using the PSK as an additional source of randomness. In the 0-RTT case, the ECDHE exchange proceeds concurrently with the 0-RTT data, meaning the server can decrypt early data using the PSK-derived keys while simultaneously processing the ECDHE handshake.

---

## 4. Security Weaknesses of 0-RTT

### 4.1 Replay Attacks (The Primary Vulnerability)

**0-RTT data is vulnerable to replay attacks.** This is the most significant security weakness of the feature.

**Why replay is possible:** The early data is encrypted under keys derived from the PSK, and these keys are symmetric — both client and server possess them. The server has no way to distinguish between a **newly sent** 0-RTT message and a **replayed** copy of a previously sent 0-RTT message:

- The message is cryptographically valid (correct encryption, correct MAC/tag).
- The server cannot check whether this specific ciphertext was seen before, because it was sent in the `ClientHello` and the server may have already processed it.
- The PSK is shared, and both sides use the same keys — there is no server-side state that could serve as a nonce (the server's initial state when processing the `ClientHello` is identical to the state at the start of the previous session).

**Attack scenario:**
1. Alice sends a 0-RTT request to a bank's API to transfer \$1,000.
2. An attacker (Mallory) records the `ClientHello` containing Alice's 0-RTT early data (the transfer request).
3. Later, Mallory replays the same `ClientHello` with the same early data to the bank's server.
4. The server decrypts the early data under the PSK and **processes the transfer request again**.
5. The bank transfers \$1,000 a second time.

The server has no way to detect that this is a replay, because the early data arrives before the server has any state that would allow it to distinguish the first occurrence from a subsequent one.

### 4.2 Why Replay Cannot Be Prevented by the Protocol

The replay vulnerability is **inherent to the 0-RTT design** and cannot be fully mitigated within the TLS protocol itself:

- **No unique nonce**: In the PSK-only mode, the 0-RTT keys are derived solely from the PSK. There is no way to add a unique per-message value (like a server-generated nonce) because the server hasn't responded yet.
- **Even with PSK + ECDHE**: The early data is encrypted under PSK-derived keys, not under the combined PSK+ECDHE keys. The ECDHE exchange completes in the same round trip but after the early data is already encrypted. Therefore, the early data is not bound to the fresh ECDHE keys, and replay is still possible.
- **Server-side replay detection requires application-layer cooperation**: The application must implement its own replay detection (e.g., using request IDs, timestamps, or database-level idempotency checks). But this is not a TLS-level guarantee.

### 4.3 Application-Layer Constraints

Because of the replay vulnerability, the TLS 1.3 specification explicitly requires that **0-RTT data only be sent for idempotent requests**. RFC 8446, Section 4.2.10 states:

> The application must ensure that the 0-RTT data is safe to replay. This typically means restricting 0-RTT data to requests that have no side effects, or that are idempotent (e.g., HTTP GET requests, but not HTTP POST).

An **idempotent** request is one whose effect is the same regardless of whether it is executed once or multiple times. HTTP `GET`, `HEAD`, `OPTIONS`, and `TRACE` methods are typically idempotent. HTTP `POST`, `PUT` (when creating a new resource), and `PATCH` are generally not idempotent.

However, this is an **application-level policy**, not a protocol-level guarantee. The TLS protocol does not enforce that only idempotent requests use 0-RTT — it is up to the application developer to ensure this. A misconfigured or poorly designed application may use 0-RTT with non-idempotent requests, leaving users vulnerable to replay-based attacks.

### 4.4 Potential for Information Leakage in Replay

Even with idempotent requests, replay attacks can cause unintended consequences:

- **Rate limiting bypass**: If a server allows 100 requests per minute per user, an attacker can replay 100 recorded 0-RTT requests instantaneously, overwhelming the server.
- **Cache poisoning**: Replayed requests may update caches with stale or malicious data.
- **Resource exhaustion**: Even idempotent operations consume server resources (CPU, memory, database queries). A replay attack can amplify this by causing the same operation to be processed many times.

### 4.5 Replay Window Limited to Ticket Lifetime

The replay window for 0-RTT data is limited by the **ticket lifetime** — the server specifies how long a ticket is valid. Within this window, any recorded 0-RTT data can be replayed. Typical ticket lifetimes range from a few hours to several days.

$$
\text{Replay window} \le \text{ticket lifetime}
$$

This means an attacker has a finite window during which replayed data will be accepted, but within that window, there is no time limit on how many replays can succeed.

### 4.6 Mitigation: Server-Side Early-Data Replay Detection

Some server implementations mitigate replay by requiring the client to include **fresh randomness** in the early data (e.g., a nonce generated per connection). However, this defeats the purpose of 0-RTT — if the client must generate a fresh value that the server must verify, the server must already have state for the PSK, which it does, but this approach is non-standard and not widely deployed.

Another approach is **application-layer idempotency keys**: the client includes a unique identifier with each request, and the server tracks which identifiers have been processed. This is a common pattern in distributed systems but adds complexity and requires state on the server side.

### 4.7 Other Minor Concerns

- **Early traffic keys are not forward-secrecy protected (in PSK-only mode)**: In the PSK-only mode, if the PSK is compromised, the early-data keys can be derived, and all previously sent 0-RTT data can be decrypted. However, this is also true of normal session resumption in TLS 1.2.
- **Downgrade to no-0-RTT is possible but not vulnerable**: If the server chooses to reject early data (Option b above), the connection simply proceeds without 0-RTT. This is a safe fallback — the protocol ensures that 0-RTT is purely an optimization, not a requirement.

---

## 5. Summary of Trade-Offs

| Property | 0-RTT | Non-0-RTT |
|---|---|---|
| Latency | 0 round trips | 1-RTT |
| Security | Vulnerable to replay | Not vulnerable to replay |
| Forward secrecy | Depends on mode (PSK-only: no; PSK+ECDHE: yes) | Always present (ECDHE) |
| Use case suitability | Idempotent, read-only requests | All requests |
| Application changes required | Must restrict to idempotent requests | None |

---

## 6. Conclusion

TLS 1.3's 0-RTT feature is a valuable performance optimization that eliminates handshake latency for resumed connections by allowing application data to be sent in the first message. It operates through the PSK-based session resumption mechanism, with the client deriving 0-RTT keys from the stored PSK and encrypting early data under those keys. However, 0-RTT is inherently vulnerable to **replay attacks** because the server cannot distinguish a new 0-RTT message from a replayed copy. This vulnerability means 0-RTT should only be used with idempotent application-layer requests (e.g., HTTP GET), and applications must implement their own replay-detection mechanisms for non-idempotent operations. The trade-off between performance and security must be carefully managed by the application developer, as the TLS protocol itself does not enforce safe usage patterns.
