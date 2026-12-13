# Problem 4 — Question F: TLS 1.3 0-RTT (Zero Round-Trip Time)

## 1. What Is 0-RTT?

**0-RTT (Zero Round-Trip Time)** is a TLS 1.3 feature that allows a client to send **application data** in the same message that initiates a resumed session handshake, without waiting for any response from the server. This means the client can send its first application data **immediately** upon deciding to reconnect, eliminating the round-trip latency that would otherwise be required for the handshake.

In a standard TLS 1.3 full handshake, the client waits for the server's ServerHello (and subsequent encrypted handshake messages) before it can send any application data — this costs 1-RTT. With 0-RTT, the client sends application data **concurrently** with the ClientHello that resumes the session, achieving **0-RTT** from the client's perspective.

---

## 2. Benefits of 0-RTT

### 2.1 Reduced Latency for Reconnecting Clients

The primary benefit of 0-RTT is **latency reduction**. For clients that frequently reconnect to the same server (e.g., mobile clients with intermittent connectivity, CDN clients, IoT devices), avoiding a full handshake round-trip can save significant time:

- On a high-latency connection (e.g., cross-continental, 200ms RTT), 0-RTT can reduce the connection setup time from ~200ms to ~0ms for the client.
- On mobile networks with variable latency and potential packet loss, eliminating a round-trip also reduces the risk of handshake failures due to timeouts or radio state changes.

### 2.2 Performance for Latency-Sensitive Applications

For web applications, HTTP request latency is directly tied to user-perceived performance:

- **Web Page Load**: Each TLS handshake adds latency before the first HTTP request can be sent. With HTTP/2 or HTTP/3 multiplexing, multiple HTTP requests can be pipelined over a single connection, but the connection setup latency still affects the first request. 0-RTT eliminates this overhead.
- **API Calls**: High-frequency API clients (e.g., real-time services, gaming servers, financial data feeds) benefit from reduced per-request latency.
- **Web Push and Background Sync**: Mobile push notifications and background data sync often involve brief, infrequent connections. The handshake latency can be comparable to or exceed the actual data transfer time. 0-RTT makes these interactions feel instant.

### 2.3 Improved User Experience for Intermittent Connections

Clients on unstable networks (mobile, satellite, IoT) often need to reconnect frequently. Each reconnection with a full TLS handshake introduces latency and the risk of connection failure. 0-RTT makes reconnection nearly instant, improving the perceived reliability and responsiveness of applications.

### 2.4 Compatibility with HTTP/2 and HTTP/3

0-RTT is designed to work seamlessly with HTTP/2 and HTTP/3:

- **HTTP/2**: 0-RTT data can be sent immediately after the TLS handshake begins. Since HTTP/2 multiplexes streams over a single connection, the early data does not interfere with other streams that may open once the full handshake completes.
- **HTTP/3**: Built on QUIC, which already provides 0-RTT connection resumption at the transport layer. TLS 1.3 0-RTT complements this at the application layer.

### 2.5 Reduced Server Load (Per-Connection)

A 0-RTT handshake requires fewer messages to be exchanged, reducing:
- CPU usage on both client and server (fewer cryptographic operations for the full handshake).
- Network bandwidth (one less round-trip of handshake data).
- TLS session state lookups on the server side (a single ticket decryption vs. a full certificate chain transmission).

---

## 3. Operation of 0-RTT

### 3.1 Prerequisites: Session Resumption with Tickets

0-RTT is only available when the client has **previously established a session** with the server and possesses a valid **session ticket**. The process begins with a normal TLS 1.3 handshake using the ticket-based resumption mechanism:

**Initial Full Handshake (establishing the session ticket):**
```
Client → Server: ClientHello
Client ← Server: ServerHello, EncryptedExtensions, Certificate,
                  CertificateVerify, Finished, NewSessionTicket
Client → Server: Finished
```

The server sends a **NewSessionTicket** message containing an **encrypted session ticket** that encapsulates:
- The server's **Connection ID** (for connection migration, relevant in QUIC).
- The **early_data** indication, which signals that the ticket supports 0-RTT (if the server supports it).
- The **ticket lifetime** (in seconds), indicating how long the ticket remains valid.
- The **ticket age add** value (used for 0-RTT key derivation — see Section 3.3).
- The **ticket context** (opaque, server-defined data).

