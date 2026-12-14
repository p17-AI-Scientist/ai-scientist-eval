# Question F – 0‑RTT in TLS 1.3

**TL;DR** – TLS 1.3 allows a client that has previously completed a full handshake with a server to send *application data* in the very first flight of a resumed connection.  This is called **0‑RTT (zero‑round‑trip) data**.  It reduces latency but sacrifices replay protection and forward secrecy for the early data.

---

## 1. Why 0‑RTT was introduced (benefits)

| Benefit | Explanation |
|--------|-------------|
| **Reduced latency** | In a normal TLS 1.3 full handshake the client must wait for the server's `ServerHello` and the subsequent `EncryptedExtensions` before it can derive the traffic keys.  Only after the `Finished` messages are exchanged can application data be encrypted.  With 0‑RTT the client can start sending data **immediately** after its first `ClientHello`, i.e. it does not wait for any round‑trip from the server.  This is especially valuable for short‑lived connections (e.g., HTTP GET on a CDN, API calls from mobile devices) where the handshake latency would dominate the total response time.
| **Better use of network bandwidth** | The first flight already contains the bulk of the cryptographic handshake messages; adding early application data does not increase the number of packets transmitted.
| **Compatibility with existing TLS 1.3 resumption mechanisms** | 0‑RTT re‑uses the session ticket (or PSK) that the server issued during a previous full handshake.  No extra protocol extensions are required; the client simply includes the PSK in the `ClientHello`.

---

## 2. How 0‑RTT works (operation)

1. **Initial full handshake**
   * The client performs a normal TLS 1.3 handshake with the server.
   * After the handshake the server sends a **NewSessionTicket** (or the client receives a pre‑shared‑key via an external mechanism).  The ticket contains:
     * the **PSK** (a secret derived from the handshake secret),
     * the **cipher suite** that will be used for the resumed connection,
     * the **ticket lifetime**, and
     * optional **early data** policy (whether the server will accept 0‑RTT data from this client).
   * The client stores the ticket locally.

2. **Resumed connection with 0‑RTT**
   * The client sends a `ClientHello` that includes the `pre_shared_key` extension and the `early_data` extension.  The `pre_shared_key` extension carries the identifier of the stored ticket and the PSK value (encrypted inside the ticket).  The `early_data` extension signals the amount of early data the client intends to send.
   * **Immediately after the `ClientHello`** the client may start encrypting application data with the **early data traffic keys** that are derived from the PSK (using the same `HKDF‑Expand‑Label` constructions as in the full handshake, but using the *early secret* instead of the handshake secret).
   * The server receives the `ClientHello`.
     * If the ticket is still valid **and** the server chooses to accept early data, it derives the same early traffic keys, decrypts the early data, and processes it **before** sending its own `ServerHello`.
     * If the server refuses early data (e.g., ticket expired, policy disallows, or replay‑detection indicates risk), it simply ignores the early data and proceeds with a normal full handshake.
   * After the server’s `ServerHello`, the handshake continues as in a normal TLS 1.3 connection (EncryptedExtensions, Certificate, Finished, …).  At this point the **handshake traffic keys** are derived and any subsequent application data is encrypted with those keys, which provide forward secrecy.

3. **Key hierarchy (simplified)**
   * **Early secret** → `derived` → **Handshake secret** → `derived` → **Master secret**
   * Early data keys are derived from the *early secret*; handshake keys are derived later from the handshake secret, which in turn is derived from an (EC)DHE exchange that provides forward secrecy for post‑handshake traffic.

---

## 3. Security weaknesses of 0‑RTT

| Weakness | Why it matters | Mitigations / considerations |
|----------|----------------|-----------------------------|
| **Replay attacks** | Early data is encrypted with keys that are **static for the lifetime of the PSK**.  An attacker who records a 0‑RTT packet can replay it to the server later, and the server will accept it as a fresh request because the MAC/tag verifies correctly.  This can lead to duplicate transactions (e.g., double‑charging, replayed commands). | *Application‑level protection*: include a nonce or timestamp inside the early payload and have the server reject duplicates.  *Server policy*: only allow 0‑RTT for idempotent operations (GET, HEAD) or for requests that are safe to repeat.  *Ticket binding*: bind the ticket to client IP address or other context (not required by the spec but possible in deployments).
| **Lack of forward secrecy for early data** | The early traffic keys are derived directly from the PSK, which in turn is derived from the previous handshake secret.  If a server’s long‑term private key is later compromised, an attacker who also obtains the PSK (e.g., by compromising server storage) can decrypt the captured early data. | The risk is limited to the lifetime of the PSK.  Short ticket lifetimes and frequent rotation of PSKs reduce exposure.  Use of strong post‑quantum or 256‑bit security levels for the PSK also helps.
| **Reduced confidentiality guarantees** | Because early data is not protected by the (EC)DHE‑derived handshake secret, it does not benefit from the forward‑secret property that TLS 1.3 normally provides for all later traffic. | Same mitigations as for forward secrecy; treat early data as *less protected* and avoid transmitting highly sensitive information in 0‑RTT.
| **Server‑side state exhaustion / DoS** | Accepting 0‑RTT forces the server to allocate resources (e.g., early‑data buffers) before it knows whether the client will complete the handshake successfully.  An attacker could flood the server with bogus 0‑RTT `ClientHello`s containing large early data payloads, consuming memory and CPU. | *Rate limiting* of 0‑RTT attempts, *maximum early data size* enforced via the `early_data` extension, and discarding early data when the server is under load.
| **Compatibility and downgrade** | Early data is only allowed for resumption using TLS 1.3 tickets.  A malicious middlebox that forces a downgrade to TLS 1.2 would prevent 0‑RTT, but could also downgrade security. | TLS 1.3 includes explicit **downgrade protection** (random values in `ServerHello`) to detect version‑downgrade attempts.

---

## 4. When to use (or not use) 0‑RTT

| Use case | Recommendation |
|----------|----------------|
| **Idempotent HTTP methods** (`GET`, `HEAD`) | Safe to enable 0‑RTT; replay does not change state.
| **POST / payment / state‑changing requests** | Generally **disable** 0‑RTT, or embed a server‑generated nonce that must be unique.
| **Large file uploads** | Avoid 0‑RTT; the performance gain is minimal compared with the risk of replay and the extra bandwidth.
| **Stateless API services with built‑in replay detection** | 0‑RTT can be beneficial if the service already validates request IDs.

---

## 5. Summary

TLS 1.3’s **0‑RTT** feature lets a client send encrypted application data in the first flight of a resumed connection, cutting the latency to a single round‑trip (or zero round‑trip when the client already has a ticket).  The operation relies on a PSK derived from a previous full handshake and on early‑data keys that are **not forward‑secret**.  While this provides a clear performance advantage for short, repeat connections, it introduces **replay‑attack** risk and weaker confidentiality guarantees.  Secure deployments therefore limit 0‑RTT to safe, idempotent operations, enforce short ticket lifetimes, and implement application‑level replay protection.
