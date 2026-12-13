# Problem 4, Question F — TLS 1.3 0-RTT (Early Data)

## Overview

0-RTT (Zero Round-Trip Time), formally known as **Early Data** in RFC 8446 (Section 4.2.10), is a TLS 1.3 feature that allows a client to send application-layer data in its first flight of handshake messages, without waiting for the server's response. This eliminates the handshake latency for returning clients by reusing a previously established session.

0-RTT is only possible when the client and server share a **pre-shared key (PSK)**, which is obtained either through session resumption (from a previous TLS 1.3 handshake) or through externally configured PSKs.

---

## Benefits

### 1. Sub-RTT Latency for Returning Clients

In a standard TLS 1.3 connection, the client must wait one full round-trip (1-RTT) before sending application data:

```
Standard TLS 1.3 (1-RTT):
  ClientHello + key_share ──► ServerHello + EncryptedExtensions + Certificate + Finished
  ◄── Client's first encrypted message (Finished) ──
  Application data can now flow
```

With 0-RTT, the client sends application data **in the very first ClientHello**, achieving true 0-RTT from the application's perspective:

```
TLS 1.3 with 0-RTT (0-RTT):
  ClientHello + key_share + PSK + early_data ──► ServerHello + EncryptedExtensions + ...
  ◄── Application data already received and processed ◄──
```

The application data is delivered to the server before the server has even completed the handshake. This is particularly valuable for:

- **Web browsing:** Fetching static resources (CSS, JS, images) on repeat visits without the TLS handshake delay.
- **API calls:** High-frequency microservice communication where the TLS overhead is a significant fraction of total latency.
- **Streaming protocols:** Reducing the startup time for real-time communication.
- **Mobile applications:** Where network latency is higher and the handshake cost is more pronounced.

### 2. Bandwidth Efficiency

The client embeds early data directly in the ClientHello record, so no additional message exchange is needed. The early data is encrypted using keys derived from the PSK, so it does not increase the number of round-trips or add extra handshake messages. The overhead is limited to the ciphertext of the early data itself.

### 3. Seamless Integration with Existing Client-Server Patterns

0-RTT requires no architectural changes to the application protocol. The client simply includes the `early_data` extension in its ClientHello, and the server processes the early data upon receipt. From the client's perspective, the data is sent and "delivered" in a single operation — no extra handshake waiting is needed.

---

## Operation

### Prerequisite: PSK Establishment

0-RTT requires the client and server to share a PSK. This PSK is typically obtained through a **previous full TLS 1.3 handshake** (1-RTT or 2-RTT). During that previous handshake, the server issues a PSK ticket (an opaque, encrypted blob) to the client. This ticket is stored by the client and presented in subsequent handshakes.

The PSK ticket contains (encrypted under a server-side key known as the PSK binder key):

```
struct {
    opaque ticket<1..2^16-1>;
    uint64 obfuscated_ticket_age;
    uint32 ticket_lifetime;
    uint32 ticket_age_add;
    opaque nonce<0..2^8-1>;
    Extension extensions<0..2^16-1>;
} PSKBinderEntry;
```

The server derives the PSK binder key from the resumption master secret:

```
resumption_master_secret = HKDF-Expand-Label(
    master_secret, "resumption",
    Hash(PSK binder key input), Hash
)
PSK binder key = HKDF-Expand-Label(
    resumption_master_secret, "resumption binder key", "", Hash
)
```

### 0-RTT Handshake Flow

```
Client                                          Server
  │
  │  ClientHello {
  │    versions: TLS 1.3
  │    cipher_suites: [PSK_DHE_..., ...]
  │    psk_key_exchange_modes: [psdhe]
  │    key_share: {X25519_key}
  │    psk {
  │      bindings: {
  │        binder: {PSK binder (MAC over ClientHello)}
  │        external_identity: "session-ticket"
  │      }
  │    }
  │    extensions: {
  │      early_data: {
  │        length: N
  │      }
  │    }
  │    ... (early data bytes follow)
  │  }
  │═══════════════════════════════════════════
  │               Application data (early_data)
  │═══════════════════════════════════════════
  │  ServerHello {
  │    selected_cipher_suite: PSK_DHE_...
  │    selected_identity: 0
  │  }
  │  EncryptedExtensions {
  │    ...
  │  }
  │  Certificate { (encrypted) }
  │  CertificateVerify { (encrypted) }
  │  Finished { (encrypted) }
  │  NewSessionTicket { (optional) }
  │  Application data response
  │◄──────────────────────────────────────────
  │  Client reads server response...
  │  Client may send remaining 1-RTT data
```

### Key Derivation for 0-RTT

The early data is encrypted using keys derived from the **early traffic secret**, which is derived from the **early secret**:

