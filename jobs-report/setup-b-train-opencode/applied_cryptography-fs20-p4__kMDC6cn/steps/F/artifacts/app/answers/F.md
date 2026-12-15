# Question F – TLS 1.3 0-RTT (Zero Round-Trip Time)

## 1. Overview and Benefits

### 1.1 What Is 0-RTT?

0-RTT (Zero Round-Trip Time) is a feature of TLS 1.3 that allows a client to send **application data** to the server at the same time as the first handshake message (`ClientHello`), thereby completing the connection establishment and initiating data transfer with **no additional network round-trip**. The connection is considered fully established from the server's perspective as soon as it receives the `ClientHello`.

In a standard TLS 1.2 connection, a full handshake requires two network round-trips (2-RTT) before any application data can be sent:

```
Client → Server: ClientHello
Server → Client: ServerHello, Certificate, ServerKeyExchange, ServerHelloDone
Client → Server: ClientKeyExchange, ChangeCipherSpec, Finished, [Application Data]
```

With 0-RTT in TLS 1.3, the client sends application data in the very first message:

```
Client → Server: ClientHello [with PSK, key_share], Early Data (application data, encrypted)
Server → Client: ServerHello, EncryptedExtensions, Certificate, ..., Finished
Client → Server: [Application Data]
```

From the client's perspective, application data is sent after **0 additional round-trips** (the `ClientHello` is the first message and already carries application data). From the server's perspective, the first application data arrives immediately upon receiving the `ClientHello`, before the server has finished its own handshake.

### 1.2 Benefits

**Latency reduction.** The primary benefit is dramatic latency improvement for resumed connections. On high-latency networks (e.g., cross-continental links at 150 ms RTT, or mobile networks at 200–400 ms RTT), eliminating a full round-trip saves 150–400 ms. This is especially impactful for latency-sensitive applications such as web page loading (where each blocked RTT delays rendering), real-time communication, API calls from mobile devices, and interactive applications.

**User experience improvement.** For frequently reconnecting clients (e.g., mobile apps that reconnect when switching between Wi-Fi and cellular), 0-RTT eliminates the perceptible delay of reconnection, providing an always-on feel.

**Protocol efficiency.** 0-RTT reduces the number of message flights, which reduces the chance of packet loss causing handshake delays and reduces the number of TCP slow-start phases.

**Compatibility with HTTP/2 and HTTP/3.** HTTP/2 multiplexes streams, but the initial TLS handshake still blocks all streams. 0-RTT allows the first HTTP/2 stream to begin before the handshake completes. HTTP/3 (over QUIC) also benefits because it eliminates the TLS handshake delay on top of the QUIC handshake.

---

## 2. Operation

### 2.1 Prerequisite: Session Resumption with PSK

0-RTT requires that the client and server have established a **pre-shared key (PSK)** from a previous full handshake. This is called a **resumption PSK** and is established through TLS 1.3's session resumption mechanism:

1. A client performs a full 1-RTT handshake with the server.
2. At the end of the handshake, the server issues a **session ticket** — an opaque, encrypted, and authenticated blob containing the session's master secret and associated metadata. The ticket is encrypted under a server-side secret key (`ticketEncryptionKey`) known only to the server.
3. The client stores this ticket.
4. On the next connection, the client includes the session ticket in a `ClientHello` as a PSK identity.

### 2.2 0-RTT Handshake Flow

When the client has a valid PSK, it can initiate a 0-RTT connection as follows:

**Step 1: ClientHello with PSK and Early Data**

The client sends a `ClientHello` containing:

- **`psk_key_exchange_modes` extension**: Indicates that the client supports the `psk_with_seeded_ecdhe` key exchange mode (PSK + ECDHE combined).
- **`pre_shared_key` extension**: Contains one or more PSK identities (session tickets from previous sessions) and corresponding **early data** `offset` and `length` fields.
- **`key_share` extension**: Contains the client's ephemeral ECDHE public key. TLS 1.3 combines the PSK with an ephemeral key exchange: the premaster secret is derived from **both** the PSK and the ECDHE shared secret, ensuring forward secrecy even if the PSK is later compromised.

The mathematical derivation of the 0-RTT shared secret is:

```
early_secret = HKDF-Extract(PSK, 0)
derived_secret = HKDF-Extract(early_secret, 0)
handshake_secret = HKDF-Expand-Label(derived_secret, "derived", Handshake_hash, HashLen)
handwriting_traffic_secret = HKDF-Expand-Label(handshake_secret, "c early traffic", ..., HashLen)
early_data_traffic_secret = HKDF-Expand-Label(early_secret, "e early traffic", ..., HashLen)
```

