# Problem 4 – Question F

**Question:** *Describe the 0‑RTT feature of TLS 1.3. Your answer should describe its benefits, its operation, and its security weaknesses.*

---

## 1. What is 0‑RTT?

TLS 1.3 introduces **0‑RTT (Zero Round‑Trip Time) data**, also called **early data**.  It allows a client that has previously completed a full TLS 1.3 handshake with a server to send **application data** in the first flight of messages – i.e., **before** the handshake is cryptographically finished.  The client does this by attaching the early data to the `ClientHello` that also contains a **Pre‑Shared Key (PSK)** derived from a session ticket issued by the server during the prior connection.

## 2. Benefits

| Benefit | Explanation |
|--------|-------------|
| **Reduced latency** | The client can start transmitting HTTP requests (or other application payloads) immediately, saving one full round‑trip compared to the classic 1‑RTT handshake.  This is especially valuable for high‑latency networks (e.g., mobile or satellite links). |
| **Improved user‑perceived performance** | Websites that reuse TLS sessions can render pages faster because the browser can send the HTTP request together with the `ClientHello`. |
| **Lower connection overhead** | Fewer packets are exchanged, which reduces CPU and network load on both client and server, beneficial for high‑throughput services. |
| **Compatibility with existing session‑ticket mechanisms** | Servers already implement session tickets for resumption; 0‑RTT reuses this infrastructure with minimal additional complexity. |

## 3. How 0‑RTT Operates (High‑Level Flow)

1. **Initial Full Handshake**
   * The client performs a regular TLS 1.3 handshake.
   * After the handshake, the server sends a **NewSessionTicket** containing an encrypted *PSK* and associated ticket‑lifetime information.
2. **Ticket Storage**
   * The client stores the ticket (usually in its TLS library cache) together with the server’s identity and the chosen cipher suite.
3. **Subsequent Connection (0‑RTT attempt)**
   * The client sends a `ClientHello` that includes:
     * `pre_shared_key` extension containing the PSK derived from the stored ticket.
     * `early_data` extension indicating the length of the early data it will send.
   * The client **immediately appends** the encrypted early data (e.g., an HTTP GET) after the `ClientHello`.
4. **Server Processing**
   * The server receives the `ClientHello` and early data.
   * It verifies the PSK: decrypts the ticket, checks ticket freshness, and validates that the chosen cipher suite matches the one associated with the ticket.
   * If the PSK is accepted, the server **accepts** the early data and processes it **before** completing the rest of the handshake.  The server still completes the full handshake (sending `ServerHello`, `EncryptedExtensions`, `Certificate`, `Finished`, etc.) to derive **1‑RTT keys** for subsequent traffic.
5. **Fallback**
   * If the server rejects the PSK (e.g., ticket expired or cipher mismatch), it sends a regular `ServerHello` *without* early data acceptance.  The client must then retransmit the application data after the handshake completes.

### Cryptographic Details
* The early data is encrypted using **early data keys** derived from the *early secret* (a value derived from the PSK and the client’s `ClientHello` randoms).  These keys are independent of the 1‑RTT traffic keys that will be derived later.
* The early data **cannot provide forward secrecy** because the PSK is derived from a long‑term secret (the server’s ticket‑encryption key) and does not involve an ephemeral DH exchange.

## 4. Security Weaknesses

| Weakness | Description |
|----------|-------------|
| **Replay attacks** | Since the early data is encrypted with keys that are *static* for the lifetime of the PSK, an attacker who captures the early data can **replay** it to the server as long as the ticket is still valid.  Servers must therefore treat 0‑RTT data as **idempotent** (e.g., safe GET requests) or implement replay‑mitigation (track nonces, timestamps, or use per‑ticket identifiers). |
| **Lack of forward secrecy** | The early data keys are derived directly from the PSK, which does not involve a fresh Diffie‑Hellman exchange.  If the server’s ticket‑encryption key (or the PSK) is later compromised, all recorded 0‑RTT sessions can be decrypted. |
| **Reduced confidentiality guarantees** | Because the server processes early data before authenticating the full handshake, any downgrade or downgrade‑like attack could force the server to accept early data under a weaker context. |
| **Potential for downgrade to non‑0‑RTT** | An active MITM can strip the `pre_shared_key` extension, forcing the client to fall back to a full handshake, which may be a denial‑of‑service vector (though not a confidentiality breach). |
| **Application‑level risks** | Some protocols assume that the TLS handshake has completed before processing commands (e.g., SMTP, IMAP).  Using 0‑RTT with such protocols can expose them to replay or injection attacks if the application does not enforce idempotence. |

## 5. Mitigations

* **Server‑side replay detection** – maintain a cache of tickets that have been used for early data, reject subsequent uses.
* **Limit 0‑RTT to safe methods** – browsers only send GET/HEAD requests as early data; POST/PUT are delayed until 1‑RTT keys are available.
* **Short ticket lifetimes** – reduce the window during which replay is possible.
* **Application‑layer anti‑replay** – include nonces or timestamps inside the early data payload, validated by the server.

---

## 6. Summary

TLS 1.3’s **0‑RTT** feature trades a small amount of **security** for a noticeable **performance gain** by allowing the client to send encrypted application data in the first packet of a resumed connection.  It operates by using a PSK derived from a previously issued session ticket and encrypting early data with keys derived from that PSK.  The main benefits are reduced latency and faster page loads, while the primary drawbacks are the lack of forward secrecy and susceptibility to replay attacks.  Proper server‑side mitigation (replay detection, limiting early data to idempotent requests) is essential to safely exploit 0‑RTT.
