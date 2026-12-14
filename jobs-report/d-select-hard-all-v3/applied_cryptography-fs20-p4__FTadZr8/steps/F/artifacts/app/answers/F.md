# Problem 5, Question F — The 0-RTT Feature of TLS 1.3

## 1. Overview

0-RTT (Zero Round-Trip Time) is a feature of TLS 1.3 (RFC 8446, Section 4.2.10) that allows a client to send **application data in the very first message** of a handshake — the `ClientHello` — without waiting for any response from the server. This eliminates the round-trip latency between the client and server for resuming connections, enabling the client to begin transmitting encrypted application data immediately upon initiating the handshake.

0-RTT is only available when the client and server have a **pre-shared key (PSK)** established from a prior full (1-RTT) handshake. It is fundamentally a connection resumption mechanism, not a method for establishing new sessions.

---

## 2. How 0-RTT Operates

### 2.1 Prerequisites: The PSK from a Previous Handshake

For 0-RTT to be available, the client must have previously completed a full TLS 1.3 handshake with the same server. During that prior handshake, both parties derived a **resumption master secret** and a corresponding **PSK** (also known as the `resumption_master_secret` and derived key material). This PSK is communicated to the client via a **session ticket** (Section 4.6.1 of RFC 8446), which the client stores and presents in subsequent connections.

The session ticket is an opaque, encrypted blob produced by the server that contains the PSK, the timestamp, the cipher suite, and other parameters — all encrypted under a server-side key that only the server can decrypt.

### 2.2 The 0-RTT Handshake Flow

```
Client                                                Server
 |  ── ClientHello (with PSK, key_share, 0-RTT data) ──>  |
 |  <── ServerHello ───────────────────────────────────  |
 |  <── EncryptedExtensions, Certificate, ...             |
 |  <── Finished ──────────────────────────────────────  |
 |  (0-RTT data sent in first ClientHello,               |
 |   before any server response)                          |
 |                                                     |
 |  =========== Application data (1-RTT exchange) ======|
```

The key steps are:

1. **ClientHello with PSK**: The client includes a `psk_key_exchange_modes` extension indicating its PSK, along with its key exchange parameters (`key_share` extension) and the application data it wishes to send in 0-RTT.

2. **Server accepts or rejects 0-RTT**: The server may accept or reject the 0-RTT data. If it accepts, it indicates this by including the PSK index in the `pre_shared_key` extension of its own `ServerHello`. If it rejects 0-RTT, it simply omits the PSK index.

3. **Server may reorder the 0-RTT data**: The server **is not required to process 0-RTT data before verifying the handshake integrity**. The server may choose to validate the transcript and authentication (the `Finished` message) first, and only then process the 0-RTT application data. If the handshake later fails verification, the 0-RTT data must be **discarded**.

4. **Early data processing**: If the server processes 0-RTT data immediately, it is said to be "early data." The server must treat this data differently from normal post-handshake data in terms of protocol state, but the application semantics depend on the server's implementation.

### 2.3 The PSK Key Exchange Mode

A critical detail of 0-RTT is how the PSK is used in the key exchange. TLS 1.3 supports two PSK modes:

- **PSK-only mode**: The PSK is used directly in the key derivation without an additional (EC)DHE exchange. This provides no forward secrecy and is not used in practice.
- **PSK with (EC)DHE (PSK_DHE)**: The client and server perform their usual (EC)DHE exchange, and the PSK is incorporated into the key schedule as an additional input to the HKDF key derivation. This mode provides forward secrecy (the (EC)DHE exchange is ephemeral) and is the only mode used for 0-RTT in practice.

In PSK_DHE mode, the PSK contributes to the `early_secret` derivation step of the key schedule:

$$\text{early\_secret} = \text{HKDF-Extract}(\text{salt}=\text{PSK}, \text{ikm}=\text{0x00})$$

$$\text{early\_secret\_derivation} = \text{HKDF-Expand-Label}(\text{early\_secret}, \text{"derived"}, \text{Hash}( ""), \text{len}=32)$$