```
PSK → early_secret = HKDF-Extract(PSK, 0)
early_secret → early_traffic_secret = HKDF-Expand-Label(early_secret,
    "e traffic", Hash("early data"), Hash)

early_traffic_secret →
    early_client_1_rtt_secret → early_client_1_rtt key, IV
    early_server_1_rtt_secret → early_server_1_rtt key, IV
```

The early data is encrypted by the client using `early_client_1_rtt_secret` and decrypted by the server using `early_server_1_rtt_secret`. These are separate keys for client→server and server→client directions.

### PSK Binder Verification

To prevent PSK misuse, the client must prove it possesses the PSK without revealing it. This is done via a **PSK binder key**:

```
client_early_secret = HKDF-Extract(0, "")
PSK binder key = HKDF-Expand-Label(
    client_early_secret, "binder",
    Hash(client_early_secret || client Hello), Hash
)
PSK binder = HMAC(PSK binder key, Hash(ClientHello))
```

The server independently computes the binder and compares it to the client-supplied value. If they match, the client is proven to know the PSK. This is essentially a MAC (Message Authentication Code) of the ClientHello, proving possession of the PSK without transmitting it in the clear.

### Server Decision

The server must decide whether to accept the early data. This decision is made **before** verifying the PSK binder (in practice, the server processes early data on receipt while performing binder verification in the background). The server can:

1. **Accept the early data** — process it as if it were normal 1-RTT application data.
2. **Reject the early data** — either by not responding to the early data at all (the client's data is silently dropped), or by sending an empty `early_data` rejection (though TLS 1.3 does not define an explicit rejection mechanism; the server simply does not process the early data).

The server may accept or reject early data based on:
- Whether the PSK is still valid (has not expired).
- Server policy (e.g., rejecting early data for sensitive operations).
- Whether the server has already processed a prior copy of this data (see below).

### What Happens After 0-RTT?

After the server processes (or ignores) the early data, the handshake completes normally. The client and server continue with the 1-RTT key exchange (ECDHE key agreement and full handshake encryption). The 0-RTT keys are **replaced** by the 1-RTT keys for subsequent application data. The server processes the early data using 0-RTT keys, then switches to 1-RTT keys for any subsequent data sent by the client.

---

## Security Weaknesses

### 1. Replay Attacks — The Fundamental Flaw

**0-RTT data is vulnerable to replay attacks.** This is the single most critical security weakness of 0-RTT, and it is an inherent property of the design, not a bug.

**Why replay is possible:** The server must decide whether to accept early data **before** completing the full handshake. The server processes the early data on receipt, before it has verified the client's identity through the 1-RTT ECDHE exchange. Since the early data is encrypted with keys derived from the PSK alone (without the ECDHE contribution), an attacker who records a valid 0-RTT ClientHello with early data can simply retransmit it to the server. The server, upon receiving the replayed ClientHello, will:

1. Recognize the PSK.
2. Derive the same 0-RTT keys.
3. Decrypt the early data successfully.
4. Process the early data — **exactly as if it were original.**

The server cannot distinguish between the original request and the replayed request because both carry valid 0-RTT encryption under the same PSK.

**Concrete example — a financial transaction replay:**

Suppose a client sends a 0-RTT request to make a bank transfer of $1,000:

```
POST /transfer HTTP/1.1
Host: bank.example.com
Content-Length: 48

{"to": "0xAbC...", "amount": 1000.00}
```

An attacker records this 0-RTT request and replays it 100 times. The bank server processes each replay identically — each one is a valid "transfer $1,000" request. The attacker has effectively drained the account of $100,000 with minimal effort.

**Why the server cannot prevent replays:** In a standard 1-RTT handshake, the ECDHE exchange contributes entropy that is unique to each connection. The attacker cannot reproduce the server's ECDHE response. But 0-RTT data is encrypted with keys derived from the PSK alone, **before** the ECDHE contribution is known to the server. The replay attack exploits the fact that the 0-RTT keys are deterministic given the PSK — there is no per-session randomness from the ECDHE exchange that the attacker cannot reproduce.

**Mitigation (in the application protocol):** The TLS specification itself does not prevent replays. Mitigation is the responsibility of the application protocol:

- **Idempotency:** Design the application so that replaying a request has no additional effect. For example, using unique transaction IDs, or making operations idempotent (e.g., `GET /resource` is naturally idempotent; `DELETE /resource` may be idempotent; `POST /transfer` is not).
- **Application-level anti-replay tokens:** Include a nonce, timestamp, or monotonically increasing counter in each 0-RTT request. The server maintains a cache of recent nonces or checks timestamps.
- **Restrict 0-RTT to safe operations:** Only use 0-RTT for reads (GET requests), not for writes (POST, PUT, DELETE).

This is why the TLS 1.3 specification explicitly states:

> Applications MUST NOT send 0-RTT data that could be replayed. Applications that wish to support 0-RTT MUST ensure that the data is idempotent, or that the replay is not harmful.

### 2. Lower Confidentiality for Early Data

Because 0-RTT data is encrypted with keys derived from the PSK alone (not incorporating the ECDHE shared secret), it does not benefit from the forward secrecy provided by the 1-RTT keys. If the PSK is compromised (e.g., the server's ticket-encryption key is leaked), an attacker can decrypt all past 0-RTT data sent under that PSK.

In contrast, 1-RTT data is encrypted with keys that incorporate the ECDHE shared secret, providing perfect forward secrecy. The 0-RTT keys have no such protection:

```
0-RTT keys: derived from early_secret = HKDF-Extract(PSK, 0)
  └─ No ECDHE contribution → no forward secrecy

1-RTT keys: derived from handshake_secret = HKDF-Extract(
    derived, ECDHE_shared_secret)
  └─ Includes ECDHE → forward secrecy
```

### 3. Information Leakage to the Server

The server processes 0-RTT data before completing the handshake, meaning it acts on the client's request without having fully verified the client's identity. Even though the PSK binder proves the client knows the PSK, the server is processing data from a connection that is not yet fully authenticated through the full handshake.

This means:

- The server may perform expensive operations (database queries, email sending, payment processing) on data that will later be rejected if the handshake fails.
- The server has no way to verify the full client identity at the time it processes the early data.

### 4. Server-Side Resource Exhaustion

An attacker can exploit 0-RTT's "process first, verify later" nature to mount denial-of-service attacks:

- The attacker sends大量 0-RTT requests with valid PSK binders (obtained through previous handshakes or brute force) to trigger expensive server-side processing.
- The server processes the 0-RTT data before deciding whether to accept or reject it, potentially wasting resources.
- This is amplified if the early data triggers costly operations (e.g., database queries, third-party API calls).

### 5. Limited PSK Validity Window

0-RTT is only available when the client and server share a valid PSK. PSKs have limited lifetimes (controlled by `ticket_lifetime`), and only the **most recent** PSK can be used for 0-RTT. This means 0-RTT is only available for returning clients who have recently connected and stored a valid PSK ticket. New clients cannot use 0-RTT at all.

Furthermore, if the client has been offline for longer than the PSK lifetime, or if the server has rotated its ticket-encryption key, the stored PSK becomes invalid and 0-RTT is unavailable.

### 6. Mitigating the Replay Problem Is Fragile

Application-level replay mitigation (unique IDs, timestamps) adds complexity and can have its own weaknesses:

- **Timestamp-based** mitigation requires server and client clocks to be synchronized, and can be exploited if clock skews are large.
- **Nonce-based** mitigation requires the server to maintain state (a cache of seen nonces), which creates a DoS vector (the attacker can fill the cache with random nonces, preventing legitimate 0-RTT from succeeding).
- **Idempotency** is not always possible or practical — many web operations (form submissions, purchases, transfers) are inherently non-idempotent.

---

## Summary

| Aspect | Description |
|---|---|
| **What** | Client sends application data in ClientHello, before server responds |
| **How** | PSK from previous session → derive 0-RTT keys → encrypt early data in ClientHello |
| **Benefits** | Eliminates handshake latency for returning clients; sub-RTT data delivery |
| **Primary weakness** | **Replay attacks** — early data can be replayed because 0-RTT keys lack per-session ECDHE entropy |
| **Secondary weaknesses** | No forward secrecy for early data; server processes data before full authentication; DoS risk |
| **Mitigation** | Application must ensure idempotency; only use 0-RTT for safe/read-only operations; application-level anti-replay tokens |

---

## Final Assessment

0-RTT is a valuable performance feature for returning clients, eliminating the TLS handshake latency that was one of the primary advantages of TLS 1.3 over TLS 1.2. However, its security weakness — vulnerability to replay attacks — is fundamental and inherent to the protocol design. It cannot be fixed without sacrificing the 0-RTT property itself, because the only way to prevent replay is to bind the early data to the per-session ECDHE exchange, which is not known to the server until after the early data has been sent.

The practical upshot is clear: **0-RTT should only be used for idempotent, non-sensitive, read-only operations.** Writing applications that rely on 0-RTT for critical writes without robust anti-replay mechanisms is a serious security mistake. The TLS 1.3 specification places the burden of 0-RTT safety squarely on the application protocol designer, recognizing that no protocol-level mechanism can prevent replays without defeating the purpose of 0-RTT itself.
