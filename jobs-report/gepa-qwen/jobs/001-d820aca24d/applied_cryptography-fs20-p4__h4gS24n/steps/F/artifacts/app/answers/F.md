# Problem 4F — TLS 1.3 0-RTT (Zero Round-Trip Time)

## 1. Benefits of 0-RTT

### 1.1 Elimination of Handshake Latency for Resumed Connections

The primary benefit of 0-RTT is that a client connecting to a server it has previously communicated with can send **application data in the very first message** (piggybacked on the ClientHello). This eliminates the full round-trip cost of the handshake, reducing connection establishment from 1-RTT to **0-RTT** for resumed sessions.

In practice, this means:

- **Faster page loads** — the client can begin sending HTTP requests (or any application data) immediately, rather than waiting for the handshake to complete. This is especially valuable on high-latency networks (e.g., mobile, satellite, or cross-ocean connections) where each RTT adds noticeable delay.
- **Reduced TCP + TLS overhead** — fewer packets need to be exchanged before data transfer begins, reducing total bytes in flight and improving throughput, particularly for small requests.
- **Improved user experience** — perceived latency is reduced, as the application can start transmitting data without waiting for the server's cryptographic response.

### 1.2 Backward Compatibility

0-RTT is entirely backward compatible. A client that does not support 0-RTT or a server that rejects 0-RTT will simply establish a normal 1-RTT connection. The 0-RTT feature is opt-in for both parties — the server signals support via the `psk_key_exchange_modes` extension, and the client chooses to include a PSK in the ClientHello.

### 1.3 Reduced Resource Consumption

Fewer round trips mean fewer packets to process, fewer TCP handshakes to wait on, and less total bandwidth consumed by the handshake itself. For servers handling high volumes of short-lived connections, this translates to lower CPU and network overhead.

---

## 2. Operation of 0-RTT

### 2.1 PSK Establishment (from a Previous 1-RTT Handshake)

0-RTT does not work from scratch — it requires a **pre-shared key (PSK)** that was established during a previous full (1-RTT) TLS handshake. Here is how it works:

**During the original handshake**, the server derives a `resumption_master_secret` and from it a PSK. The server sends this PSK to the client in the form of a **ticket** (opaque data in the `NewSessionTicket` message):

```
Client                              Server
  |-------- ClientHello ------------>|
  |<------- ServerHello -------------|
  |<------- EncryptedExtensions -----|
  |<------- Certificate -------------|
  |<------- CertificateVerify -------|
  |<------- Finished ----------------|
  |-------- NewSessionTicket -------->|    ← server sends ticket (PSK)
  |-------- Finished ---------------->|
  |<------- [Application Data] ------|
```

The server and client both derive the same **resumption PSK** from the master secret:

$$
\text{resumption\_psk} = \text{HKDF-Expand}(\text{resumption\_master\_secret}, \text{"res binder"}, 32)
$$

The server stores the PSK (along with associated metadata such as the timestamp and the original context) on the server side. The client receives the PSK embedded in the `NewSessionTicket` message and stores it locally.

### 2.2 PSK-Based ClientHello (0-RTT Session Initiation)

When the client wants to resume the session, it constructs a ClientHello that includes:

1. **The `psk_key_exchange_modes` extension**, indicating support for PSK-only or PSK+ECDHE key exchange modes.
2. **The `pre_shared_key` extension**, containing:
   - The PSK identifier (a opaque string that identifies which stored PSK the client is offering).
   - A **binder** — a MAC over the ClientHello (excluding the PSK extension itself), computed using the `client_early_traffic_secret`:

$$
\text{binder} = \text{HMAC}(K = \text{client\_early\_traffic\_secret}, \text{msg} = \text{ClientHello} \setminus \{\text{PSK\_extension}\})
$$

The binder proves to the server that the client knows the PSK (and thus the early traffic secret), without revealing the PSK itself.

```
struct {
    PskIdentity identity;           ← PSK identifier (ticket label)
    PskBinderEntry binder;          ← HMAC of ClientHello under early secret
    opaque early_data<0..2^24-1>;   ← optional early data
} PskKeyExchangeModes;
```

3. **Early data** (optional) — the client may append application data directly after the PSK identifier and binder in the ClientHello. This data is encrypted with the `early_traffic_secret`:

$$
\text{early\_traffic\_secret} = \text{HKDF-Expand}(\text{resumption\_psk}, \text{"e early traffic secret"}, 32)
$$

The early data is protected as a TLS 1.3 record, encrypted with the AEAD cipher and keys derived from `early_traffic_secret`.

### 2.3 Server-Side Processing

The server receives the ClientHello and:

1. **Validates the binder** — the server recomputes the binder using its stored PSK and the received ClientHello. If the binder does not match, the PSK is rejected.
2. **Validates the PSK** — checks that the PSK identifier refers to a valid, unexpired PSK stored on the server.
3. **Derives the early traffic keys** — from the PSK, the server derives `early_traffic_secret` and the corresponding encryption/decryption keys.
4. **Processes early data** — decrypts and verifies the early data records using the early traffic keys.
5. **Decides whether to accept 0-RTT** — if the server accepts the PSK and early data, it proceeds with the handshake and processes the early data before the handshake is complete. If the server rejects 0-RTT (e.g., because the early data is for a state-changing operation), it signals rejection and the client falls back to normal 1-RTT.

```
Client                              Server
  |---- ClientHello + PSK + early -→ |    ← 0-RTT: client sends data immediately
  |<--- ServerHello ---------------- |
  |<--- EncryptedExtensions -------- |
  |<--- Certificate ---------------- |
  |<--- CertificateVerify ---------- |
  |<--- Finished ------------------- |
  |--- Certificate (optional) ------>|
  |--- CertificateVerify (optional)→ |
  |--- Finished -------------------->|
  |<--- [Application Data] --------- |
  |--- [Application Data] ---------->|
```

The server can begin processing the early data as soon as it is received — **before the client's Finished message has arrived** and before the server has fully authenticated the client. This is the defining characteristic and primary security concern of 0-RTT.

### 2.4 0-RTT Key Derivation Hierarchy

TLS 1.3 defines explicit key phases, with 0-RTT occupying the earliest phase:

$$
\text{shared\_secret} = \text{HKDF-Extract}(\text{PSK}, \text{ECDH}(\text{client\_keyshare}, \text{server\_keyshare}))
$$

$$
\text{early\_traffic\_secret} = \text{HKDF-Expand}(\text{PSK}, \text{"e early traffic secret"}, 32)
$$

$$
\text{handshake\_traffic\_secret} = \text{HKDF-Expand}(\text{shared\_secret}, \text{"e hs traffic secret"}, 32)
$$

$$
\text{application\_traffic\_secret} = \text{HKDF-Expand}(\text{shared\_secret}, \text{"ap traffic secret"}, 32)
$$

The early data is encrypted with keys derived from `early_traffic_secret`, which is derived directly from the PSK without the ECDH contribution. This means early data is sent with a key that does not bind to the server's ephemeral key — a key property that enables replay attacks.

### 2.5 PSK Key Exchange Modes

TLS 1.3 supports two PSK key exchange modes, negotiated via the `psk_key_exchange_modes` extension:

- **Mode 0 (PSK only)** — no ECDHE is performed. Keys are derived solely from the PSK. Provides 0-RTT but no forward secrecy beyond the PSK itself.
- **Mode 1 (PSK + ECDHE)** — the ClientHello includes a key_share for ECDHE, and the server responds in kind. The PSK is used as an additional input to the key derivation, not the sole source of the shared secret. This provides forward secrecy (the ECDHE contribution) while still enabling 0-RTT.

Mode 1 is recommended, as it provides forward secrecy even in 0-RTT sessions.

---

## 3. Security Weaknesses of 0-RTT

### 3.1 Replay Attacks — The Primary Vulnerability

The fundamental security weakness of 0-RTT is that **early data can be replayed by an active attacker**. This is not a minor concern — it is a fundamental property of the protocol.

**How the replay attack works:**

1. The client sends early data (e.g., an HTTP request: `POST /api/transfer?amount=1000&to=attacker`).
2. An active attacker on the network observes and records the encrypted early data record.
3. The attacker replays this exact record to the server, either in a subsequent 0-RTT session or in the same session.
4. The server, upon receiving the replayed record, decrypts it using the `early_traffic_secret` and processes it **exactly as if it were original data**.
5. The server processes the replayed request (e.g., executing the money transfer again).

The reason this is possible is that:

- **Early data is sent before the server has authenticated the client** — the binder is a MAC over the ClientHello only, not over the full handshake transcript. The client's Finished message (which would authenticate the full transcript) has not yet been received.
- **The early traffic secret is derived from the PSK alone** (in PSK-only mode) or from the PSK without binding the early data to the handshake transcript. The server has no way to cryptographically distinguish between the original early data and a replay.
- **There is no per-session nonce or anti-replay value** in the early data that would bind it to a specific session instance.

**Impact**: For stateless/idempotent operations (e.g., `GET /api/status`), replay has no effect. But for state-changing operations (`POST /api/transfer`, `POST /api/order`, `POST /api/delete`), replay can cause **duplicate purchases, double charges, duplicate orders, or repeated state modifications**.