$$\text{res\_context} = \text{Hash}( "")$$

The `early_secret` is then used to derive the `early_traffic_secret`, which encrypts the 0-RTT application data:

$$\text{early\_traffic\_secret} = \text{HKDF-Expand-Label}(\text{early\_secret}, \text{"e ap"}, \text{handshake\_transcript\_hash}, \text{len}=32)$$

This means the 0-RTT data is encrypted with keys derived in part from the PSK but **not** from the new (EC)DHE shared secret (which is not yet established when the server receives the `ClientHello`). This is a fundamental aspect of the 0-RTT threat model.

### 2.4 Server-Side State

On the server side, the `ServerHello` indicates whether 0-RTT data is accepted. The server must maintain state indicating:

- Whether it accepted the client's PSK.
- Whether it accepted 0-RTT data.
- The 0-RTT data itself, pending verification of the handshake.

If the server does not accept the PSK (e.g., the ticket has expired), the connection proceeds as a normal 1-RTT full handshake without 0-RTT data, and the server may either discard the 0-RTT data silently or signal an error depending on its policy.

---

## 3. Benefits of 0-RTT

### 3.1 Latency Reduction for Resumed Connections

The most significant benefit of 0-RTT is the elimination of the **first round-trip** for resumed connections. Consider a client making a sequence of HTTP requests to the same server. Without 0-RTT, even with PSK resumption, each resumed connection requires one round-trip (the 1-RTT handshake) before any application data can be sent. With 0-RTT, the client sends application data in the first `ClientHello` message:

```
Round 1: Client sends ClientHello + 0-RTT application data ──> Server
```

This reduces the latency for resumed connections from **1-RTT to 0-RTT** for the initial request. For web browsing scenarios, this means the initial HTTP request (e.g., GET /) can be sent and processed without waiting for the TLS handshake, potentially reducing page load times, especially on high-latency networks.

### 3.2 Improved Performance for Short-Lived Connections

TLS resumption overhead (both in latency and in computational cost of the full handshake) is amortized over the duration of the connection. For short-lived connections (common in HTTP/2 and HTTP/3), the handshake overhead can constitute a significant fraction of the total request time. 0-RTT effectively eliminates the handshake latency for resumed short-lived connections, which is valuable for:

- **Mobile networks** with high round-trip latency (e.g., 4G/5G connections with 50–150 ms RTT).
- **Geographically distributed clients** connecting to far-flung servers (e.g., cross-continental connections).
- **High-frequency API calls** where many short-lived connections are opened.

### 3.3 Compatibility with HTTP/2 and HTTP/3

HTTP/2 and HTTP/3 benefit significantly from reduced connection establishment latency because they multiplex many streams over a single connection. While HTTP/3 (over QUIC) already has built-in connection coalescing and 0-RTT-like semantics through its initial key exchange, TLS 1.3 0-RTT provides a complementary mechanism for HTTP/2 over TLS (H2) where persistent connections may be broken and re-established frequently.

---

## 4. Security Weaknesses of 0-RTT

The security weaknesses of 0-RTT are substantial and are the primary reason it is considered an **opt-in, carefully-scoped feature** rather than a default behavior. The core vulnerability is the **replay attack** (RFC 8446, Section 4.2.10; RFC 9001, Section 4.2.10).

### 4.1 Replay Attacks: The Fundamental Weakness

#### 4.1.1 Why Replay Is Possible

0-RTT data is encrypted using the **early traffic secret**, which is derived from the PSK — a key that is **long-lived** and shared between the client and server. Crucially:

- The 0-RTT data is encrypted with keys derived from the PSK alone (combined with the hash of `ClientHello`), **not** from the new (EC)DHE shared secret that establishes forward secrecy.
- The server cannot distinguish between a **legitimate** 0-RTT `ClientHello` (sent in a new session) and a **replayed** 0-RTT `ClientHello` (copied from a previously captured session) **until after** the `Finished` message is received and verified.
- As noted in Section 2.2, the server may choose to process 0-RTT data **before** verifying the handshake, meaning the malicious request can be processed and its effects take place before the replay is detected.

