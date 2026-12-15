# Problem 4F — TLS 1.3 0-RTT (Early Data)

## 1. Overview

**0-RTT** (Zero Round-Trip Time) is a TLS 1.3 feature that allows a client to send application data in its first flight of messages, eliminating the handshake latency entirely for resumed connections. This is achieved through the concept of **early data** — application-layer data sent alongside the `ClientHello` in a resumed handshake.

0-RTT builds on TLS 1.3's **Pre-Shared Key (PSK)** resumption mechanism. When a client has previously connected to a server and received a session ticket, it can derive the same traffic secrets as the server and include application data in the very first message of the handshake, before receiving any server response.

---

## 2. Benefits of 0-RTT

### 2.1 Elimination of Handshake Latency

The most significant benefit of 0-RTT is the elimination of handshake latency for resumed connections:

| Connection Type | TLS 1.2 | TLS 1.3 (full) | TLS 1.3 (0-RTT) |
|----------------|---------|----------------|-----------------|
| First-time connection | 2-RTT + 1-RTT | 1-RTT | N/A (0-RTT only for resumed) |
| Resumed connection | 2-RTT (session tickets) | 1-RTT | **0-RTT** |

For web browsing, this means:
- **First paint is faster**: The initial request (e.g., a GET for the page) can be sent immediately, rather than waiting for the handshake to complete.
- **Mobile performance gains are dramatic**: On a mobile network with 100ms RTT, TLS 1.3 saves ~100ms vs. 2-RTT TLS 1.2, and 0-RTT saves an additional 100ms.
- **Reduced TCP slow-start impact**: Since the application data is sent immediately, the TCP congestion window has more time to grow while the rest of the handshake proceeds in the background.

### 2.2 Improved User Experience

- Faster page loads, especially for returning users (who constitute the majority of web traffic).
- Reduced perceived latency in interactive applications (API calls, WebSocket handshakes, game connects).
- Lower energy consumption on mobile devices (fewer RTTs means the radio stays active for less time).

### 2.3 Backward Compatibility with TLS 1.3

0-RTT is fully optional and backward compatible:
- If a client has never connected to a server, it performs a normal 1-RTT handshake.
- If a client supports 0-RTT but the server does not accept early data, the connection falls back to 1-RTT seamlessly.
- 0-RTT only works for resumed connections; it does not affect first-time connections.

---

## 3. Operation of 0-RTT

### 3.1 Prerequisites: PSK Establishment

0-RTT requires a **pre-shared key (PSK)**, which is typically established through a previous TLS session using a **session ticket**:

1. **Initial handshake (TLS 1.3, 1-RTT):**
   ```
   Client                          Server
     │──── ClientHello ────────────▶│
     │     (key_share)              │
     │◀─── ServerHello ────────────│
     │◀─── EncryptedExtensions ────│
     │◀─── Certificate ────────────│
     │◀─── CertificateVerify ──────│
     │◀─── Finished ───────────────│
     │══════════ 1-RTT complete ═══│
     │──── Application Data ──────▶│  (normal encrypted data)
     │                               │
     │                            issues ticket
     │                            (encrypts master secret
     │             ──────────────▶  with server's ticket key)
   ```
   The server issues a **session ticket** containing the `resumption_master_secret` (derived from the PSK derivation step), encrypted under a key known only to the server.

2. **Ticket storage:** The client stores the session ticket for future use.

### 3.2 0-RTT Connection Flow

When the client later reconnects to the same server:

```
Client                          Server
  │──── ClientHello ────────────▶│
  │     (key_share +             │
  │      pre_shared_key)         │
  │     + Early Data (app data)  │
  │◀─── ServerHello ────────────│
  │◀─── EncryptedExtensions ────│  (accepts or rejects early data)
  │◀─── Certificate ────────────│
  │◀─── CertificateVerify ──────│
  │◀─── Finished ───────────────│
  │══════════ 0-RTT complete ════│
  │                               │
  │──── EncryptedExtensions ────▶│  (client-side 1-RTT)
  │──── Certificate ────────────▶│  (if client auth)
  │──── CertificateVerify ──────▶│  (if client auth)
  │──── Finished ──────────────▶│
  │══════════ 1-RTT complete ════│
  │──── Application Data ──────▶│  (1-RTT data)
```

