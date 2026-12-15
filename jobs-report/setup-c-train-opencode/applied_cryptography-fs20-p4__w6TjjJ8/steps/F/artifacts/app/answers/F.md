# Problem 4 – Question F

**Describe the 0‑RTT feature of TLS 1.3.  Your answer should describe its benefits, its operation, and its security weaknesses.**

---

## 1. What Is 0‑RTT?

In TLS 1.3, **0‑RTT (zero‑round‑trip time) data** allows a client that has previously completed a TLS 1.3 handshake with a server to send *application data* in the very first flight of a resumed connection.  The client does this **without waiting for the server’s Finished message**, i.e., before any cryptographic handshake messages have been received from the server in the new session.

The feature is built on **session resumption** using either:

* **Session tickets** (stateless; the server encrypts the session state and hands it to the client), or
* **Pre‑Shared Keys (PSK)** derived out‑of‑band (e.g., via a prior secure channel).

The resumed session inherits the cryptographic parameters (cipher‑suite, key‑schedule) from the original full handshake, and a *early secret* is derived from the PSK.  The client encrypts its 0‑RTT data with keys derived from this early secret.

---

## 2. Operational Steps

1. **Initial Full Handshake (Round 1)**
   * Client → Server: `ClientHello` (includes supported cipher‑suite, key‑share, and the **pre‑shared‑key extension** if the client already possesses a ticket).
   * Server → Client: `ServerHello`, `EncryptedExtensions`, `Certificate`, `CertificateVerify`, `Finished`.
   * Both sides derive the *master secret* and traffic keys.  The server issues a **session ticket** (or PSK) to the client, encrypted with the server‑side ticket‑encryption key.

2. **Subsequent Connection Using 0‑RTT**
   * **ClientHello** now contains the **pre‑shared‑key extension** with the previously received ticket and optionally a **early_data** extension indicating the length of the 0‑RTT payload.
   * The client **derives the early secret** from the PSK and the fresh `client_random`/`server_random` values, then computes **early traffic keys**.
   * **Client → Server**: The first flight includes the `ClientHello` **followed immediately** by the encrypted 0‑RTT *application data* (e.g., HTTP request).  The data are encrypted with the early traffic keys and protected by the AEAD tag.
   * **Server** processes the `ClientHello`, validates the ticket, derives the same early secret, and **decrypts the 0‑RTT data** *before* sending its own `ServerHello`.
   * The server then continues with the normal 1‑RTT handshake (`ServerHello`, `EncryptedExtensions`, `Certificate`, `CertificateVerify`, `Finished`).  After the server’s Finished, **post‑handshake traffic keys** are derived and used for the rest of the connection.

The crucial point: the client’s 0‑RTT data are encrypted with keys that the server **has not yet authenticated** (the server’s Finished message has not been received).  Consequently, the server must decide whether to accept the data based on the ticket’s validity and policy.

---

## 3. Benefits

| Benefit | Explanation |
|---------|-------------|
| **Reduced latency** | For short transactions (e.g., a single HTTP GET), the client can obtain a full response after **one network round‑trip** instead of two, which is especially valuable on high‑latency links (mobile, satellite). |
| **Improved user‑perceived performance** | Web browsers can start loading a page instantly on a repeat visit, improving page‑load time metrics (e.g., Time‑to‑First‑Byte). |
| **Energy savings** | Fewer round‑trips mean less radio‑on time for wireless devices, extending battery life. |
| **Compatibility with QUIC/HTTP‑3** | QUIC already uses 0‑RTT for its connection setup; TLS 1.3’s 0‑RTT aligns with that design, simplifying cross‑protocol implementations. |

---

## 4. Security Weaknesses

### 4.1. Replay Vulnerability
* Because the early data are encrypted **before** the server authenticates the handshake, an attacker who can intercept the 0‑RTT packet can **replay it** to the server later.  The server cannot distinguish a fresh 0‑RTT payload from a replay unless the application implements its own anti‑replay measures (e.g., nonce, timestamps, or a replay‑detecting extension).
* The TLS specification recommends that servers either **disable 0‑RTT for sensitive operations** (e.g., POST requests that cause state changes) or enforce **application‑level replay protection**.

### 4.2. Lack of Forward Secrecy for 0‑RTT Data
* The early traffic keys are derived *only* from the PSK and the client/server randoms; they are **not mixed with an (EC)DHE secret** that is generated later in the handshake.  If the PSK (or the server's ticket‑encryption key) is ever compromised, **all previously recorded 0‑RTT payloads become decryptable**.
* Consequently, 0‑RTT compromises the forward‑secrecy guarantee that TLS 1.3 provides for normal post‑handshake traffic.

### 4.3. Reduced Cryptographic Binding
* The 0‑RTT data are bound to the **early secret** but not to the server’s **finished transcript**.  An attacker who can perform a *server‑impersonation* (e.g., TLS termination proxy) may forward the client’s 0‑RTT data to a different server that accepts the same PSK, leading to *cross‑protocol* or *cross‑site* replay.

### 4.4. Limited Cipher‑Suite Choice
* Only cipher‑suites that support **early data** (i.e., those with an AEAD construction) can be used.  While this is not a weakness per se, it imposes a constraint that may force a downgrade if a desired suite is unavailable for 0‑RTT.

### 4.5. Server‑Side Policy Complexity
* Servers must decide **per‑ticket** whether to allow 0‑RTT, often based on the ticket’s age, the client’s IP address, or the requested resource.  Misconfiguration can either expose the service to replay attacks or unnecessarily disable the performance benefit.

---

## 5. Mitigations and Best Practices
* **Enable 0‑RTT only for idempotent GET‑style requests** (e.g., static content).  Disallow it for state‑changing POST/PUT/DELETE operations.
* **Implement application‑layer anti‑replay**: include a unique request identifier, a timestamp, or a nonce that the server checks against a cache.
* **Limit ticket lifetime** and rotate the server‑side ticket‑encryption key frequently to bound the window of exposure if the PSK is compromised.
* **Consider disabling 0‑RTT** for high‑value services (financial, authentication) where replay risk outweighs latency gains.

---

## 6. Summary

TLS 1.3’s 0‑RTT feature lets a client send encrypted application data in the first flight of a resumed connection, eliminating one round‑trip and substantially improving latency for repeat interactions.  It works by deriving **early traffic keys** from a previously obtained **session ticket/PSK** and sending the data immediately after the `ClientHello`.  The trade‑off is a **replay vulnerability** and the loss of **forward secrecy** for the early data, because the keys are not bound to a fresh Diffie‑Hellman exchange.  Proper deployment therefore requires careful server‑side policy, limited use to safe request types, and additional anti‑replay mechanisms at the application layer.