### 3.2 0-RTT Handshake Flow

When the client reconnects with the stored ticket, the 0-RTT handshake proceeds as follows:

```
Client → Server: ClientHello (with ticket + early_data + key_share)
  [Client also sends 0-RTT Application Data in this same message]

Client ← Server: ServerHello, EncryptedExtensions, Certificate,
                  CertificateVerify, Finished

Client → Server: Finished

  [Server processes 0-RTT data (may accept or reject)]

Client ← Server: Application Data
Client → Server: Application Data
```

**Key details of the ClientHello:**

The ClientHello for a 0-RTT connection includes:

1. **session_ticket extension**: Contains the session ticket received during the initial handshake. This ticket contains the necessary cryptographic state for resuming the session.

2. **early_data extension**: Present if the client wishes to send 0-RTT data. Its presence signals to the server that:
   - The client intends to send application data with the ClientHello.
   - The server should be prepared to accept or reject the 0-RTT data.
   - If the server rejects, the client must re-send the data after the handshake completes (at 1-RTT).

3. **key_share extension**: Contains the client's ephemeral DH key share. As with all TLS 1.3 handshakes, the key exchange must use (EC)DHE to ensure forward secrecy for the 0-RTT keys.

### 3.3 0-RTT Key Derivation

TLS 1.3 derives **separate keys** for 0-RTT data, distinct from the handshake keys and the application data keys. This separation is critical for security:

The **early secret** is derived from the ticket's PSK:
```
psk_shared_secret = HKDF-Extract(0, ticket_nonce, ticket_master_secret)
early_secret = HKDF-Extract(derived, psk_shared_secret)
```

The **0-RTT keys** are then derived from the early secret:
```
early_traffic_secret = HKDF-Expand(early_secret, "c e traffic", Hash(Handshake Context), HashLen)
```

From the early traffic secret, the following keys are derived for encrypting and decrypting 0-RTT data:
```
client_early_traffic_secret → early_encrypt/decrypt keys → early exporter master secret
```

The record keys and IVs for 0-RTT are derived using the standard HKDF-Expand mechanism, with the sequence number starting at 0 for the early data.

**Important:** The 0-RTT keys are **independent** of the handshake keys and application data keys. This means:
- 0-RTT data is encrypted with a different key than post-handshake application data.
- If the 0-RTT keys are compromised, the compromise does not directly affect the handshake or application data keys (assuming the PSK was not also compromised).
- However, the same 0-RTT key is used for all 0-RTT data sent with a given ticket, so **replay attacks are the primary concern** (see Section 4).

### 3.4 Server-Side 0-RTT Processing

Upon receiving a ClientHello with early_data, the server has three possible responses:

1. **Accept 0-RTT data**: The server accepts the 0-RTT data and processes it. The server's `early_data` indication is absent from its ServerHello.

2. **Reject 0-RTT data**: The server cannot accept 0-RTT data (e.g., the ticket is expired, the server does not support 0-RTT for this session, or the server is overloaded). The server's ServerHello includes the `early_data` extension to indicate rejection. The client then re-sends its application data after the handshake completes (at 1-RTT).

3. **Queue 0-RTT data**: The server receives but cannot immediately process the 0-RTT data (e.g., it has not yet been verified that the client possesses the PSK). The server processes the data after the client's Finished message confirms the handshake. This is a server implementation detail.

**Server ticket processing:**
1. Decrypt the session ticket using the server's current ticket encryption key (TEK).
2. Verify the ticket has not expired (check ticket lifetime + current time < ticket receipt time + max lifetime).
3. Check if the ticket supports 0-RTT (early_data field).
4. Derive the PSK shared secret and verify the PSK identity (the PSK identity in the ClientHello must match the one from the original handshake).
5. If all checks pass, the server can accept the 0-RTT data.

### 3.5 Post-0-RTT Key Evolution

After the 0-RTT keys are established, the key schedule **evolves** as the handshake progresses:

1. **Early keys** are used for 0-RTT data.
2. After the server's Finished message, **handshake keys** are derived for the remaining handshake messages.
3. After the client's Finished message, **application data keys** are derived for subsequent Application Data records.