**Step-by-step breakdown:**

1. **Client derives PSK:** The client retrieves the stored session ticket and decrypts it (if the ticket is encrypted under a client-specific key) or uses the ticket as a direct PSK. From the ticket, the client derives the `resumption_master_secret`.

2. **Client derives 0.5-RTT secret:** From the `resumption_master_secret`, the client derives the **0.5-RTT secret**:
   ```
   0.5-RTT Secret = HKDF-Expand-Label(
       resumption_master_secret,
       "0.5 client early data traffic secret",
       Hash(""),
       Hash length
   )
   ```
   From the 0.5-RTT secret, the client derives the **early data encryption keys** (client-to-server, for 0.5-RTT).

3. **Client sends early data:** The client encrypts application data with the early data keys and includes it in the `early_data` extension of `ClientHello`. The data appears after the `ClientHello` but before the record-layer transition to 1-RTT keys.

4. **Server processes ClientHello:** The server receives the `ClientHello` with the `pre_shared_key` extension and `early_data` indicator. It:
   - Validates the PSK identity (checks the session ticket against its ticket keys).
   - Derives the same 0.5-RTT secret from the `resumption_master_secret`.
   - Decrypts and processes the early data if it chooses to accept it.

5. **Server accepts or rejects early data:** The server sends `EncryptedExtensions` containing an `early_data` indicator:
   - **Accept (`max_early_data_size` present):** The server accepts the early data. It may have already processed some of it before completing the handshake.
   - **Reject (no `early_data` indicator):** The server does not accept early data. The client must wait for the normal 1-RTT response to send application data.

6. **Server processes early data:** If accepted, the server decrypts and processes the early data using the 0.5-RTT keys. This happens potentially before the server's own 1-RTT handshake keys are established.

7. **Both parties transition to 1-RTT keys:** After the server's `Finished` message, both parties derive the 1-RTT traffic secrets:
   ```
   1-RTT Secret = HKDF-Expand-Label(
       resumption_master_secret,
       "1 client server traffic secret",
       Hash(handshake_context),
       Hash length
   )
   ```
   Subsequent application data uses these 1-RTT keys.

### 3.3 Key Derivation for 0-RTT

The TLS 1.3 key schedule for 0-RTT resumption:

```
Step 1: Session ticket (from previous 1-RTT connection)
    ticket = Encrypt(server_ticket_key, resumption_master_secret)

Step 2: Client retrieves ticket and derives
    resumption_master_secret = Decrypt(ticket, server_ticket_key)

Step 3: Client derives 0.5-RTT secret for early data
    0.5_client_early_data_secret = HKDF-Expand-Label(
        resumption_master_secret,
        "client early data traffic secret",
        Hash(""),
        HKDF_Output_Length
    )

Step 4: From 0.5_client_early_data_secret, derive:
    early_data_encryption_key    (for encrypting early data)
    early_data_encryption_iv     (for nonce derivation)

Step 5: Server independently derives the same keys from its copy
    of resumption_master_secret (from the validated ticket).

Step 6: Server accepts early data using these keys, then both
    parties transition to 1-RTT keys (standard derivation).
```

### 3.4 Configuration

Server administrators configure 0-RTT through:
- **Maximum early data size:** The maximum amount of early data the server will accept (e.g., 16,384 bytes). This limits the size of early requests.
- **Acceptance policy:** Whether to accept or reject early data for a given connection.

Example Nginx configuration:
```
ssl_early_data on;
```

Example OpenSSL server:
```
SSL_CTX_set_max_early_data(ctx, 16384);
```

---

## 4. Security Weaknesses of 0-RTT

