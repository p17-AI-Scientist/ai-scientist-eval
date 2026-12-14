# Problem 4 – Question F  

## 0‑RTT in TLS 1.3  

### 1.  What “0‑RTT” means  

In TLS 1.3 a client that has previously completed a full handshake with a server may resume the connection **without waiting for any reply from the server**.  
The client can therefore start sending **application data in the very first flight** (the same packet that carries its `ClientHello`).  
Because the client does not need to receive a `ServerHello` before encrypting data, this is called **zero‑round‑trip (0‑RTT) data**.

---

### 2.  Benefits  

| Benefit | Explanation |
|---------|-------------|
| **Reduced latency** – The client can transmit the first byte of the HTTP request (or any other application payload) immediately, shaving one full network round‑trip (≈ 1–2 RTT) from the connection establishment time.  For high‑frequency, short‑lived connections (e.g., micro‑services, REST APIs) this can translate into noticeable performance gains. |
| **Improved user‑experience** – Web browsers can start loading a page faster on repeat visits because the TLS handshake is essentially invisible to the user. |
| **Better utilization of high‑latency links** – On satellite or long‑distance connections the saved RTT is especially valuable. |
| **Compatibility with multiplexed transports** – QUIC, which embeds TLS 1.3, also benefits from 0‑RTT, allowing data to be sent in the first UDP packet. |

---

### 3.  High‑level operation  

1. **Initial full handshake (first connection)**  
   - The client and server perform a regular 1‑RTT TLS 1.3 handshake.  
   - At the end of the handshake the server issues a **session ticket** (or a PSK from an external ticket‑issuing mechanism).  
   - The ticket contains:  
     - A **pre‑shared key (PSK)** `psk` that encrypts the handshake on future resumptions.  
     - The **cipher suite** selected for the session.  
     - Optional **early‑data‑acceptance** flags and **ticket lifetime**.  

2. **Preparation for a resumed connection**  
   - The client stores the ticket and its associated PSK.  
   - When it wants to reconnect before the ticket expires, it creates a new `ClientHello` that includes:  
     - `pre_shared_key` extension advertising the PSK identifier.  
     - `early_data` extension (value `0x01`) indicating that it will send 0‑RTT data.  
     - `key_share` for an **(EC)DHE** group (the client sends its DH share; the server will reuse the same PSK for early data).  

3. **Deriving early traffic keys**  
   - Both client and server compute the **early secret**:  

\[
\begin{aligned}
early\_secret &= HKDF\_Extract(0,\; psk)\\
early\_traffic\_key^{client} &= HKDF\_Expand\_Label(early\_secret,\; "c\_e\_traffic",\; Hash(hello\_msg),\; key\_len)\\
early\_traffic\_key^{server} &= HKDF\_Expand\_Label(early\_secret,\; "s\_e\_traffic",\; Hash(hello\_msg),\; key\_len)
\end{aligned}
\]

   - The hash input includes the entire `ClientHello` (including the PSK identifier), thereby binding the early keys to the client’s request.  

4. **Sending 0‑RTT data**  
   - The client encrypts its application payload with the **early traffic key** and sends it **in the same flight** as the `ClientHello`.  
   - The payload is placed in TLS records of type `application_data` (early data).  

5. **Server processing**  
   - Upon receipt, the server extracts the PSK identifier, validates the ticket (checks freshness, server‑side revocation, client IP binding if used).  
   - If the ticket is acceptable, the server derives the same early traffic keys and **decrypts the early data**.  
   - The server continues the handshake normally (sending `ServerHello`, `EncryptedExtensions`, etc.) using **handshake traffic keys** derived from a fresh (EC)DHE exchange.  

6. **Post‑handshake**  
   - After the handshake finishes, both parties transition to **application traffic keys** derived from the DH exchange.  
   - If the server rejected the early data (e.g., ticket invalid), it discards the early plaintext and proceeds as though no early data had been sent.  

