# Problem 4F — The 0-RTT Feature of TLS 1.3

## 1. Overview: What Is 0-RTT?

**0-RTT (Zero Round Trip Time Resumption)** is an optional feature of TLS 1.3 (RFC 8446) that allows a client to send application-layer data in the very first message of a connection — alongside the `ClientHello` — without waiting for any response from the server. The data arrives at the server *before* the server has even replied, achieving **zero round trips** of latency overhead.

This feature is only available for **resuming connections**: the client must have previously established a session with the server and retained a **pre-shared key (PSK)** from that earlier session. The PSK is either obtained via external configuration, extracted from a previous `NewSessionTicket` message sent by the server, or derived from a prior handshake.

Without 0-RTT, a TLS 1.3 full handshake takes **1-RTT** (the client sends `ClientHello` with its ECDHE key share, the server responds with `ServerHello` + its certificate + `Finished`, and then the client sends `Finished` + its first application data). With 0-RTT, the client's first application data is piggybacked on the initial `ClientHello`, saving an entire round trip.

---

## 2. Benefits of 0-RTT

### (a) Reduced latency for returning users

For web applications, mobile apps, and API clients that reconnect to the same server frequently (e.g., a mobile app reloading a page, an API client retrying a failed request, a browser reconnection), the 1-RTT handshake adds measurable delay:

- On a high-latency network (e.g., mobile 3G, 150+ ms RTT), eliminating the handshake entirely for resumption can save **~200–300 ms** of connection time.
- On a local network or low-latency connection, the savings are smaller but still meaningful when many short-lived connections are opened (e.g., loading dozens of resources on a single webpage, each requiring its own TCP+TLS connection).

### (b) Improved user experience for latency-sensitive applications

The perceived speed of a web page is directly affected by how quickly HTTP requests can begin. With 0-RTT, the client can begin sending HTTP requests (or any application protocol) in the first round trip of the connection, reducing Time to First Byte (TTFB) and improving the overall page load profile. This is particularly important for:

- **Mobile applications** on congested or high-latency networks.
- **Single-packet applications** such as DNS-over-TLS (DoT) or QUIC, where every round trip matters.
- **Short-lived connections** that close quickly after exchanging a small amount of data, where the handshake overhead is a large fraction of total latency.

### (c) Efficient connection resumption and retry semantics

In the HTTP world, 0-RTT is especially valuable for **idempotent retries**. If a client sends a `GET` request over a 0-RTT connection and the connection fails before a `200 OK` is received, the client can seamlessly retry on a new 0-RTT connection without re-sending the `ClientHello` handshake. The application-level protocol (HTTP) can handle the retry semantics.

### (d) Energy efficiency on mobile devices

Establishing a TLS connection involves CPU-intensive operations (asymmetric cryptography for ECDHE, certificate verification, digital signature computation). With 0-RTT, the client avoids the server-side asymmetric operations and reduces the number of message exchanges, which on mobile devices translates to reduced CPU time, less radio radio-on time, and lower battery consumption.

---

## 3. How 0-RTT Operates

### 3.1 Prerequisites: Establishing a PSK

Before 0-RTT can be used, the client must possess a valid **pre-shared key (PSK)** for the server. In TLS 1.3, PSKs are established through the following mechanism:

1. The client performs a **full handshake** (1-RTT) with the server.
2. At the end of the handshake, the server sends a **NewSessionTicket** message containing:
   - A **ticket** — an opaque, server-encrypted blob that, when decrypted by the server, yields a PSK.
   - A **lifetime** — how long the ticket is valid (in seconds).
   - A **early_data_lifetime** — how long the ticket can be used for 0-RTT (typically ≤ the lifetime).
   - Other parameters (ticket age_add, etc.).
3. The client stores the ticket locally and includes the corresponding **PSK identity** (the ticket identity) in subsequent `ClientHello` messages.

### 3.2 The 0-RTT Handshake Flow

When the client reconnects and wishes to use 0-RTT, the following exchange occurs:

```
Client                                         Server
  |    ClientHello (+ PSK identity,              >
  |     key_share, early_data)
  |    Early Data (application data)              >
  |    Finished                                    >
  |    [More application data]                     >
  |    ServerHello (+ key_share,                  <
  |     encrypted_extensions,
  |     Certificate, CertificateVerify,
  |     Finished)
  |    [More application data]                     <
  |    [More application data]                     >
```

**Step-by-step explanation:**

