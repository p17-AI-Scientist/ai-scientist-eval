# Question F: TLS 1.3 0-RTT (Early Data)

## 1. Overview

**0-RTT (Zero Round Trip Time)** is a feature introduced in TLS 1.3 (RFC 8446, Section 4.2.10) that allows a client to send application data in the very first message of a resumed connection — before any round-trip handshake messages have been exchanged. This feature is also known as **"early data"** because the data is sent before the server has fully verified and accepted the connection.

To understand 0-RTT, one must first understand how TLS 1.3 handles connection resumption.

---

## 2. Operation of 0-RTT

### 2.1 Prerequisites: Session Resumption via PSK

Before 0-RTT can be used, the client and server must have established a previous connection that provided a **Pre-Shared Key (PSK)**. There are two ways to obtain a PSK in TLS 1.3:

#### (a) Implicit PSK (from previous handshake)

During any successful TLS 1.3 handshake (1-RTT, 0-RTT, or full), both parties derive a PSK from the previous session's traffic secrets:

```
resumption_master_secret = HKDF-Extract(PSK, "resumption" || ns)
new_psk = HKDF-Expand-Label(resumption_master_secret, "resumption", ..., KeyLen)
```

This PSK is valid for a limited period (typically several hours to days, controlled by the server). The PSK is never transmitted on the wire; both parties retain it independently.

#### (b) External PSK (RFC 9001)

Parties may also obtain a PSK through an out-of-band mechanism (e.g., configuration, DNS, or a previous protocol exchange), independent of any TLS handshake.

### 2.2 The 0-RTT Handshake Flow

When a client has a valid PSK and wishes to use 0-RTT, the handshake proceeds as follows:

```
Client                              Server
  |--- ClientHello + PSK identity ---|
  |     + early_data extension ------|
  |     + Application Data (0-RTT) --|
  |                                 |-- Check PSK validity
  |                                 |-- Verify 0-RTT replay protection (if any)
  |                                 |-- Decide: accept or reject early data
  |     <----- ServerHello + -------|
  |       Certificate + Finished ---|
  |                                 |
  |--- (server processes 0-RTT data)|
  |--- Application Data ──────────► |
```

**Step-by-step:**

1. **ClientHello with PSK and early_data:**
   The client sends a `ClientHello` message that includes:
   - A `psk_identities` extension listing the PSK identity (a cookie or opaque string that identifies the PSK).
   - A `pre_shared_key` extension carrying the PSK binder, which is a cryptographic proof that the client knows the PSK:
     ```
     psk_binder = HMAC-SHA256(key=0, msg=H(ClientHello))
     ```
     More precisely, the binder is computed as:
     ```
     binder_key = HKDF-Expand-Label(resumption_master_secret, "res binder", "", 32)
     psk_binder = HMAC-SHA256(key=binder_key, msg=Hash(ClientHello))
     ```
   - An `early_data` extension indicating the client wishes to send 0-RTT data, including the maximum amount of data (in bytes) it intends to send.
   - The **application data itself** (the 0-RTT payload), encrypted with the **0-RTT traffic keys** derived from the PSK.

2. **Server-side processing:**
   Upon receiving the `ClientHello`:
   - The server verifies the PSK identity exists and is still valid.
   - The server recomputes the `psk_binder` and compares it to the value sent by the client. If they match, the client is proven to know the correct PSK.
   - The server **derives 0-RTT traffic keys** from the PSK:
     ```
     early_traffic_secret = HKDF-Expand-Label(resumption_master_secret, "e traffic", Hash(HelloRequest), 32)
     early_write_key = HKDF-Expand-Label(early_traffic_secret, "c early traffic", ..., KeyLen)
     early_write_iv = HKDF-Expand-Label(early_traffic_secret, "c early traffic iv", ..., IVLen)
     ```
   - The server decrypts and authenticates the early data using these keys.
   - The server **decides whether to accept or reject the early data**. This decision is independent of the PSK verification — a server may reject early data for policy reasons (e.g., "we do not accept 0-RTT for this endpoint").

3. **Server's response:**
   The server sends a `ServerHello` (with its own PSK binding), followed by `Certificate`, `Finished`, and optionally application data.

4. **Early data acceptance or rejection:**
   - If the server **accepts** early data, it processes the decrypted payload immediately and includes the `early_data` extension in its `ServerHello` to signal acceptance.
   - If the server **rejects** early data, it includes the `early_data` extension with a value of zero (or sends an `early_data` alert), indicating that the 0-RTT data will not be processed. The server still completes the handshake and sends a new `Finished` message with its own keys.