### 3.2 Replay Window Limitations

TLS 1.3 mitigates replay attacks by bounding the window of valid early data:

- The server stores the PSK with a **validity window** (e.g., 7 days). After this window, the PSK expires and cannot be used for 0-RTT.
- The server can store the **handshake hashes** of previously received ClientHello messages (up to the PSK lifetime) to detect replays within that window.
- However, this requires the server to maintain state, which is a scalability concern and may not be feasible for all servers.

Even with these bounds, an attacker within the valid window can replay any early data that the server has not already seen (assuming the server does not have perfect replay detection).

### 3.3 Stripping Attacks

An active attacker can prevent the client from using 0-RTT by:

1. **Stripping the PSK extension** from the ClientHello — the client falls back to a 1-RTT handshake without early data.
2. **Modifying the PSK binder** — if the server rejects the PSK due to binder mismatch, the client falls back to 1-RTT.
3. **Deleting the `psk_key_exchange_modes` extension** — the server may reject the 0-RTT attempt.

Stripping attacks reduce the performance benefit of 0-RTT but do not directly compromise confidentiality or integrity. However, they can be used as a **forcing mechanism** — if the application expects 0-RTT for correctness (e.g., certain APIs assume zero-latency), stripping can cause functional failures.

### 3.4 No Forward Secrecy for Early Data (in PSK-Only Mode)

When using PSK-only key exchange mode (mode 0):

- The early data is encrypted with keys derived solely from the PSK.
- If the PSK is later compromised (e.g., the server is hacked and PSKs are stolen), an attacker can decrypt all recorded early data from past sessions that used that PSK.
- The ECDHE contribution in mode 1 provides forward secrecy for the session keys, but the early data is still encrypted with a key derived from the PSK alone, so **early data has no forward secrecy** even in mode 1.

**Rigorous justification**: The early traffic secret is:

$$
\text{early\_traffic\_secret} = \text{HKDF-Expand}(\text{PSK}, \text{"e early traffic secret"}, 32)
$$

This derivation does not incorporate the ECDH shared secret. Thus, knowledge of the PSK alone is sufficient to derive the early traffic keys and decrypt early data.

### 3.5 Early Data Cannot Be Bound to the Handshake Transcript

Unlike 1-RTT data, early data is not included in the transcript hash that is MACed in the Finished message. The Finished message is computed as:

$$
\text{Finished} = \text{HKDF-Expand}(\text{master\_secret}, \text{"finished"}, \text{Hash(ClientHello} \mathbin\| \text{ServerHello} \mathbin\| \dots \mathbin\| \text{Finished}))
$$

The early data (which is sent in the same TLS record as the ClientHello) is **not** included in this transcript hash. Therefore:

- An attacker could potentially replace the early data with different (validly encrypted) data without affecting the Finished verification.
- The server cannot use the transcript-bound Finished message to detect modifications to the early data.

This means early data has a **weaker integrity guarantee** than 1-RTT data.

### 3.6 Practical Mitigation Requirements

Given these vulnerabilities, TLS 1.3's specification **strongly recommends** (effectively mandates for production use) the following:

1. **Never send 0-RTT data for state-changing requests** — only use early data for idempotent `GET` requests or other operations whose effects are repeatable.
2. **Implement server-side deduplication** — the server must maintain a record of received PSK identifiers and their associated handshake transcripts to detect replays.
3. **Use PSK+ECDHE mode (mode 1)** — to provide forward secrecy for the session keys.
4. **Apply application-layer safeguards** — include idempotency keys, unique request IDs, or other application-level mechanisms to prevent duplicate processing.

---

## 4. Summary

| Aspect | Description |
|---|---|
| **Benefit** | Zero round-trip latency for resumed connections; application data sent immediately with ClientHello |
| **Operation** | Client presents a PSK (from previous session ticket) with a binder; server validates and derives early traffic keys; client sends early data encrypted under `early_traffic_secret` |
| **Key derivation** | `early_traffic_secret = HKDF-Expand(PSK, "e early traffic secret", 32)` — separate from 1-RTT handshake keys |
| **Primary vulnerability** | **Replay attacks** — early data is sent before client authentication, and an attacker can replay the encrypted early data records to the server |
| **Secondary vulnerabilities** | No forward secrecy for early data (PSK-only mode); stripping attacks; early data not bound to handshake transcript |
| **Mitigations** | Server-side replay detection (store handshake transcripts); application-level idempotency; never use early data for state-changing requests |

0-RTT is a powerful performance optimization but must be used with careful security awareness. It should **never be used as a substitute for proper application-layer security** (such as idempotency, deduplication, and authentication) and must be avoided for any operation that changes server state.
