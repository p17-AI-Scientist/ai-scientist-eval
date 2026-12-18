# Question F – 0‑RTT in TLS 1.3  

### 1. What 0‑RTT is and why it is useful  

TLS 1.3 introduced **early data (0‑RTT)** as a way to resume a previous TLS session with **zero round‑trips** of latency.  
* When a client has previously completed a full handshake with a server and obtained a **PSK (pre‑shared key)** (via a *session ticket* or an externally provisioned key), it can start sending encrypted application data **in the very first flight** of messages, i.e. before the server has finished its handshake processing.  
* The main benefit is the reduction of the **connection‑setup latency** from at least one round‑trip (≈ 1 RTT) to **0 RTT**.  This is especially valuable for high‑latency networks (e.g. mobile, satellite) and for workloads that send small request‑response pairs (e.g. HTTPS GET of a static object, API calls).  

### 2. How 0‑RTT works (high‑level flow)

| Step | Client side | Server side |
|------|-------------|-------------|
| **(a) Session resumption data** | The client includes in its **ClientHello**: <br>• `pre_shared_key` extension containing the *PSK identity* (the ticket it received earlier) <br>• `early_data` extension indicating the size of the data it intends to send. | Receives the `pre_shared_key` extension, looks up the corresponding ticket, and verifies that the PSK is still valid (not expired, not revoked). |
| **(b) Early data transmission** | Immediately after the `ClientHello`, the client encrypts the application data with the **early secret** derived from the PSK and the hash of the `ClientHello`. This ciphertext is sent in the same flight (the *early data* record). | The server cannot yet decrypt the early data because the handshake has not been completed; however it can derive the same early secret (once it accepts the PSK) and attempt decryption **after** the handshake messages are processed. |
| **(c) Handshake continuation** | The client proceeds with the rest of the TLS 1.3 handshake: `Finished` message, key‑schedule derivation of the full handshake secret, etc. | The server sends its `ServerHello`, `EncryptedExtensions`, and a `Finished` message. At this point both sides derive the **handshake traffic keys** and later the **application traffic keys**. |
| **(d) Confirmation** | After receiving the server’s `Finished`, the client knows the server has accepted the PSK and therefore the early data is **accepted**. | The server, after processing the client’s early data and its own handshake messages, decides whether to **accept** or **reject** the early data. If rejected, it discards the early data and signals the client (e.g. via an alert) so the client can resend it after the handshake. |

The security of the early data is based on the **early secret**, which is derived only from the PSK and the transcript hash of the `ClientHello`. No Diffie‑Hellman contribution from the server is involved, so the early data does **not** enjoy forward secrecy.

### 3. Security weaknesses of 0‑RTT  

1. **Replay vulnerability**  
   * Because the early secret is static for the lifetime of the PSK, the same early ciphertext can be generated many times. An active network attacker can **re‑transmit** the early data to the server (or the server can receive it again on a later connection) and the server may process it again.  
   * TLS 1.3 therefore requires the server to implement **anti‑replay protection** (e.g. a replay cache keyed by a unique `early_data` identifier, or a limit on the amount of early data per ticket). Servers often restrict 0‑RTT to **idempotent** requests (GET, HEAD) or to application‑level deduplication.  

2. **Lack of forward secrecy for early data**  
   * The early secret is derived solely from the PSK; it does **not** incorporate an ephemeral DH exchange. If the PSK is ever compromised (e.g. the server’s ticket‑encryption key is leaked), all early data encrypted with that PSK can be decrypted retro‑actively, violating forward secrecy.  

3. **Potential downgrade to weaker cryptography**  
   * 0‑RTT can only be used with cipher suites that are allowed for early data (typically AEAD ciphers such as AES‑GCM or ChaCha20‑Poly1305). If a server erroneously permits a weak or export‑grade suite for early data, the attacker gains the same weaknesses as with normal early data.  

4. **Limited server control over early data handling**  
   * The server must decide **before** seeing the early data whether it can safely accept it (e.g. does the application support safe replay handling?). This decision is coarse‑grained and may force the server to disable 0‑RTT entirely for certain services, reducing the practicality of the feature.  

5. **State‑exhaustion attacks**  
   * Because early data is processed before the handshake is finished, a malicious client can flood a server with large amounts of 0‑RTT data, forcing the server to allocate resources (memory, CPU) for decryption and replay checks. Rate‑limiting and caps on `max_early_data` are required to mitigate this.  

### 4. Summary  

* **Benefit:** 0‑RTT enables a client to send application data in the first network round‑trip, dramatically lowering latency for session resumptions.  
* **Operation:** The client presents a PSK (via a session ticket) in the `ClientHello`, encrypts early data with the derived early secret, and proceeds with the normal TLS 1.3 handshake. The server validates the PSK, optionally accepts the early data, and later confirms acceptance after completing the handshake.  
* **Weaknesses:** Early data is vulnerable to replay attacks, lacks forward secrecy, may be forced onto weaker cipher suites, imposes extra burden on the server to detect replays, and can be abused for resource‑exhaustion. Consequently, TLS 1.3 treats 0‑RTT as an *opt‑in* feature; many deployments disable it for security‑critical services.  

Understanding these trade‑offs is essential when deciding whether to enable 0‑RTT in a production TLS 1.3 deployment.