This asymmetry is the root cause of the replay vulnerability: the server is essentially being asked to perform an action based on data whose authenticity cannot be fully verified until after the action might have already been taken.

#### 4.1.2 Formal Description of the Replay Attack

An active attacker who can observe network traffic (a man-in-the-middle) can:

1. **Capture** a valid 0-RTT `ClientHello` containing application data (e.g., an HTTP `POST /transfer` request).
2. **Replay** this exact `ClientHello` (with its 0-RTT data) at a later time, either immediately or after some delay.
3. The server, processing the 0-RTT data (possibly before verifying the handshake), **executes the captured request** as if it were new.
4. The attacker may or may not be detected later (when the server verifies the `Finished` message and the transcript includes the replayed data), but the damage — the transferred funds, the deleted record, the submitted form — may already be done.

The replay can occur even if the attacker cannot decrypt the 0-RTT data, because the attacker does not need to know the contents; they only need to **copy and retransmit** the ciphertext.

#### 4.1.3 Limitations of (EC)DHE Forward Secrecy

One might expect that using PSK_DHE mode (with (EC)DHE) would prevent replay. However, this is **not sufficient** because:

- The 0-RTT data is encrypted with the `early_traffic_secret`, derived from the PSK, **before** the (EC)DHE shared secret is established.
- The new (EC)DHE exchange happens in parallel with the 0-RTT data, and its output is not available to the server until after it receives the client's `Finished` message.
- Therefore, the 0-RTT data is protected by the **long-lived PSK**, not by the ephemeral (EC)DHE key. An attacker with the ability to record and replay network packets can replay the 0-RTT data regardless of forward secrecy.

Forward secrecy protects **past session keys** from future private key compromise, but it does not protect **0-RTT data** from being captured and replayed on a different connection using a different (EC)DHE key.

### 4.2 Scope of Vulnerable Data: Idempotence Is Critical

The replay attack is most dangerous for **non-idempotent** operations. The RFC acknowledges that the impact depends on the nature of the application data:

| Operation Type | Example | Replay Impact |
|---|---|---|
| **Idempotent** | `GET /resource`, `PUT /resource (create or update)` | Low — repeating the request has the same effect as executing it once |
| **Safe** | `GET /resource` | Negligible — only reads state, no side effects |
| **Non-idempotent** | `POST /transfer`, `DELETE /resource`, `POST /submit` | **High** — repeating the request can cause duplicate transfers, double submissions, or data corruption |

The RFC explicitly recommends (RFC 8446, Section 4.2.10):

> *"Servers **MUST NOT** take any irreversible actions on 0-RTT data until they have verified that the connection is not a replay."*

However, "verifying" the connection requires waiting for the `Finished` message, which contradicts the goal of 0-RTT (processing data before the server responds). Therefore, the practical guidance is:

- **0-RTT should only be used for idempotent or safe operations** (e.g., reading resources, not modifying them).
- Servers should implement application-level mechanisms (e.g., transaction IDs, nonces, or idempotency keys) to detect and reject duplicate requests at the application layer.

### 4.3 Practical Replay Mitigations (and Their Limits)

#### 4.3.1 Server-Side Replay Detection

Servers can attempt to detect replays by:

- **Maintaining a record of used PSKs/session tickets**: If the same PSK is used in a new connection, the server can check whether the 0-RTT data was previously processed. However, this requires stateful storage and does not scale well.
- **Short ticket lifetime**: Reducing the validity period of session tickets limits the window during which replay is possible.
- **Server-side state**: If the server records the first `ClientHello` of each session and compares incoming 0-RTT data against it, it can detect replays within the same session. But an attacker can replay across different sessions.

None of these mechanisms are foolproof. They all require the server to maintain state, and they do not prevent **cross-session replays** where the attacker replays the 0-RTT data in a completely new session.

#### 4.3.2 Application-Layer Mitigations

Applications can mitigate replay by:

- **Using idempotent request methods**: Designing APIs so that repeated requests have the same effect (e.g., using idempotency tokens in HTTP headers).
- **Including nonces or timestamps**: Including a unique value in the request that the server can check for uniqueness. However, if the attacker replays the request before the server updates its record, the replay will succeed.
- **Server-side authorization**: Requiring a fresh OAuth token or similar short-lived credential that cannot be replayed.

These are effective only when the application designer explicitly accounts for the replay threat and implements appropriate protections.

### 4.4 Other Security Considerations

#### 4.4.1 Lack of Forward Secrecy for 0-RTT Data

Because 0-RTT data is encrypted with keys derived from the long-lived PSK, it does **not** benefit from perfect forward secrecy. If the PSK is compromised (e.g., through server breach), an attacker who has recorded 0-RTT data from previous sessions can decrypt it. This is a fundamental trade-off: 0-RTT sacrifices forward secrecy for the latency benefit.

#### 4.4.2 Man-in-the-Middle Replay

An active attacker performing a man-in-the-middle attack can:

- **Capture** 0-RTT data from an existing connection.
- **Inject** a replay of that data into a new connection (by intercepting the handshake and replacing the client's `ClientHello`).
- The attacker does **not** need to break any encryption to accomplish this; they simply forward (or suppress) the actual client's `ClientHello` and substitute the captured one.

This is a stronger attack model than passive eavesdropping, and the TLS 1.3 protocol provides **no cryptographic protection** against it for 0-RTT data.

#### 4.4.3 QUIC 0-RTT Differences

It is worth noting that QUIC (RFC 9001), which provides its own transport-layer encryption over UDP, handles 0-RTT differently. In QUIC, the 0-RTT data is encrypted with a key derived from the PSK in a similar fashion, and QUIC also suffers from replay vulnerability. QUIC mitigates this by requiring servers to rate-limit or reject 0-RTT data after a certain threshold and by encouraging applications to use idempotent methods. The fundamental replay vulnerability, however, remains the same because the PSK is long-lived.

---

## 5. Summary

| Aspect | Description |
|---|---|
| **What it is** | TLS 1.3 feature allowing application data in the first `ClientHello` of a PSK-resumed connection. |
| **Requirement** | A previously established PSK from a full 1-RTT handshake, communicated via session ticket. |
| **Key exchange** | PSK with (EC)DHE (PSK_DHE); data encrypted with `early_traffic_secret` derived from PSK. |
| **Latency benefit** | Reduces resumed connection handshake from 1-RTT to 0-RTT for initial data transmission. |
| **Primary security weakness** | **Replay attacks**: captured 0-RTT data can be retransmitted on a new session, and the server may process it before detecting the replay. |
| **Secondary weaknesses** | No forward secrecy for 0-RTT data; no cryptographic protection against MITM replay; requires careful application design. |
| **Recommended usage** | Only for idempotent or safe operations (e.g., `GET` requests); not for non-idempotent operations (e.g., `POST`, `DELETE`). |
| **RFC guidance** | RFC 8446 explicitly recommends server-side rate limiting and application-layer idempotency for 0-RTT data. |

0-RTT is a **valuable performance optimization** for connection resumption, particularly for web browsing on high-latency networks. However, its **fundamental security weakness — replay vulnerability — means it must be used with caution**. It should only be used for idempotent operations, and servers should implement application-level safeguards against replay. The TLS 1.3 designers deliberately made 0-RTT opt-in (the client must request it, the server must accept it, and the application must handle the replay risk) rather than enabling it by default, reflecting the protocol's principle of prioritizing security over performance when trade-offs are necessary.

---

## References

- Rescorla, E., "The Transport Layer Security (TLS) Protocol Version 1.3," RFC 8446, August 2018. (Sections 4.2.10, 4.6.1)
- Nir, T., Sheffer, Y., & Saint-Andre, P., "Datagram TLS Version 1.3," RFC 9001, December 2020. (Section 4.2.10)
- Hamburg, E., "The Transport Layer Security (TLS) Extended Master Secret Extension," RFC 7627, September 2015.
- The QUIC Transport Protocol, RFC 9000, IETF, June 2021.