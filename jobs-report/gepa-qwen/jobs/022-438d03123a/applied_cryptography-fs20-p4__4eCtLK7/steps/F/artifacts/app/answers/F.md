# Problem 4F — TLS 1.3 0-RTT (Zero Round-Trip Time)

## 1. Overview and Benefits

### 1.1 What Is 0-RTT?

0-RTT (Zero Round-Trip Time) is a TLS 1.3 feature that allows a client to send encrypted application data **in the first message of the handshake**, without waiting for the server to complete the handshake. In a full TLS 1.3 handshake (without resumption), the client and server exchange one round-trip before encrypted data can be sent. With 0-RTT, **zero round-trips** are needed for resumed connections — the client can send application data alongside its `ClientHello`.

### 1.2 Benefits

The primary benefit of 0-RTT is **latency reduction**:

- **For resumed connections, the handshake is effectively free.** The client does not need to wait for a round-trip to the server before sending the first application request. This is critical for latency-sensitive applications:
  - **Web page loading**: The first HTTP request (e.g., loading the HTML document) can be sent immediately, reducing Time-to-First-Byte.
  - **Mobile applications**: Mobile users often have high-latency network conditions; eliminating one round-trip from the handshake can significantly improve perceived responsiveness.
  - **API calls**: Services that make frequent short-lived connections benefit from not having a handshake RTT per call.

- **0-RTT is especially valuable when a connection cannot be kept alive.** In environments where TCP connections are frequently established and torn down (e.g., due to NAT timeouts, proxy behaviors, or application design), the TLS handshake overhead can dominate connection establishment time. 0-RTT eliminates this overhead for resumed connections.

- **0-RTT is optional.** A client that has a previously established session can choose whether to use 0-RTT. If the application does not benefit from reduced latency, the client can simply perform a standard 1-RTT handshake.

## 2. How 0-RTT Operates

### 2.1 Prerequisites: Session Resumption

0-RTT requires that the client has an **existing session** with the server, established in a previous connection. This session is remembered via a **session ticket** (also called a PSK, Pre-Shared Key). The process is:

1. **Initial full handshake**: The client and server perform a full 1-RTT handshake, establishing a shared secret. The server issues an encrypted session ticket to the client, containing the session state.
2. **Ticket storage**: The client stores the session ticket.
3. **Resumption**: On a subsequent connection, the client presents the ticket in the `ClientHello` and uses it to derive new traffic keys without exchanging certificates.

### 2.2 0-RTT Protocol Flow

When the client wishes to use 0-RTT on a resumed connection:

```
Client                               Server
  │                                   │
  │─── ClientHello (with PSK, 0-RTT) ──▶│
  │       ├── Ticket (PSK identity)    │
  │       ├── Key share                │
  │       └── early_data (optional)    │
  │                                   │
  │◀── ServerHello ───────────────────│
  │◀── EncryptedExtensions ───────────│
  │◀── EncryptedExtensions.early_data │  ← server signals acceptance/rejection
  │◀── Certificate ───────────────────│
  │◀── CertificateVerify ─────────────│
  │◀── Finished ──────────────────────│
  │                                   │
  │─── Finished ──────────────────────▶│
  │─── Application Data ──────────────▶│
```

**Detailed breakdown:**

#### Step 1: ClientHello with PSK and Early Data

The client sends a `ClientHello` containing:

- **`psk_key_exchanges` extension**: The client includes one or more PSK identities (ticket references) and a **key share** (its ECDHE public key for the new key exchange).
- **`early_data` extension**: The client indicates that it will send early application data.
- **`session_ticket` extension**: The client includes the session ticket from the previous connection.
- **`key_share` extension**: Even with a PSK, the client still performs ECDHE key exchange to provide forward secrecy for the early data.

The server receives the `ClientHello` and can immediately derive the **early traffic keys** from the PSK, without waiting for its own key share.

#### Step 2: Client Sends Early Data

Immediately after sending the `ClientHello`, the client can send encrypted early application data:

```
struct {
    ContentType type = application_data;
    ProtocolVersion legacy_record_version = 0x0303;
    uint16 length;
    opaque fragment[TLSPlaintext.length];
} TLSInnerPlaintext;
```

This data is encrypted with the **early traffic keys** derived from the PSK. The client does **not** wait for the server's `ServerHello` or any other response.

#### Step 3: Server Processes Early Data

Upon receiving the `ClientHello`, the server:

1. Recognizes the PSK identity (ticket reference).
2. Retrieves the session state from its ticket store.
3. Derives the same early traffic keys as the client.
4. Processes the early application data, if it chooses to accept it.

The server **must** signal its decision about early data in the `EncryptedExtensions` message, via the `early_data` extension:

- **`early_data` present**: The server accepts early data. It processes the early records and continues the handshake.
- **`early_data` absent**: The server rejects early data. It discards the early records and continues the handshake.

#### Step 4: Server Sends Full Handshake Response

The server sends its `ServerHello` (with its own key share), followed by `EncryptedExtensions` (with or without the `early_data` flag), `Certificate`, `CertificateVerify`, and `Finished`.

At this point, the server has:
- Accepted or rejected the early data.
- Established ECDHE-based forward secrecy for the rest of the session.

#### Step 5: Client Sends Finished

The client sends its `Finished` message, encrypted with the derived keys. The handshake is complete.

#### Step 6: Normal Application Data Exchange

After `Finished`, both parties exchange normal application data using the updated traffic keys.

### 2.3 Key Derivation for 0-RTT

The early traffic keys are derived using the PSK as the input secret:

```
early_secret = HKDF-Extract(0, PSK)
derived_secret = HKDF-Expand-Label(hash, early_secret,
                                   "derived", "")
early_traffic_secret = HKDF-Expand-Label(hash, early_secret,
                                         "e  traffic", "")
early_key = HKDF-Expand-Label(hash, early_traffic_secret,
                              "key", "")
early_iv = HKDF-Expand-Label(hash, early_traffic_secret,
                             "iv", "")
```

The server and client independently derive the same keys because they both possess the same PSK (from the session ticket).

### 2.4 Server-Side State Management

For 0-RTT to work, the server must maintain state:

- **Ticket store**: The server issues and stores session tickets, mapping PSK identities to session state.
- **Replay cache**: Because 0-RTT data is replayable, the server must maintain a record of which early data has been accepted, to detect and reject replayed requests. This typically involves storing the request fingerprints (e.g., hashes of the early data records) for a limited window.

## 3. Security Weaknesses

### 3.1 Replay Attacks (The Primary Vulnerability)

The **fundamental and most serious security weakness of 0-RTT is replayability**.

An attacker who can observe the TLS traffic (e.g., a MITM on the network path) can record the client's early data and **replay it** in a subsequent connection to the same server. Since the server accepts early data based solely on the PSK identity (session ticket), it cannot distinguish between:

1. The legitimate client sending its original request, and
2. An attacker replaying the same request after recording it.

**This means 0-RTT is only safe for idempotent requests.**

#### What Is a Replay Attack?

```
Time T1: Client ──POST /transfer?id=1&amount=1000──▶ Server
              │ (encrypted early data)
              │
              │ Attacker records this traffic
              │
Time T2: Attacker ──POST /transfer?id=1&amount=1000──▶ Server
              (replayed early data)
```

The server processes the replayed request as if it were a new request from the client.

#### What Is an Idempotent Request?

A request is **idempotent** if making it multiple times has the same effect as making it once:

| HTTP Method | Idempotent? | Example |
|---|---|---|
| GET | Yes | Repeated GET /page always returns the same content |
| HEAD | Yes | Repeated HEAD returns the same headers |
| PUT | Yes | Repeated PUT /resource with same body replaces the resource |
| DELETE | Yes | Repeated DELETE removes the resource (second call is a no-op) |
| POST | **No** | Repeated POST /order creates duplicate orders |
| PATCH | **No** | Repeated PATCH /balance/{amount} adds the amount multiple times |

