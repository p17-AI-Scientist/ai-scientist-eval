

```markdown
# The 0-RTT Feature in TLS 1.3

## 1. Benefits of 0-RTT

The Zero Round Trip Time (0-RTT) feature, introduced in TLS 1.3 (RFC 8446), is designed to optimize the performance of resumed connections. Its primary benefits include:

*   **Elimination of Handshake Latency:** In a standard TLS 1.2 handshake, at least one round-trip time (RTT) is required before any application data can be transmitted. TLS 1.3 0-RTT allows the client to send its first application request (e.g., an HTTP `GET` request) immediately upon reconnecting to a server with which it has previously established a session. This effectively reduces connection establishment latency from 1-RTT to 0-RTT for resumed sessions.
*   **Reduced Bandwidth Overhead:** By skipping the exchange of handshake messages such as `ClientHello`, `ServerHello`, `Certificate`, and `Finished` for resumed sessions, 0-RTT significantly reduces the amount of data transmitted over the wire. This is particularly beneficial for constrained environments, such as mobile networks with high latency or high packet loss.
*   **Improved Application Performance:** For web applications, this translates to faster page load times and improved user experience, as the critical first request can be piggybacked on the connection establishment without waiting for cryptographic negotiation.

## 2. Operation of 0-RTT

The 0-RTT feature operates through the following high-level mechanism:

1.  **Prerequisites (PSK Establishment):** 0-RTT requires a Pre-Shared Key (PSK) established during a previous successful 1-RTT handshake. When the client and server complete a standard TLS handshake, they negotiate a PSK that acts as a shared secret for future resumption sessions.
2.  **Client Initiation:** When the client reconnects to the server, it sends a `ClientHello` message. Embedded within this message is the identifier for the previously negotiated PSK.
3.  **Early Data Transmission:** Alongside the PSK identifier, the client generates an **early data token**. This token encapsulates the client's first application message (e.g., an HTTP request) and encrypts it using a symmetric key derived specifically from the PSK (the 0-RTT traffic secret). The client transmits this encrypted token immediately to the server without waiting for a response.
4.  **Server Processing:** The server receives the `ClientHello` and the encrypted early data. It verifies the PSK identifier. If the PSK is valid, the server has two choices regarding the early data:
    *   **Accept and Process:** The server decrypts the early data and forwards it to the application layer immediately, *before* completing the rest of the handshake.
    *   **Reject:** The server can reject the early data (returning an `early_data` alert) and proceed with the standard 1-RTT handshake, effectively downgrading to a normal resumed connection.
5.  **Handshake Continuation:** Regardless of whether early data is accepted, the server proceeds with the standard 1-RTT handshake (sending its `ServerHello`, certificates, and key exchange parameters) to establish session keys for subsequent, non-0-RTT data.

## 3. Security Weaknesses of 0-RTT

Despite its performance benefits, 0-RTT introduces significant security vulnerabilities, primarily related to the cryptographic properties of the handshake transcript:

*   **Replay Attacks (Primary Vulnerability):** The most critical weakness of 0-RTT is its susceptibility to active Man-in-the-Middle (MitM) replay attacks. During a 1-RTT handshake, application data integrity is cryptographically bound to the handshake transcript, which includes the server's `ServerHello` (containing the server's random nonce). Because the server has not yet sent its `ServerHello` when the client transmits 0-RTT data, the early data is **not** included in the handshake transcript. Consequently, the server cannot cryptographically distinguish a *new* 0-RTT request from a *replayed* one. An attacker can intercept the 0-RTT early data token and replay it to the server at a later time. The server will successfully decrypt and process the replayed data, believing it to be a fresh request.
*   **Application-Level Impact (Idempotency Requirement):** To mitigate replay attacks, TLS 1.3 mandates that servers must assume 0-RTT data could be replayed. Therefore, applications must ensure that 0-RTT requests are **idempotent**.
    *   *Safe:* Read-only operations (e.g., `GET` requests for fetching a webpage) can safely process 0-RTT data, as a replayed request does not alter server state.
    *   *Unsafe:* State-changing operations (e.g., placing an order, initiating a financial transaction, or changing a password) must include unique request identifiers, nonces, or signatures to detect and reject replayed 0-RTT requests.
*   **Server-Side Resource Exhaustion (DoS):** Because the server can choose to process 0-RTT data immediately, an attacker could attempt a Denial of Service (DoS) attack by flooding the server with large volumes of 0-RTT data. If the server eagerly processes this data before completing the full handshake, it may exhaust CPU or memory resources. To mitigate this, TLS 1.3 implementations enforce strict limits on the size of 0-RTT data they accept and should implement rate-limiting or drop malicious tokens aggressively.
*   **PSK Compromise:** The security of 0-RTT relies entirely on the secrecy of the long-term PSK. If an attacker compromises a server's stored PSKs (e.g., through a database breach or memory dump), they can decrypt historical and future 0-RTT sessions, undermining both the confidentiality and integrity of the early data transmitted under those keys.
```