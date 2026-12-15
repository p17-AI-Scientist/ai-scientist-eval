# Question F — TLS 1.3 0-RTT Feature (5 points)

## 1. What Is 0-RTT?

The **0-RTT (zero round-trip time)** feature of TLS 1.3 allows a client that has previously established a connection with a server to send **application data in its very first message** — the initial `ClientHello` of a new handshake. No handshake round-trips are needed before the data is transmitted.

In TLS 1.3, a full handshake takes 1-RTT (one round-trip for `ClientHello` ↔ `ServerHello`, with the first application data sent alongside the client's `Finished` message). Session resumption in TLS 1.2 (via session tickets or session IDs) takes 1-RTT. With 0-RTT, a resumed connection requires **zero round-trips**: the client's first message contains both the handshake initiation and the first application data.

---

## 2. Benefits of 0-RTT

### 2.1 Elimination of Handshake Latency for Resumed Connections

The most direct benefit is **latency reduction**. On a connection with round-trip time $RTT$, a full TLS 1.3 handshake adds $RTT$ before any application data can be sent, and a TLS 1.2 resumption adds $2 \cdot RTT$. With 0-RTT, the latency for a resumed connection is **zero** (from the handshake perspective).

For a user on a mobile network with $RTT \approx 150$ ms, this eliminates the full handshake overhead, making the connection feel instant.

### 2.2 Improved Performance for Short-Lived Connections

TLS is most impactful for HTTP/2 and HTTP/3 connections, where:

- Each request–response pair is a separate connection (especially under HTTP/2, where connection coalescing is imperfect).
- Many connections are short-lived, sending only a few hundred bytes.
- The fixed cost of the handshake dominates the total latency.

In such cases, 0-RTT reduces the effective cost of connection setup from $RTT$ (or $2 \cdot RTT$) to **zero**, significantly improving page load times and API response latencies.

### 2.3 Enabling New Application Paradigms

0-RTT makes it feasible for applications to:

- Open a fresh TLS connection for each request (rather than maintaining long-lived connections), improving security through connection isolation while avoiding handshake latency.
- Implement "instant resume" for games, IoT devices, and other applications that frequently disconnect and reconnect.

### 2.4 Backward Compatibility

0-RTT is an **optional extension**. A server can support TLS 1.3 without enabling 0-RTT, and a client that does not support 0-RTT will fall back to the 1-RTT full handshake. The mechanism is fully compatible with existing TLS 1.2 infrastructure because the 0-RTT data is sent only after the server has accepted a TLS 1.3 session.

---

## 3. How 0-RTT Operates

### 3.1 Overview: Two-Phase Process

0-RTT works in two phases:

1. **1-RTT handshake (past)**: The client and server perform a regular 1-RTT TLS 1.3 handshake. At the end, the server sends a **session ticket** (a symmetrically encrypted blob) to the client. This ticket encodes the session state (keys, cipher suite, server identity).

2. **0-RTT handshake (current)**: The client uses the session ticket to derive the same session keys and sends 0-RTT data in its first `ClientHello`.

### 3.2 Phase 1: Establishing the Session Ticket

During a regular 1-RTT handshake, the following steps establish the foundation for 0-RTT:

1. The client sends a `ClientHello` with `psk_key_exchange_modes` extension:
   ```
   struct {
       PskKeyExchangeMode modes<1..2^8-1>;
   } PskKeyExchangeModesExtension;
   
   enum { psk_only(0), psk_dhe_ke(1), (255) } PskKeyExchangeMode;
   ```
   This signals to the server that the client supports 0-RTT PSK mode.

2. The server accepts PSK by including a **PSK identity** in its `ServerHello`:
   ```
   struct {
       uint8 select_psk_identity<0..2^8-1>;
       opaque token<0..2^16-1>;
   } PskIdentity;
   ```
   The token is the encrypted session ticket.

3. The PSK key exchange is used (mode `psk_only` or `psk_dhe_ke`). If `psk_dhe_ke`, the client and server also exchange (ec)DHE key shares for additional forward secrecy.

4. The server encrypts the session state into a ticket using a server-side **ticket encryption key** (TEK):
   $$
   \text{ticket} = \text{Encrypt}_{\text{TEK}}(\text{session state})
   $$
   The session state includes:
   - The handshake transcript hash
   - The derived session keys
   - The cipher suite
   - The server identity
   - The ticket lifetime

5. The server sends the ticket to the client in the `NewSessionTicket` message.

### 3.3 Phase 2: 0-RTT Handshake

When the client reconnects with the same server, it performs the 0-RTT handshake:

1. **`ClientHello` with PSK and early data**:

   The client sends a `ClientHello` that includes:
   - A `psk_binders` field containing a binding for the PSK identity.
   - A `key_share` extension with the client's (ec)DHE key share (for post-handshake forward secrecy).
   - The session ticket from the previous handshake.

   The `psk_binders` is an HMAC-like integrity check:
   $$
   \text{psk\_binder} = \text{HMAC}(\text{early\_data\_key}, \text{handshake\_transcript\_hash})
   $$
   where the binder is computed over the handshake transcript up to but not including the binder itself.

2. **Server validation**:

   Upon receiving the `ClientHello`, the server:
   - Decrypts the session ticket using its TEK to recover the session keys and transcript.
   - Recomputes the PSK binder using the recovered keys and verifies it matches the client's binder.
   - Checks that the ticket has not expired (using the ticket's lifetime).
   - Checks its own policy: is the server willing to accept 0-RTT data from this client?

3. **Server response**:

   If the server accepts 0-RTT:
   - It sends `ServerHello` selecting the PSK and the client's preferred `key_share`.
   - It sends `EncryptedExtensions`, `Certificate`, `CertificateVerify`, and `Finished` — all encrypted with keys derived from the PSK.
   - The server begins processing the 0-RTT data.

4. **Client sends early data**:

   The client includes early data in a special record:
   ```
   struct {
       opaque context<0..255>;
       opaque early_data<0..2^24-1>;
   } EarlyData;
   ```
   This data is encrypted using the **early data encryption key**:
   $$
   \text{early\_data\_key} = \text{HKDF-Expand}(\text{server\_early\_traffic\_secret}, \text{"early\_data"}, 0)
   $$
   $$
   \text{early\_data\_iv} = \text{HKDF-Expand}(\text{server\_early\_traffic\_secret}, \text{"iv"}, 0)
   $$

### 3.4 Key Derivation for 0-RTT

The TLS 1.3 key schedule is structured to support 0-RTT naturally. The key hierarchy is:

$$
\text{early\_traffic\_secret} = \text{HKDF-Expand}(\text{res\_secret}, \text{"e traffic"}, \text{HashLen})
$$

$$
\text{client\_early\_traffic\_secret} = \text{HKDF-Expand-L}(\text{early\_traffic\_secret}, \text{"c e traffic"}, 0)
$$

$$
\text{server\_early\_traffic\_secret} = \text{HKDF-Expand-L}(\text{early\_traffic\_secret}, \text{"s e traffic"}, 0)
$$

From the `server_early_traffic_secret`, the server derives:
- `server_early_traffic_key` — used to decrypt 0-RTT data
- `server_early_traffic_iv` — used as the AEAD nonce for 0-RTT
- `early_data_key` — used to compute the PSK binder

From the `client_early_traffic_secret`, the client derives:
- `client_early_traffic_key` — used to encrypt 0-RTT data
- `client_early_traffic_iv` — used as the AEAD nonce

After the server processes the `Finished` message, normal traffic keys are derived:

$$
\text{res\_traffic\_secret} = \text{HKDF-Expand}(\text{shared\_secret}, \text{"res traffic"}, \text{HashLen})
$$

$$
\text{server\_write\_key} = \text{HKDF-Expand-L}(\text{derived\_secret}, \text{"key"}, 0)
$$

### 3.5 0-RTT with (ec)DHE

TLS 1.3 supports two PSK key exchange modes:

| Mode | Forward Secrecy | Description |
|---|---|---|
| `psk_only` (0) | **No additional PFS** | Only PSK is used. If the session ticket is stolen, the attacker can decrypt all 0-RTT data from the session. |
| `psk_dhe_ke` (1) | **Yes** | PSK and (ec)DHE are both used. The server sends its DHE share in `ServerHello`, and the shared secret combines PSK and DHE contributions. This provides forward secrecy for 0-RTT data even if the ticket is compromised. |

In the `psk_dhe_ke` mode, the shared secret is:
$$
\text{shared\_secret} = \text{HKDF-Extract}(\text{PSK}, \text{DHE shared value})
$$

### 3.6 Server Rejection of 0-RTT

The server can reject 0-RTT in two ways:

1. **Explicit rejection via server behavior**: The server processes the 0-RTT data but then **rejects the request** (e.g., returns HTTP 425 Too Early or HTTP 403 Forbidden). The server may still respond normally if it considers the request valid.

2. **Discarding 0-RTT data**: The server may silently discard the 0-RTT data and send a normal server response to the client's subsequent 1-RTT handshake. The client must then retransmit the data in the 1-RTT application data.

The TLS 1.3 specification requires that a server that rejects 0-RTT must still complete the handshake normally, and it must not send application data until after the `Finished` message.

---

## 4. Security Weaknesses of 0-RTT

### 4.1 Replay Attack (Primary Vulnerability)

The most significant and inherent security weakness of 0-RTT is that **TLS 1.3 provides no replay protection for early data**. This is a fundamental property of the protocol design, not an implementation flaw.

#### Why TLS 1.3 Cannot Prevent Replay of 0-RTT

Consider the following:

1. The client encrypts early data with `early_data_key` derived from the session ticket.
2. The server receives the early data and processes it.
3. An attacker, observing the network, captures the `ClientHello` (including the early data) and replays it to the server.

From the server's perspective, the replayed early data **looks identical** to the original. The server has no way to distinguish the replay from the original because:

- The early data is encrypted under a key the server derived from the session ticket.
- The replayed `ClientHello` is valid — the PSK binder verifies correctly.
- The AEAD tag on the early data is correct because it was generated with the correct key.
- There is no per-request nonce, sequence number, or unique identifier that the server can check, because the early data must be sendable **before** the server sends any response.

Unlike normal (non-0-RTT) TLS traffic, which uses per-record sequence numbers for replay protection, early data has no such mechanism. The sequence numbers in TLS 1.3's record layer are used for normal traffic, but the early data is sent before the server has established its record context.

#### Impact of a Replay Attack

If an attacker replays 0-RTT data, the server processes it **a second time**. The consequences depend on the application:

- **Non-idempotent requests**: If the early data is a "purchase" request, the attacker can cause the server to process the purchase twice (charging the user two times).
- **Status-changing requests**: If the early data is a "transfer funds" request, the attacker can transfer funds twice.
- **Credential submission**: If the early data contains login credentials, the attacker can cause the server to process the same authentication attempt twice.

The severity of replay depends on whether the early data is **idempotent** — i.e., whether processing it multiple times produces the same result as processing it once.

#### Example: HTTP Replay Scenario

```
Original 0-RTT handshake:
  Client                          Server
   |--- ClientHello + early_data ->|
   |                               |  ← Attacker captures this record
   |<-- ServerHello + ... --------|
   |                               |  Server processes early_data (e.g., POST /checkout)
   |                               |  Result: one order placed

Replay attack:
  Client                          Server
   |--- ClientHello + early_data ->|  ← Attacker replays captured record
   |<-- ServerHello + ... --------|
   |                               |  Server processes EARLY DATA AGAIN
   |                               |  Result: TWO orders placed!
```

#### Why Standard Mitigations Do Not Apply

Standard anti-replay mechanisms are ineffective:

- **Sequence numbers**: TLS 1.3 record-layer sequence numbers protect normal traffic, but early data is sent before the server has established the record context.
- **Monotonic counters**: There is no way for the server to maintain a per-connection replay counter before the server's `Finished` message.
- **Nonces**: The AEAD encryption for early data does not include per-request uniqueness because the client generates the data before knowing if the server will accept 0-RTT.

### 4.2 Server-Side Denial of Service (DoS)

An attacker can exploit 0-RTT to amplify server-side costs:

- **Resource amplification**: A single 0-RTT request that causes the server to perform an expensive operation (e.g., database write, email send) can be replayed multiple times by different attackers, each sending their own copy of the captured early data.
- **Ticket exhaustion**: The attacker can force the server to allocate resources for each 0-RTT request before knowing if the request is legitimate.
- **Application-level amplification**: If the early data triggers a cascade (e.g., a notification push), the amplification factor can be very high.

This is particularly dangerous when combined with replay attacks: an attacker captures an expensive 0-RTT request and replays it from many sources.

### 4.3 Limited Forward Secrecy for 0-RTT Data

When using the `psk_only` key exchange mode:

- The session ticket (TEK) is a **long-lived secret**.
- If the server's TEK is compromised, the attacker can decrypt **all past 0-RTT data** from all sessions that used `psk_only` mode.
- This is distinct from the forward secrecy of the main session: the normal (ec)DHE exchange provides forward secrecy for the 1-RTT application data, but 0-RTT data is encrypted under a separate key derived from the PSK alone.

Using `psk_dhe_ke` mitigates this by adding a DHE contribution to the shared secret:
$$
\text{shared\_secret} = \text{HKDF-Extract}(\text{PSK}, \text{DHE shared value})
$$
However, the early data encryption key is derived from the **server_early_traffic_secret**, which is derived from the **res_secret** (not from the post-handshake shared secret). Therefore, even with `psk_dhe_ke`, the 0-RTT data is **not forward-secrecy-protected** against session ticket compromise.

Only by using a fresh PSK for each connection (which defeats the purpose of 0-RTT) or by applying application-level encryption to early data can forward secrecy for 0-RTT data be achieved.

### 4.4 Information Leakage

The 0-RTT `ClientHello` still leaks information to network observers, similar to any TLS 1.3 handshake:

- The **PSK identity** reveals that the client has previously connected to this server.
- The **early data length** may reveal information about the request type (e.g., a large POST body vs. a small GET request).
- The **cipher suite selection** and **key_share values** reveal the client's capabilities and preferences.

### 4.5 Server Policy Complexity

0-RTT introduces significant complexity in server security policy:

- **Server must decide per-request whether to accept or reject 0-RTT data.** This is a runtime decision that depends on:
  - The server's current security state (e.g., has the TEK been rotated?).
  - The type of the incoming request (e.g., is this a read vs. write request?).
  - Application-layer knowledge (e.g., is the request idempotent?).

- **The server cannot know if early data is legitimate or replayed**, so it must either:
  - Process all 0-RTT data and risk processing replays (requiring application-level idempotency).
  - Implement application-level anti-replay mechanisms (requiring additional state, coordination, and complexity).

- **Conflicts with HTTP semantics**: HTTP/2 and HTTP/3 have their own mechanisms for handling duplicate requests. Coordinating TLS 0-RTT with these layers is complex and error-prone.

---

## 5. Mitigations for 0-RTT Security Weaknesses

### 5.1 Application-Level Idempotency

The most common and effective mitigation is to ensure that early data contains **only idempotent requests**. An HTTP request is idempotent if:
$$
f(x) = f(f(x))
$$
i.e., applying the operation multiple times produces the same result as applying it once.

HTTP methods that are idempotent include:
- `GET` — reading data
- `PUT` — replacing a resource (same body = same result)
- `DELETE` — removing a resource
- `OPTIONS` — asking for server capabilities

HTTP methods that are **non-idempotent** include:
- `POST` — creating a resource (multiple POSTs create multiple resources)
- `PATCH` — partial modification

Applications that use 0-RTT should either:
- Only send idempotent requests as early data.
- Assign a **unique request identifier** to each request and maintain a server-side cache of seen identifiers (with a limited TTL).

### 5.2 Request Identifiers (Anti-Replay Tokens)

Applications can embed a unique identifier (e.g., a UUID) in each 0-RTT request. The server maintains a **replay cache** of recently seen identifiers:

$$
\text{seen}(id) \leftarrow \text{true}
$$

If the server receives a request with `id` such that $\text{seen}(id)$ is already true, the server rejects it. The cache must be bounded (to avoid unbounded memory growth) and have a limited TTL (e.g., 5 minutes).

This approach trades off server memory and coordination (across server replicas) for replay protection.

### 5.3 Using `psk_dhe_ke` Mode

While this does not protect 0-RTT data from ticket compromise, it provides forward secrecy for the **main session**, ensuring that the main session keys are not recoverable even if the PSK is leaked.

### 5.4 Server-Side Rate Limiting

The server can rate-limit 0-RTT requests per client or per session ticket to limit the impact of replay attacks:

- **Per-client rate limiting**: Limit the number of 0-RTT requests accepted per session ticket.
- **Per-ticket rate limiting**: Limit the total number of 0-RTT requests that can use a given session ticket.
- **IP-based rate limiting**: Rate-limit based on source IP address.

### 5.5 Application-Layer Encryption

For highly sensitive applications, the application can encrypt early data using its own encryption (e.g., a separate AEAD ciphertext with a unique key). This provides confidentiality and integrity independent of TLS, though it does not prevent replay unless the application-level encryption also includes a nonce.

---

## 6. Summary

| Aspect | Description |
|---|---|
| **What** | Client sends application data in the first `ClientHello` of a resumed TLS 1.3 handshake. |
| **Benefits** | Eliminates handshake latency for resumed connections (0-RTT vs. 1-RTT vs. 2-RTT), improves short-lived connection performance, enables new application paradigms. |
| **Operation** | 1) Server issues session ticket during 1-RTT handshake. 2) Client uses ticket to derive keys and send early data. 3) Server validates ticket, binder, and policy, then processes early data. |
| **Key derivation** | Early data key = `HKDF-Expand(server_early_traffic_secret, "early_data", 0)`. |
| **Primary weakness** | **Replay attacks**: No built-in replay protection; captured early data can be replayed to the server. |
| **Secondary weaknesses** | Server DoS amplification, limited forward secrecy (psk_only mode), information leakage, policy complexity. |
| **Mitigations** | Application-level idempotency, request identifiers with replay cache, rate limiting, psk_dhe_ke mode, application-layer encryption. |
| **Design rationale** | 0-RTT prioritizes latency reduction over replay protection. The protocol delegates replay protection to the application, reflecting the principle that the application is best positioned to determine whether a request is idempotent. |