**0-RTT should only be used with idempotent requests.** Sending 0-RTT data for non-idempotent operations (e.g., money transfers, placing orders, changing passwords) is a critical security vulnerability.

### 3.2 Limitations of the Replay Prevention Mechanism

TLS 1.3 provides a server-side replay cache to mitigate replay attacks, but this mechanism has limitations:

- **Stateful**: The server must maintain state (a record of received early data fingerprints), which consumes memory and requires careful management.
- **Time-limited**: The replay cache can only prevent replays within a bounded time window. Requests outside this window can be replayed.
- **Not foolproof**: If the attacker replays within the time window, the replay is detected and rejected. But the server must still invest in the state management overhead.

### 3.3 Information Leakage

Even when the server rejects early data, the mere presence of early data in the `ClientHello` provides information to an observer:

- The server can infer that the client has an existing session.
- The server's decision to accept or reject early data can be used as a **side channel** in some scenarios.
- Early data is encrypted, so its content is not visible to passive observers. However, the length of the early data and the fact that it was sent is visible.

### 3.4 No Forward Secrecy for Early Data

Early data is encrypted with keys derived from the PSK (session ticket). These keys are **not** derived from the ECDHE shared secret, so:

- If the session ticket is compromised, an attacker can decrypt all early data associated with that ticket.
- However, the ECDHE key exchange **does** provide forward secrecy for the data sent after the `Finished` message — only the early data lacks forward secrecy.

### 3.5 Mitigation: early_data_rejected Alert

TLS 1.3 defines a new alert type, `early_data_rejected`, which a server sends when it cannot accept early data (e.g., it does not have the session ticket, or its policy rejects it). The client must then continue the handshake without early data. This is a graceful fallback, but the early data has already been sent and may have been replayed before the server responds.

### 3.6 Summary of Security Weaknesses

| Weakness | Severity | Description |
|---|---|---|
| Replay attacks | **Critical** | Recorded early data can be replayed to the server |
| Non-idempotent operations | **Critical** | 0-RTT with POST/PATCH is fundamentally unsafe |
| Ticket compromise | High | Compromised ticket allows decrypting early data |
| No forward secrecy for early data | Medium | Early data keys are PSK-derived, not ECDHE-derived |
| Information leakage | Low | Presence/absence of early data signals session state |

## 4. Mitigations and Best Practices

To safely use 0-RTT, the following mitigations are recommended:

1. **Only use 0-RTT for idempotent requests.** The application layer must ensure that 0-RTT data represents idempotent operations. For non-idempotent operations, use standard 1-RTT handshake.
2. **Maintain a replay cache.** The server should implement a replay cache that tracks fingerprints of accepted early data, with an appropriate time window.
3. **Use application-layer deduplication.** Even with a replay cache, the application should implement its own deduplication logic (e.g., request IDs) as a defense-in-depth measure.
4. **Prefer 1-RTT when in doubt.** If the application cannot guarantee idempotency, skip 0-RTT entirely. The security risk of replay outweighs the latency benefit.
5. **Bind early data to the handshake transcript.** The `early_data` extension's `end_of_early_data` message is included in the handshake transcript hash, which binds the early data to the specific handshake. This prevents cross-session replays (an attacker cannot replay early data from one session to another session with a different transcript).

## 5. Summary

- **Benefits**: 0-RTT eliminates handshake latency for resumed connections, improving performance for latency-sensitive applications, especially over high-latency or mobile networks.
- **Operation**: The client presents a session ticket (PSK) in the `ClientHello`, derives early traffic keys, and sends encrypted application data without waiting for the server's response. The server accepts or rejects the early data in `EncryptedExtensions`.
- **Security weaknesses**: The primary weakness is **replay attacks** — recorded early data can be replayed to the server. Early data lacks forward secrecy (keys are PSK-derived, not ECDHE-derived). 0-RTT is only safe for idempotent operations and must be accompanied by server-side replay cache and application-layer deduplication.