**Step 1 — ClientHello with PSK and Early Data:**
The client sends a `ClientHello` containing:
- One or more **PSK identities** in the `pre_shared_key` extension, each accompanied by a **binders** field. The binder is a MAC over the `ClientHello` (and all preceding handshake messages) using a key derived from the PSK. This proves to the server that the client actually possesses the PSK without revealing it, and it protects the `ClientHello` from tampering during the PSK selection process.
- A **key_share** extension with the client's ECDHE public value (required even for 0-RTT — the ECDHE exchange provides forward secrecy for the session).
- An **early_data** indication in the `supported_extensions` field, signaling the client's intent to send 0-RTT data.
- The actual **early data** (application-layer data) is sent immediately after the `ClientHello`, before the server's response. This data is encrypted with the 0-RTT keys derived from the PSK.

**Step 2 — Server processes the ClientHello:**
Upon receiving the `ClientHello`, the server:
1. Parses the PSK identities and verifies the binders for each one.
2. Selects a valid PSK from among those offered by the client.
3. Derives the session keys, including the **0-RTT read key** and **0-RTT write key**, from the PSK, the ECDHE shared secret (if a key_share is present), and the handshake transcript hash.
4. Decrypts and verifies any early data using the 0-RTT read key.

The server may then choose to **accept or reject** the early data:

- **If accepted:** The server processes the early data as if it were normal application data. The server may also send an `early_data` extension in `EncryptedExtensions` to indicate acceptance, followed by its normal `ServerHello` + certificate + `Finished` in the next flight.
- **If rejected:** The server sends the `early_data` extension with a maximum length of 0 in `EncryptedExtensions` to signal rejection. The server does **not** process the early data. However, the early data has already been received and decrypted by the server — the server simply chooses not to act on it.