---

### 4.  Security weaknesses  

| Weakness | Why it occurs | Practical impact |
|----------|---------------|-------------------|
| **Lack of forward secrecy for 0‑RTT data** | The early data is encrypted only with the **PSK** which is derived from the server’s long‑term secret and the ticket; no fresh DH secret is involved. If the server’s private key (or the PSK master secret) is later compromised, an attacker can reconstruct the early traffic key and decrypt all previously recorded 0‑RTT data. | Confidentiality of early data is **only** protected against passive eavesdroppers at the time of transmission; it is vulnerable to retrospective decryption. |
| **Replay attacks** | The PSK (and thus the early traffic key) is **static** for the lifetime of the ticket. An adversary who captures a client’s 0‑RTT flight can retransmit it to the server **exactly as‑is**; the server cannot distinguish a replay because the early data is not bound to a fresh nonce. | An attacker can cause the server to process the same request multiple times (e.g., duplicate a financial transaction). Servers must implement **anti‑replay caches** (e.g., store a hash of the early data together with a timestamp) or reject 0‑RTT for operations that are not idempotent. |
| **Reduced integrity guarantees** | Early data is protected only by an AEAD tag derived from the early traffic key. Since the key is static, the tag does not provide the same level of *binding* to a fresh handshake transcript as the final Finished MAC does. | An attacker who can modify the ciphertext and also knows the early key (through key compromise) can forge valid early data. |
| **Potential downgrade to a weaker cipher suite** | The client advertises a PSK bound to a particular cipher suite. If the server, for compatibility, decides to fall back to a different suite that also supports the PSK, the early data could be processed with a weaker AEAD algorithm. | Confidentiality may degrade if the server accepts a weaker suite (e.g., one with a shorter key). |
| **Interaction with application‑level protocols** | Many protocols assume that a request that reaches the server is fresh (e.g., HTTP POST). 0‑RTT violates this assumption unless the application is designed to be **idempotent** or to perform its own replay detection (e.g., using nonces, timestamps, or sequence numbers). | Misuse can lead to logical vulnerabilities unrelated to TLS itself (e.g., duplicate order placement). |

**Mitigations prescribed by the TLS 1.3 spec**  

1. **Server‑side replay detection** – Maintain a cache of recently seen early‑data identifiers (e.g., a hash of the early payload together with the ticket identifier).  Reject or silently drop duplicated early data.  
2. **Restrict 0‑RTT to idempotent operations** – Application designers should only permit safe methods (GET, HEAD) or use explicit request IDs.  
3. **Short ticket lifetimes** – Reduce the window during which a PSK can be reused, limiting the exposure to key compromise.  
4. **Bind PSK to client address** (or other context) – Some deployments embed the client’s IP address or a client‑specific secret into the ticket, making ticket reuse from a different location ineffective.  
5. **Prefer forward‑secret resumption** – When possible, use **TLS 1.3’s “pre‑shared key with (EC)DHE”** mode (`psk_dhe`) that combines a PSK with a fresh DH exchange; this restores forward secrecy for early data at the cost of an extra DH computation on the server.

---

### 5.  Summary  

- **Benefit:** 0‑RTT eliminates one full network round‑trip on resumption, giving lower latency for repeat connections.  
- **Operation:** The client presents a previous session ticket (PSK) in the `ClientHello`, derives *early traffic keys* from that PSK, and encrypts application data together with the `ClientHello`.  The server validates the ticket, derives the same keys, decrypts the early data, and continues a normal 1‑RTT handshake.  
- **Security weaknesses:** lack of forward secrecy, susceptibility to replay attacks, weaker binding to the handshake transcript, and the need for application‑level idempotency or server‑side replay protection.  

Hence, while 0‑RTT is a valuable performance optimisation, it must be deployed with careful **risk assessment** and **defensive measures** to avoid compromising the overall security guarantees that TLS 1.3 otherwise provides.