5. **Client's action:**
   - If the client sees `early_data` accepted, it knows the server processed its 0-RTT data.
   - If the client sees `early_data` rejected (or if the server's `Finished` does not confirm acceptance), the client must **retransmit the application data** in a subsequent message (consuming an additional 0.5 RTT).

### 2.3 Key Derivation for 0-RTT

The TLS 1.3 key schedule has distinct keys for different phases. For a 0-RTT session:

```
session_secret = HKDF-Expand-Label(master_secret, "derived", "", HashLen)
resumption_master_secret = HKDF-Expand-Label(session_secret, "resumption", psk_binders, HashLen)

early_traffic_secret = HKDF-Expand-Label(resumption_master_secret, "e traffic", Hash(HelloRequest), HashLen)
  ↓
early_write_key (client → server, for 0-RTT data)
early_write_iv

handshake_secret = HKDF-Extract(Salt=PSK, IKM=derived_secret)
  ↓
client_handshake_traffic_secret, server_handshake_traffic_secret
  ↓
client_handshake_key/iv, server_handshake_key/iv

early_finished_key = HKDF-Expand-Label(server_handshake_traffic_secret, "c finished", "", HashLen)
early_finished = HMAC-SHA256(key=early_finished_key, msg=empty)  // sent as server's Finished

application_traffic_secret_n = HKDF-Expand-Label(handshake_secret, "derived", "", HashLen)
  ↓
client_application_traffic_secret, server_application_traffic_secret
  ↓
client_application_key/iv, server_application_key/iv
```

**Key separation is critical:** The 0-RTT keys are distinct from the post-handshake application keys. This separation ensures that:
- 0-RTT data cannot be confused with subsequent application data at the cryptographic level.
- If 0-RTT data is later determined to have been replayed, only the 0-RTT traffic is affected, not the session's ongoing keys.

### 2.4 When 0-RTT Is Not Available

0-RTT cannot be used in the following situations:
- The client has no valid PSK from a previous session.
- The server does not support PSK resumption.
- The server rejects early data (for policy reasons, such as this endpoint not accepting 0-RTT).
- The PSK has expired.

In these cases, the connection falls back to the standard 1-RTT TLS 1.3 handshake.

---

## 3. Benefits of 0-RTT

### 3.1 Latency Reduction

The primary benefit of 0-RTT is **dramatically reduced connection establishment latency**:

| Scenario | TLS 1.2 | TLS 1.3 (1-RTT) | TLS 1.3 (0-RTT) |
|----------|---------|-----------------|-----------------|
| First connection | 2 RTT | 1 RTT | 1 RTT |
| Resumed connection | 1 RTT | 1 RTT | **0 RTT** |

For a connection with a 100 ms round-trip time:
- TLS 1.3 1-RTT adds ~50 ms of handshake latency for a resumed connection.
- TLS 1.3 0-RTT adds **~0 ms** of handshake latency for a resumed connection.

This is particularly valuable for:
- **Web applications** — Each HTTP request over a new TLS connection benefits from reduced latency.
- **Mobile devices** — On high-latency cellular networks (3G/4G), 0-RTT can reduce page load times significantly.
- **IoT and constrained devices** — Devices with limited battery life benefit from faster connection establishment (less time with the radio active).
- **Real-time applications** — Voice, video, and gaming benefit from minimal connection setup delays.

### 3.2 Bandwidth Savings

Because the 0-RTT data is sent alongside the `ClientHello` (a single message), there is no separate key exchange round-trip. This reduces the number of TCP segments and TLS records needed for the handshake, which is especially beneficial on lossy or high-latency links.

### 3.3 Improved User Experience

For web pages that require TLS resumption, 0-RTT enables **instant page rendering** on repeat visits — the browser can send the HTTP request in the very first packet of the connection, before waiting for any server response.

---

## 4. Security Weaknesses of 0-RTT

Despite its performance benefits, 0-RTT has a well-understood and **fundamental security limitation**: **it is vulnerable to replay attacks.**

### 4.1 The Replay Attack

The core problem is that **0-RTT data is encrypted with a key derived from a long-lived PSK, and the same PSK is used across multiple connections.** This means:

1. An adversary who monitors the network can capture a client's 0-RTT `ClientHello` containing encrypted early data.
2. The adversary can **replay** this captured `ClientHello` to the server.
3. The server, possessing the PSK, will **derive the same 0-RTT traffic keys** and **decrypt the replayed data identically**.
4. The server will process the replayed application data as if it were a fresh request from the client.

**Example:** Consider a banking application where a user sends a 0-RTT request to transfer money:

```
HTTP POST /transfer
  {"to": "attacker", "amount": 10000}
```

An eavesdropper on the network captures this encrypted in the 0-RTT data. Later, the attacker replays this exact `ClientHello` to the server. The server decrypts the data using the 0-RTT keys (which it derives from the shared PSK) and **processes the transfer request again**, moving $10,000 to the attacker's account — a second time.

### 4.2 Why Replay Protection Is Inherently Difficult

One might propose simple solutions to prevent replay:

#### (a) Server-Side State to Track Seen 0-RTT Requests

The server could maintain a log of all 0-RTT payloads it has processed and reject duplicates.

**Problem:** The server cannot know in advance what the client will send as 0-RTT data. The server would need to buffer all incoming 0-RTT data for potential replay checking, which is impractical. More fundamentally, a replayed `ClientHello` arrives at any time — the server would need to store every PSK-identified 0-RTT payload ever received, for the entire lifetime of the PSK, for all connections using that PSK. This is not feasible at scale.

#### (b) Token Binding or Sequence Numbers

The client could include a nonce or sequence number with each 0-RTT request.

**Problem:** The server must verify that the nonce has not been seen before. This requires the server to store state for every nonce ever issued to every client. Again, this does not scale well. Furthermore, if the server crashes and loses state, previously-issued nonces could be replayed.

#### (c) Binding 0-RTT to the Server's Hello

The server could include its own nonce in the `ServerHello`, and the client could bind the 0-RTT data to that nonce.

**Problem:** This prevents replay to the same server, but the attacker can replay the captured `ClientHello` to a **different server** that uses the same PSK (if the PSK is shared across servers, as in distributed systems). Even if replaying to the same server, the server cannot guarantee the replayed data is the *first* attempt — a legitimate network retransmission (due to packet loss) would be indistinguishable from a replay.

#### (d) Short-Lived PSKs

Use very short-lived PSKs (e.g., valid for only a few seconds).

**Problem:** This is a practical mitigation — if the PSK expires quickly, the replay window is small. However, the PSK is still valid long enough for a network attacker to capture and replay. For high-security applications, this does not provide sufficient protection.

### 4.3 Formal Security Characterization

RFC 8446 Section 4.2.10 explicitly acknowledges this limitation:

> "An application that uses early data should not rely on the property that a single message can only be delivered once. It should instead use a protocol that is safe to replay, such as idempotent operations (e.g., GET requests)."

The 0-RTT feature provides **confidentiality and integrity of the early data within a single connection**, but **does not provide anti-replay guarantees**.

### 4.4 Mitigations and Best Practices

Given the inherent replay vulnerability, the following mitigations are recommended:

| Mitigation | Description |
|-----------|-------------|
| **Use only for idempotent operations** | Never send sensitive, state-changing data via 0-RTT. 0-RTT is safe for GET requests, data fetches, or other operations that are safe to execute multiple times. |
| **Server-side rejection policy** | Servers should default to rejecting 0-RTT for sensitive endpoints (e.g., POST, PUT, DELETE, login, payment). |
| **Application-layer confirmation** | The application should require explicit user confirmation for sensitive actions (e.g., "Confirm this payment?"), ensuring the user approves each transaction. |
| **Short PSK lifetime** | Limit the validity period of PSKs to reduce the replay window. |
| **Application-layer tokens with server-side validation** | Include a server-issued, one-time-use token in 0-RTT data that the server validates before processing. This effectively moves replay protection to the application layer. |
| **Encrypted Client Hello (ECH)** | While ECH (RFC 9824) does not directly prevent replay, it prevents passive observers from detecting and capturing 0-RTT requests, reducing the attack surface for passive eavesdroppers. |

### 4.5 What 0-RTT Does Provide

It is important to clarify that 0-RTT is **not insecure** — it provides:

- **Confidentiality** — The early data is encrypted; a passive observer cannot read it.
- **Integrity** — The early data is authenticated; an active adversary cannot modify it without detection.
- **Server authentication** — The server proves it knows the PSK by correctly responding.

The **only** vulnerability is **replay**, and this is a design choice, not an oversight. The TLS 1.3 designers explicitly recognized the trade-off and documented it.

---

## 5. Summary

| Aspect | Description |
|--------|-------------|
| **What it is** | Client sends encrypted application data in the first `ClientHello` of a resumed TLS 1.3 connection |
| **Prerequisite** | Client and server share a PSK from a previous handshake |
| **Latency** | 0 RTT for resumed connections (vs. 1 RTT for 1-RTT resumption) |
| **Benefit** | Eliminates handshake latency for repeated connections, improving performance on high-latency links |
| **Security weakness** | **Vulnerable to replay attacks** — captured 0-RTT data can be re-sent and processed by the server |
| **Proper use** | Only for idempotent operations (e.g., GET requests); never for sensitive, state-changing operations |

0-RTT is a powerful performance optimization that trades the security property of non-replayability for zero-latency connection establishment. When used appropriately — with careful application-level safeguards and by restricting early data to idempotent requests — it provides significant benefits without compromising the security of the application.