Each phase uses a **different key**, preventing cross-phase key confusion. The 0-RTT data is **never** re-encrypted with the post-handshake keys — it is either accepted as-is or rejected.

---

## 4. Security Weaknesses of 0-RTT

The primary security weakness of 0-RTT is the **replay attack vulnerability**. This is not a flaw in the protocol design per se — it is an inherent trade-off of sending data before the server has verified the client's identity.

### 4.1 Replay Attack

A **replay attack** occurs when an attacker who passively observes a TLS connection intercepts and records the client's 0-RTT data (which is sent in the clear over the network, albeit encrypted by the Record Protocol, the attacker can decrypt it if they are a MITM attacker who also performed a downgrade). More specifically:

**Attack scenario:**
1. The client sends 0-RTT data (e.g., an HTTP POST request to transfer money) during a resumed TLS session.
2. An attacker passively observes this traffic (or performs a MITM attack during the initial handshake to capture the 0-RTT data).
3. The attacker retransmits (replays) the captured 0-RTT data to the server, potentially causing the same action to be performed again.

**Why replay is possible:**
- 0-RTT data is sent before the server has verified the client's identity (the client's Finished message, which proves possession of the PSK, comes after the 0-RTT data).
- The server must process 0-RTT data before it knows whether the sender is the legitimate client or an attacker.
- TLS 1.3 has no mechanism to cryptographically bind 0-RTT data to a specific client instance that would prevent replay.

**Why it is inherent to 0-RTT:**
- If the server verified the client's identity before processing 0-RTT data, that would require at least one round-trip, defeating the purpose of 0-RTT.
- The protocol prioritizes low latency over anti-replay guarantees for early data.

### 4.2 Impact of Replay Attacks

The impact of a replay attack depends on the **semantics of the 0-RTT application data**:

| Data Type | Replay Impact | Safe? |
|-----------|--------------|-------|
| **Idempotent** (GET, HEAD, OPTIONS) | Low — re-executing the same request has no additional effect | Generally safe |
| **Non-idempotent** (POST, PUT, DELETE) | High — replay may duplicate a transaction, delete data, or trigger unintended side effects | NOT safe |
| **Sensitive** (passwords, credentials) | High — replay of credentials could be used to authenticate the attacker | NOT safe |
| **State-changing** (user profile update) | High — replay may create duplicate state changes | NOT safe |

**Concrete examples of replay impact:**
- A 0-RTT HTTP POST requesting a payment of $1,000 could be replayed, resulting in a second payment.
- A 0-RTT HTTP DELETE request could be replayed, deleting a resource twice (if the server allows deleting an already-deleted resource).
- A 0-RTT HTTP POST changing a user's email address could be replayed to lock the legitimate user out.

### 4.3 Limited Window of Vulnerability

TLS 1.3 mitigates replay risk through several mechanisms, but these do not fully eliminate the threat:

1. **Ticket lifetime**: The server assigns a lifetime to each session ticket (typically 5 minutes to 1 hour, configurable). 0-RTT data can only be replayed within this window. After the ticket expires, the replay is no longer valid.

2. **Server-side replay detection**: Servers can implement application-level replay detection by:
   - Tracking sequence numbers or nonces for 0-RTT data.
   - Maintaining a cache of recently seen 0-RTT data (e.g., using a hash of the request).
   - Implementing idempotency keys in the application protocol (e.g., an `Idempotency-Key` header in HTTP).
   - Using backend mechanisms (e.g., database-level uniqueness constraints).

   However, these mechanisms are **application-layer** solutions, not protocol-level guarantees. They require careful implementation and add state management complexity.

3. **PSK identity binding**: The PSK identity (derived from the original handshake) is bound to the early data. An attacker cannot simply replay the 0-RTT data to a different session — the replay must target the same server and use the same ticket. But this does not prevent replay within the same session window.

### 4.4 Other Security Considerations

#### 4.4.1 Downgrade to 0-RTT Rejection

While not a direct vulnerability, a server that inconsistently handles 0-RTT acceptance/rejection across replicas can lead to **session desynchronization**:
- If the server load balances traffic across multiple replicas, and one replica accepts 0-RTT data while another rejects it (because the ticket state was not replicated), the client may be confused.
- The client re-sends the data at 1-RTT if rejected, which may or may not cause duplicate processing depending on idempotency.