The `early_data_traffic_secret` is the key from which the **early data encryption keys** are derived. These keys are different from the main application data traffic keys.

- **`early_data`**: The client includes the application data it wishes to send in the `ClientHello`. This data is encrypted using the `early_data_traffic_secret` (specifically, the early data record protection keys derived from it). The `early_data` field is part of the `pre_shared_key` extension.

**Step 2: Server Processes ClientHello**

Upon receiving the `ClientHello`, the server:

1. Validates the PSK identity by decrypting the session ticket using its `ticketEncryptionKey`.
2. Computes the same `early_data_traffic_secret` from the validated PSK and the early_data context.
3. Decrypts and processes the early data using the early data traffic keys.
4. Sends its own `key_share` in the `ServerHello`.
5. Sends `ServerHello`, `EncryptedExtensions`, `Certificate`, `CertificateVerify`, and `Finished`.

The server can begin processing the early data **immediately** after step 1, without waiting for its own handshake messages to be sent. This is the essence of 0-RTT: the server processes the client's first flight and the application data in the same step.

**Step 3: Server Response and Early Data Processing**

The server sends its handshake messages and then processes the early data. The server decides whether to **accept** or **reject** the early data:

- If the server accepts the early data, it processes it as legitimate application data.
- If the server rejects the early data (e.g., because it is not ready to accept it, or because it has determined the data may have been replayed), it sends the `early_data_rejected` indicator in the `EncryptedExtensions` message. In this case, the server **must discard** the early data and process the request again as a normal (non-early) request after the handshake completes.

**Step 4: Post-Handshake Application Data**

After the server's `Finished` message, normal encrypted application data proceeds using the main `client_application_traffic_secret`, which is derived separately from the PSK + ECDHE combined premaster secret.

### 2.3 Key Derivation Details

TLS 1.3 uses separate traffic secrets for early data and normal data:

```
early_secret     = HKDF-Extract(PSK, 0)

early_data_secret = HKDF-Expand-Label(
                        early_secret,
                        "e early traffic",
                        ClientHello.early_data_hash,
                        HashLen
                    )

# For normal application data after handshake:
handshake_secret = HKDF-Expand-Label(
                     derived_secret,
                     "derived",
                     ClientHello + ServerHello + ...,
                     HashLen
                   )

client_app_secret = HKDF-Expand-Label(
                        handshake_secret,
                        "c ap traffic",
                        Handshake_hash,
                        HashLen
                    )
```

The separation of `early_data_traffic_secret` and `client_application_traffic_secret` ensures that the keys used for early data are distinct from the keys used for the normal handshake and application data. This separation prevents key confusion attacks where early data keys could be confused with post-handshake keys.

### 2.4 Limitations on Early Data

TLS 1.3 imposes several restrictions on what can be sent in early data:

1. **Single flight**: Early data can be sent only once — in the first flight of the connection. It cannot be sent again in a subsequent flight, even if the server rejects it initially. This is because the server cannot distinguish between a legitimate retransmission and a replay.
2. **Method restriction**: The application protocol (e.g., HTTP) should ideally restrict early data to idempotent methods (GET, HEAD, OPTIONS, TRACE) that have no side effects. Non-idempotent methods (POST, PUT, DELETE) could cause duplicate side effects if replayed.
3. **Size limit**: The `early_data` extension has a maximum size of $2^{24}$ bytes (16 MiB).

---

## 3. Security Weaknesses

### 3.1 Replay Attack (The Fundamental Vulnerability)

The most critical and well-known security weakness of 0-RTT is **replayability**.

**The attack:** Because the early data is sent in the first flight and encrypted with the session ticket key (known only to the server), any network-level adversary who can observe the connection can capture the `ClientHello` containing the early data and replay it to the server. The server, seeing a valid session ticket and correct MAC, will decrypt and process the early data as if it were the legitimate client sending it for the first time.

**Example scenarios:**

1. **Financial transaction replay**: A client sends an HTTP `POST` request in early data to transfer $1,000 to an account. An attacker on the network captures the `ClientHello` with the early data. Later, the attacker replays the same `ClientHello` to the server, and the server processes the transfer again, charging the client twice.

2. **Order duplication**: An e-commerce client sends an order in early data. An attacker replays it, and the customer receives two identical orders.

3. **State modification**: An attacker replays a `POST` request that changes a user's email address or password, effectively hijacking the account.