**Step 3 — Server's response:**
The server sends its `ServerHello` (in the same flight as `Certificate`, `CertificateVerify`, and `Finished`), completing the handshake in what is effectively the second round trip of the entire exchange (but the first from the server's perspective).

**Step 4 — Finished and application data:**
The client sends `Finished` (confirming the handshake) and continues sending regular application data.

### 3.3 Key Derivation for 0-RTT

TLS 1.3 derives the 0-RTT keys through the HKDF-based key schedule:

```
PSK = key extracted from the ticket

derived_secret = HKDF-Extract(0, PSK)
resumption_master_secret = HKDF-Expand(derived_secret, base_key, "resumption")
shared_secret = ECDHE_shared_secret
session_secret = HKDF-Extract(resumption_master_secret, shared_secret)

early_secret = HKDF-Extract(session_secret, 0)
0-RTT_write_key = derive_handshake_traffic_secret(early_secret, ...)
```

The early data is encrypted with the **0-RTT write key**, which is derived from the PSK and the ECDHE shared secret. Note that the ECDHE exchange is **still required** in 0-RTT — this is critical because it provides forward secrecy for the 0-RTT session.

### 3.4 How the Server Chooses to Accept or Reject

Whether the server accepts early data is entirely a **server-side policy decision**. The TLS 1.3 protocol does not mandate acceptance. The server considers:

- **The application protocol:** Is the data idempotent? (HTTP `GET` — yes; HTTP `POST` — no.)
- **The PSK:** Is the PSK still valid? Has it been used before?
- **The early_data_length:** Did the client send data? The server may limit the amount of early data it will accept.
- **Security policy:** Does the server's security policy allow early data processing?

For HTTP, the convention is that only **idempotent methods** (`GET`, `HEAD`, `OPTIONS`, `TRACE`) should be accepted for early data, because of the replay vulnerability described below.

---

## 4. Security Weaknesses of 0-RTT

### 4.1 Replay Attack — The Fundamental Flaw

The **primary and most critical security weakness** of 0-RTT is that it provides **no replay protection**.

**The attack:** An active man-in-the-middle (MITM) attacker who can observe the network traffic can:
1. Record the client's `ClientHello` containing early data (e.g., an HTTP `POST` request with credentials).
2. Later, retransmit (replay) the recorded early data on a new connection to the same server.
3. The server, believing the early data is new, processes it as a legitimate request.

**Why TLS 1.3 cannot prevent this:**
- Early data is sent **before** the server's `Finished` message, so the server has not yet sent any data that could be used to bind the early data to a specific session.
- The PSK is a long-term key. If the server uses the PSK to derive 0-RTT keys, any party who knows or intercepts the PSK can derive those keys and decrypt/modify early data.
- The binder in the `ClientHello` only protects the `ClientHello` from modification — it does not protect the early data from replay. The binder is computed over the handshake transcript, but the transcript is not known at the time the server processes early data (it is still being built).
- Even without a MITM, a **passive eavesdropper** who records the connection can replay the early data later.

**Consequences:**
- **Financial fraud:** An attacker who intercepts a 0-RTT HTTP `POST` transferring money to a specific account can replay it, causing the same transfer to be executed again.
- **Credential theft and abuse:** An attacker who intercepts a 0-RTT login request can replay it, causing the server to process the login multiple times (e.g., creating duplicate accounts, triggering rate limits, or confusing audit logs).
- **Duplicate operations:** Any non-idempotent operation (create, update, delete) sent as early data can be replayed, causing unintended side effects.

### 4.2 Limitations of Mitigations

Several mitigations exist, but none fully eliminate the replay risk:

| Mitigation | Description | Limitation |
|-----------|-------------|------------|
| **Accept only idempotent methods** | For HTTP, only accept `GET`, `HEAD`, `OPTIONS`, `TRACE` as early data | Does not prevent replay of idempotent requests (e.g., repeated `GET` requests causing DoS) |
| **Early data lifetime** | Servers limit how long early data is accepted (via `early_data_lifetime`) | Within that window, replay is still possible |
| **Server-side tracking** | Servers can track PSKs and reject early data from already-used PSKs | Does not work across multiple PSKs; adds state management complexity |
| **Application-layer protection** | Applications can include timestamps, nonces, or request IDs | The application must handle replay detection itself, which defeats the purpose of using 0-RTT |

### 4.3 Early Data Is Not Forward-Secret

Although the ECDHE exchange in 0-RTT provides forward secrecy for the **session keys**, the early data is encrypted with keys derived from the PSK. If the PSK is compromised (e.g., through ticket extraction, server breach, or network recording), an attacker can:
1. Derive the 0-RTT write key.
2. Decrypt recorded early data from past sessions.

This means **early data lacks forward secrecy** in the same way that session tickets in TLS 1.2 lacked forward secrecy for resumed sessions.

### 4.4 Information Leakage

Early data is sent in plaintext to the server before the server's certificate is received. An attacker on the network cannot decrypt the early data (because it is encrypted with the PSK-derived key), but:
- The PSK identity (ticket) reveals which session the client is resuming, potentially enabling session tracking.
- The presence of early data in the `ClientHello` signals to observers that the client has previously connected to this server.

### 4.5 Denial of Service via Early Data

A malicious client can send large amounts of early data in its `ClientHello`, forcing the server to process it before the handshake is complete. While TLS 1.3 limits the size of early data (typically to the size of a single `ClientHello`), a server processing even a small amount of early data — such as database lookups, authentication checks, or logging — can be abused for **amplified DoS attacks** where the client's request is much cheaper than the server's processing cost.

---

## 5. Summary

| Aspect | Detail |
|--------|--------|
| **What 0-RTT is** | A TLS 1.3 feature allowing the client to send application data in the first `ClientHello`, saving a full round trip |
| **Benefits** | Reduced latency (saves ~1 RTT), improved UX for returning users, efficient retries, lower mobile energy consumption |
| **Operation** | Client stores a session ticket/PSK from a prior handshake; includes PSK identity + ECDHE key share + early data in `ClientHello`; server decrypts early data and may accept or reject it; ECDHE exchange still occurs for forward secrecy |
| **Key mechanism** | HKDF-based key derivation from PSK + ECDHE shared secret produces 0-RTT write/read keys; early data encrypted with 0-RTT write key |
| **Security weakness** | **Replay attacks** — an active or passive attacker can record and retransmit early data, causing the server to process duplicate requests; no built-in TLS-level replay protection exists |
| **Mitigations** | Accept only idempotent application methods; limit early data lifetime; server-side PSK tracking; application-level replay detection |

## 6. Practical Guidance

The TLS 1.3 specification (RFC 8446, Section 4.2.10) is explicit:

> *"Early data offers no security guarantees to applications and SHOULD NOT be relied upon by applications."*

The recommended practice is:
1. **Never send sensitive or non-idempotent data as early data.**
2. If 0-RTT is enabled, configure the server to **reject early data for any HTTP method other than idempotent ones** (`GET`, `HEAD`, `OPTIONS`, `TRACE`).
3. If replay protection is required, use **application-layer mechanisms** (e.g., request IDs, server-provided tokens) rather than relying on the TLS layer.
4. Consider **disabling 0-RTT entirely** if the threat model includes active network attackers and the application does not consist solely of idempotent requests.