### 4.1 Lack of Replay Protection (Primary Weakness)

The most significant and fundamental security weakness of 0-RTT is the **absence of inherent replay protection**.

**The attack:**

```
Client                         Server                     Attacker (MITM)
  │                               │                           │
  │──── ClientHello ─────────────▶│                           │
  │     + early_data (GET /api    │                           │
  │       /balance) ──────────▶│ │                           │
  │                               │                           │
  │◀─── 403 Forbidden (server    │                           │
  │     rejects or accepts) ────│                           │
  │                               │                           │
  │     Attacker records the      │                           │
  │     early_data record.        │                           │
  │                               │                           │
  │     Later, Attacker replays   │                           │
  │     the early_data record     │                           │
  │     from the client to the    │                           │
  │     server.                   │                           │
  │                               │                           │
  │──── ClientHello ─────────────▶│                           │
  │     + early_data (replayed) ─▶│  Server processes replay  │
  │                               │  as a new transaction!      │
  │                               │                           │
```

**Why replay happens:**
- Early data is encrypted with keys derived from the PSK, which the client and server share.
- The server has **no way to distinguish** a fresh early data record from a replayed one. There is no nonce, timestamp, or sequence number that is unique to this connection and unknown to the attacker.
- The early data keys are derived purely from the `resumption_master_secret`, which is the same for every use of the same ticket.
- The AEAD encryption of early data uses the record sequence number as a nonce, but the attacker can replay the entire ciphertext (including the nonce), and the server will accept it because the ciphertext decrypts correctly under the expected keys.

**Impact:**
- If the early data is a **non-idempotent** operation (e.g., `POST /transfer`, `POST /purchase`, `POST /comment`), the server will process the replayed request as a new operation.
- This can result in:
  - Double spending (transferring funds twice)
  - Duplicate purchases (being charged twice for the same item)
  - Duplicate submissions (creating two identical posts or comments)
  - State machine corruption (starting a workflow twice)

### 4.2 Why Replay Cannot Be Prevented by the Protocol

The lack of replay protection is an **inherent consequence** of the 0-RTT design:

1. **No timestamp integration:** The server has no reliable way to verify the time at which the early data was generated (NTP could be spoofed; there is no authenticated timestamp in the early data).

2. **No unique per-connection nonce for early data:** The AEAD nonce for early data records uses the 0.5-RTT key's sequence number, which starts at 0 for every resumption. The attacker can replay the entire encrypted record.

3. **PSK is long-lived:** The same PSK is used for potentially many 0-RTT connections. If a unique value were embedded in the early data, the server would need to track it to detect replays — defeating the purpose of 0-RTT (stateless ticket resumption).

4. **Server may process early data before `Finished`:** The server might process early data and begin state changes before the client has even sent its `Finished` message. If the client never completes the handshake (aborts), the server may have already acted on the early data.

### 4.3 Mitigation: Idempotency and Application-Layer Replay Protection

Since the TLS protocol cannot prevent replay, the burden falls on the **application layer**:

- **Idempotent operations:** Early data should only be used for **idempotent** requests — operations that produce the same result regardless of how many times they are executed. HTTP `GET` and `HEAD` methods are idempotent by definition. `POST`, `PUT`, and `PATCH` are generally not idempotent and should not be sent as early data.
- **Unique request identifiers:** Each early data request should include a unique token (e.g., a UUID, a nonce generated per connection) that the server can track to detect duplicates.
- **Token-based CSRF protection:** Cross-site request forgery tokens are typically per-session and per-request, making them suitable for replay detection.
- **Limited window:** The server can maintain a short-lived cache of recently seen early data tokens (e.g., 5 minutes) and reject duplicates.
- **Explicit server-side opt-in:** The server explicitly signals whether it accepts early data via the `early_data` indicator. If in doubt, the server should reject early data entirely.

RFC 9001 (TLS 1.3) explicitly states:

> "0-RTT provides no replay protection, and so it MUST NOT be used for operations that are not idempotent. It also provides no authentication or integrity protection for early data beyond that provided by the key exchange, so it should only be used for data whose compromise would not be a security issue. [...] The server MAY reject 0-RTT data for any reason."

### 4.4 Other Security Concerns

#### 4.4.1 Ticket Key Compromise

If the server's **ticket encryption key** is compromised:
- An attacker can decrypt all past session tickets that used this key.
- This allows the attacker to derive the `resumption_master_secret` for any past session.
- The attacker can then decrypt all 1-RTT data from those sessions.
- The attacker can also forge 0-RTT early data on behalf of clients to any server still using the compromised ticket key.
- **Mitigation:** Regular key rotation for ticket keys. TLS 1.3 supports multiple active ticket keys, allowing rotation without disrupting existing sessions.

#### 4.4.2 Early Data in the Presence of Server-Side State

If the server processes early data before completing the handshake:
- The server may have initiated state changes (e.g., allocating resources, beginning a database transaction) before knowing whether the client will complete the handshake.
- If the client aborts (e.g., closes the connection early), the server may have committed to actions it should not have.
- **Mitigation:** Servers should defer state changes until after the client's `Finished` message is verified, or use transactional rollback mechanisms.

#### 4.4.3 Reduced Forward Secrecy for Early Data

While the 0-RTT connection still benefits from ECDHE forward secrecy for 1-RTT data, the early data is protected only by the PSK-derived keys. If the PSK is derived from a compromised previous session, the early data from that connection is vulnerable. However, in practice, this is not worse than the 1-RTT data from the original session that established the PSK.

#### 4.4.4 Side-Channel and Traffic Analysis

- **Early data leaks information:** An observer who can see the early data (if it is not encrypted, which it is in 0-RTT) can determine the nature of the resumed connection.
- **Early data is still encrypted:** It is encrypted with the 0.5-RTT keys, so passive eavesdroppers cannot read it without the PSK. However, the **presence** of early data is visible in the ClientHello's `early_data` indicator, leaking that the client has a valid PSK.

#### 4.4.5 Limited Data Size

The early data is limited by the `max_early_data_size` parameter (typically 16 KB). This is sufficient for most HTTP requests but prevents sending large payloads as early data. This limitation is practical rather than a security weakness, but it does restrict the usefulness of 0-RTT for certain applications.

#### 4.4.6 Downgrade to No-Early-Data

If a server does not support 0-RTT or chooses not to accept early data, the connection gracefully falls back to 1-RTT. This is a feature, not a weakness — the protocol ensures that 0-RTT never weakens the security of a connection that does not support it.

---

## 5. Summary: 0-RTT Trade-off

| Aspect | Detail |
|--------|--------|
| **What it does** | Allows application data to be sent in the first `ClientHello` of a resumed connection |
| **Benefits** | Eliminates handshake latency (0-RTT vs. 1-RTT), faster page loads, reduced TCP slow-start impact, better mobile performance |
| **How it works** | Client derives traffic keys from a PSK (from a previous session ticket), encrypts early data with those keys, and includes it in `ClientHello`; server accepts or rejects via `early_data` indicator in `EncryptedExtensions` |
| **Primary weakness** | **Replay attacks**: The server cannot distinguish a fresh early data record from a replayed one. The same ciphertext decrypts correctly under the same PSK-derived keys for every resumed connection |
| **Mitigation** | Application-level: only send idempotent requests (GET), use unique request tokens, server-side deduplication. Protocol-level: server can reject early data entirely if unsure |
| **Other weaknesses** | Ticket key compromise exposes past session data; server state changes may occur before handshake completion; limited data size (typically 16 KB) |

**Bottom line:** 0-RTT is a powerful performance optimization that trades replay protection for speed. It is safe for idempotent operations (HTTP GET, HEAD) but dangerous for non-idempotent ones (POST, PUT). Application designers must understand this trade-off and implement appropriate safeguards when using early data.