**Why TLS 1.3 cannot prevent this:** The server cannot determine whether a given `ClientHello` is the first transmission of a particular `ClientHello` or a replay of a previously observed `ClientHello`. The session ticket is valid regardless of when it is presented, and the server has no way to tag or bind the early data to a specific connection attempt. This is fundamentally an issue of the protocol's design: early data is sent before the server's handshake, so the server cannot include a nonce or a one-time binding in the encrypted context.

### 3.2 Server-Enforced Mitigation: early_data_rejected

TLS 1.3 provides a mechanism for the server to reject early data by setting the `early_data_rejected` flag in `EncryptedExtensions`. However, this mitigation is **insufficient** against replay attacks:

- If the server sends `early_data_rejected`, it must discard the early data and process the request again as a normal request (after the handshake completes). But the replayed early data has **already been processed** by the server before the `early_data_rejected` flag is sent. The side effects of the replayed request (e.g., a database update, a financial transaction) have already occurred.
- The server can only learn about the rejection **after** processing the early data, which means the damage has already been done.

### 3.3 Application-Layer Responsibility

Because TLS 1.3 cannot prevent replay at the protocol level, the **application layer** must implement its own protections:

1. **Idempotency**: Application protocols should design operations to be idempotent. HTTP methods such as `GET`, `HEAD`, `OPTIONS`, and `TRACE` are naturally idempotent (repeating the request has the same effect as executing it once). Non-idempotent methods (`POST`, `PUT`, `DELETE`) must be protected by application-level tokens (e.g., unique request identifiers, one-time-use nonces).

2. **One-time-use tokens**: For non-idempotent operations, the application should include a unique token in each request that the server tracks and rejects if seen twice. This shifts the replay protection burden from the transport layer to the application layer.

3. **Restriction to safe methods**: Clients should avoid sending non-idempotent data in early data. The TLS 1.3 specification recommends that clients only send early data for methods that are safe according to the HTTP specification (RFC 7231 Section 4.2.1: GET, HEAD, OPTIONS, TRACE).

4. **Server-side configuration**: Servers should be configured to disable early data entirely for sensitive endpoints, or to only accept early data for GET/HEAD requests.

### 3.4 Early Data Key Separation Mitigation (Partial)

TLS 1.3 mitigates one specific attack class by deriving the `early_data_traffic_secret` separately from the `client_application_traffic_secret`. This ensures that:

- An attacker who learns the main application data keys cannot decrypt or forge early data.
- An attacker who learns the early data keys cannot decrypt or forge normal handshake traffic.

However, this separation does not prevent replay — it only limits the scope of damage from key compromise.

### 3.5 Other Considerations

**Replay window**: The replay window is essentially unlimited. As long as the session ticket remains valid (which depends on the server's ticket lifetime policy, typically 24 hours to several days), the captured early data can be replayed.

**No forward secrecy for early data keys**: While the main 0-RTT handshake (PSK + ECDHE) provides forward secrecy for the post-handshake traffic, the early data keys are derived from the PSK without ECDHE contribution (the PSK alone is used for `early_secret`). If the PSK is later compromised (e.g., if the session ticket is leaked), an attacker can decrypt previously sent early data. However, this is not unique to 0-RTT — any session ticket compromise reveals the entire session's traffic.

**Information leakage**: The early data, though encrypted, is still transmitted in the `ClientHello`. An observer cannot read it, but the presence of a `pre_shared_key` extension with `early_data` fields is observable, revealing that the client is a repeat visitor and that it is attempting 0-RTT.

---

## 4. Summary

| Aspect | Description |
|--------|-------------|
| **Benefit** | Eliminates one RTT for resumed connections, reducing handshake latency from 2-RTT to 1-RTT (full) or 0-RTT (resumed), with significant improvement for high-latency networks and latency-sensitive applications. |
| **Operation** | Client includes a PSK identity (session ticket) and encrypted early data in the first `ClientHello`. Server decrypts the ticket, derives the early data traffic keys, processes the early data immediately, and optionally accepts or rejects it. The PSK is combined with ECDHE to preserve forward secrecy. |
| **Security weakness** | Early data is **replayable** by any network observer who can capture and resend the `ClientHello`. The server cannot distinguish the first transmission from a replay. The `early_data_rejected` flag arrives too late to prevent damage. Application-layer protections (idempotency, one-time tokens) are required. |
| **Mitigation** | Application should use idempotent methods for early data; servers should restrict early data acceptance to safe/idempotent operations; one-time-use tokens at the application layer; disable early data for sensitive endpoints. |
