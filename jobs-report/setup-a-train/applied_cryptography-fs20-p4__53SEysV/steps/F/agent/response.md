

# 0-RTT Feature in TLS 1.3

## Benefits
The primary benefit of the **0-RTT (Zero Round-Trip Time)** feature is the reduction of **latency** for repeat connections. In a standard TLS 1.3 full handshake, the client must complete a 1-RTT exchange (ClientHello $\leftrightarrow$ ServerHello/EncryptedExtensions/Certificate/ServerFinished/Finished) before transmitting any application data. 

With 0-RTT, the client can send application data immediately within the first handshake flight, alongside the initial `ClientHello`. This allows for immediate data transmission upon returning to a previously visited server, significantly improving performance for latency-sensitive applications (e.g., web page loads, API requests) by overlapping the handshake negotiation with application data transfer.

## Operation
The 0-RTT feature is implemented through the **Pre-Shared Key (PSK)** mechanism introduced in TLS 1.3. Its operation proceeds as follows:

1.  **PSK Establishment (Context):** The client and server establish a PSK during a previous connection. This is typically achieved using **Session Tickets**, where the server encrypts the session state (including the master secret) with a server-side key and sends it to the client as a ticket.
2.  **ClientHello with PSK:** On the subsequent connection, the client sends a `ClientHello` message containing a `pre_shared_key` extension, identifying the specific PSK (ticket) to be used for the connection.
3.  **Transmission of Early Data:** Crucially, the client sends **Early Data** (the application payload) immediately after the `ClientHello`. This data is encrypted using the keys derived from the PSK.
4.  **Server Processing:**
    *   The server receives the `ClientHello` and the Early Data.
    *   It verifies the PSK. If the PSK is valid and the server supports 0-RTT, it proceeds with the handshake.
    *   The server **waits** for the client's `Finished` message to cryptographically authenticate the client's identity.
    *   Only after verifying the `Finished` message does the server decrypt and process the Early Data. This ensures that the Early Data was sent by the entity possessing the PSK, although it does not prevent replay (see below).

## Security Weaknesses
The 0-RTT feature introduces specific cryptographic risks, primarily **replay attacks**.

1.  **Replay Attacks:**
    *   **Mechanism:** Because the Early Data is encrypted with a valid PSK and protected by a MAC, an active Man-in-the-Middle (MitM) attacker who has captured a previous session's `ClientHello` and Early Data can replay these messages to the server.
    *   **Consequence:** The server, upon accepting the PSK, will decrypt and verify the Early Data (since the cryptographic tags are valid). The server will process the request as if it were a fresh request from the legitimate client.
    *   **Impact:** This can lead to unintended state changes, such as duplicate financial transactions or data manipulation.

2.  **Restriction to Idempotency:**
    *   Due to the replay vulnerability, 0-RTT is only safe for **idempotent** requests (e.g., `GET` requests that retrieve data but do not modify server state).
    *   Using 0-RTT for non-idempotent operations (e.g., `POST`, `PUT`, `DELETE`) is dangerous because a replayed request could result in duplicate actions.

3.  **Mitigation:**
    *   TLS 1.3 does not fully prevent replay attacks at the protocol level. Instead, it relies on **application-layer safeguards**:
        *   **Replay Detection:** Applications must implement unique nonces or tokens within the Early Data to detect duplicates.
        *   **Short PSK Lifetimes:** Servers should limit the validity of Session Tickets (and thus PSKs) to a short window to reduce the potential replay window.
        *   **NewSessionTicket:** The server can send a new ticket immediately after accepting the 0-RTT data to invalidate the old PSK for future use, though this does not retroactively protect against replays of the current session.

In summary, while 0-RTT offers significant performance benefits by eliminating handshake latency for return clients, it trades off the security property of "unique session binding" for speed, necessitating strict application-level protections against replay.