#### 4.4.2 Early Data Key Compromise

If an attacker compromises the server's ticket encryption key (TEK), they can:
- Decrypt any session ticket.
- Derive the early traffic secret.
- Decrypt any 0-RTT data sent with any ticket encrypted under that TEK.
- Potentially replay that data.

This is the same risk as compromising the master session state in any session resumption scheme. The 0-RTT keys are derived from the PSK, which is derived from the ticket — so the TEK compromise compromises 0-RTT security.

#### 4.4.3 Information Leakage

While 0-RTT data is encrypted by the Record Protocol, the **presence** of the `early_data` extension in the ClientHello reveals that the client intends to send 0-RTT data. An eavesdropper who cannot decrypt the data can still infer:
- That the client has a valid session ticket for this server.
- That the client is retrying or reconnecting.
- The approximate size of the 0-RTT data (via the record length, which is encrypted but its size is visible).

This is a minor privacy concern compared to the full handshake encryption improvements of TLS 1.3, but it is worth noting.

#### 4.4.4 No Forward Secrecy for 0-RTT Data

While the key exchange provides forward secrecy for the handshake and application data, **0-RTT data does not benefit from forward secrecy in the traditional sense**:
- The 0-RTT keys are derived from the PSK, which is derived from the ticket.
- If the ticket encryption key is compromised, all 0-RTT data from sessions covered by that ticket can be decrypted (past or future).
- This is a fundamental difference from the full handshake, where the (EC)DHE key exchange provides forward secrecy even if the server's long-term key is compromised.

#### 4.4.5 0-RTT Data Does Not Participate in Transcript Binding

The 0-RTT data is **not** included in the handshake transcript that is bound to the Finished message. This means:
- The server cannot cryptographically prove to the client that it processed a specific piece of 0-RTT data as part of the handshake.
- The client cannot prove to the server (at the protocol level) that the server received a specific piece of 0-RTT data.
- This is a consequence of the protocol design (0-RTT data is sent before the handshake completes), but it means that 0-RTT data must be handled at the application layer for reliable delivery and acknowledgment.

---

## 5. TLS 1.3 0-RTT Security Model Summary

| Aspect | TLS 1.3 0-RTT |
|--------|---------------|
| **Data sent with** | ClientHello (during session resumption) |
| **Encryption keys** | Derived from PSK (early_traffic_secret) |
| **Confidentiality** | Yes, encrypted by AEAD (same as other records) |
| **Integrity** | Yes, AEAD authentication tag |
| **Authentication** | Implicit (server trusts the ticket, which was issued to the client) |
| **Forward secrecy** | No — derived from ticket, which is decryptable with server's TEK |
| **Replay protection** | No — inherent limitation of sending data before server verification |
| **Replay window** | Ticket lifetime (configurable, typically short) |
| **Safe data** | Idempotent requests only (GET, HEAD) |
| **Unsafe data** | Non-idempotent, state-changing, or sensitive data (POST, PUT, credentials) |

---

## 6. Conclusion

TLS 1.3 0-RTT provides a valuable **latency optimization** for reconnecting clients, enabling application data to be sent immediately upon session resumption. Its operation is well-integrated into the TLS 1.3 handshake, using a separate key derivation path (the early secret) to encrypt and authenticate the early data.

However, the fundamental trade-off is that **0-RTT data is sent before the server verifies the client's identity**, making replay attacks unavoidable at the protocol level. TLS 1.3 mitigates this through ticket lifetime limits and server-side mechanisms, but the protocol itself does not prevent replay. Consequently, 0-RTT should only be used for **idempotent, non-sensitive** application data. This limitation is explicitly acknowledged in RFC 8446, Section 4.2.10, which states:

> "Applications must not consider 0-RTT data to be authenticated until it is confirmed by the Finished message."

The design philosophy of TLS 1.3's 0-RTT is clear: **optimize for the common case** (idempotent GET requests, health checks, CDN requests) while leaving non-idempotent operations to the safer 1-RTT path. This pragmatic approach accepts a known, limited vulnerability in exchange for a significant performance benefit, and provides the protocol-level tools for applications to handle the remaining cases safely.
