# Problem 4 – Question F: 0‑RTT in TLS 1.3

---

## 1. What 0‑RTT Is
TLS 1.3 introduces **early data** (commonly called *0‑RTT*) which allows a client to send **application payload** in the very first flight of the handshake – i.e. **zero round‑trips** after the `ClientHello`.  The client can do this only when it possesses a **pre‑shared key (PSK)** derived from a previously completed TLS 1.3 session (or from an external PSK mechanism such as a ticket‑based key exchange).

Formally, let
* \(K_{PSK}\) be the secret established in a prior session (encrypted in a **NewSessionTicket**).
* \(H_{HR}\) be the hash of the current handshake transcript up to the `ClientHello`.
The client computes the early‑handshake secret
\[ \text{early\_secret} = \text{HKDF-Extract}(\text{null}, K_{PSK}) \]
and derives an **early traffic key** \(K_{0-RTT}\) via HKDF‑Expand(early\_secret, "c\_early", \(hash\) length).  This key is used to protect any data that the client includes in the first record, marked with the content type **application\_data** and the **early data** flag.

---

## 2. Operational Steps
1. **First Connection (Full Handshake)**
   * The client performs a regular 1‑RTT TLS 1.3 handshake.
   * After the handshake, the server sends a **NewSessionTicket** that encrypts a state structure containing the resumption PSK, ticket lifetime, and optional **early data** permission flag.
2. **Subsequent Connection (Resumption)**
   * The client includes the previously obtained ticket in the **pre\_shared\_key** extension of its `ClientHello`.
   * The `ClientHello` also contains a **early\_data** extension indicating the amount of bytes it intends to send.
   * The client **immediately** follows the `ClientHello` with one or more TLS records that are encrypted with \(K_{0-RTT}\).  These records are processed by the server **before** the server has sent its `ServerHello`.
3. **Server Decision**
   * Upon receiving the `ClientHello`, the server checks the ticket: is it still valid, does it permit early data, and does the client‑offered early data size respect the server’s configured limit?
   * If the server accepts, it records the decision in its internal state and will decrypt the early records using the same \(K_{0-RTT}\).
   * If the server rejects, it discards the early records and proceeds with a normal 1‑RTT handshake; the client will have to retransmit the data after the handshake completes.
4. **Completion**
   * Once the server sends its `ServerHello` and the subsequent `Finished` messages, both parties transition to **application traffic keys** derived from the full DH exchange (forward‑secret keys).  From that point onward all traffic is protected with the 1‑RTT keys; the early data remains protected only by the early key.

---

## 3. Benefits of 0‑RTT
| Benefit | Explanation |
|--------|-------------|
| **Latency reduction** | The client can start sending HTTP requests (or other application payload) without waiting for the server’s reply, saving one RTT.  On high‑latency links (mobile, satellite) this can cut response time by tens to hundreds of milliseconds. |
| **Improved throughput for short transactions** | For a typical request/response pattern (e.g., a single GET), the entire exchange can be completed in a *single* network round‑trip when the server accepts early data. |
| **Better user‑experience for repeat visits** | Browsers that cache tickets can resume TLS sessions instantly on subsequent page loads, giving a perceived “instant‑connect” experience. |
| **Reduced server load for handshake** | The server can skip the expensive DH computation for early data because the key is already known; only the ticket decryption is required. |

---

## 4. Security Weaknesses and Trade‑offs
### 4.1. No Forward Secrecy for Early Data
The early traffic key \(K_{0-RTT}\) is derived **directly from the PSK**.  If an adversary ever learns the PSK (e.g., by compromising the server’s ticket‑encryption key or by coercing the client to reveal it), **all early data encrypted with that PSK becomes decryptable**, even if the server later rotates its DH keys.  Thus early data does **not** enjoy the forward‑secrecy property that is mandatory for the rest of the TLS 1.3 session.

### 4.2. Replay Vulnerability
Because the server processes the early data **before** it has bound the handshake to the specific client, an attacker who can intercept the client’s first flight can **re‑play** the same early data to the server multiple times.  The server must therefore treat early data as *potentially replayed* and either:
* make the application idempotent (e.g., safe‑idempotent HTTP GET), or
* employ additional anti‑replay measures (e.g., include a nonce inside the early payload that the server tracks).
TLS 1.3 does **not** provide automatic replay protection; the responsibility lies with the application layer.

### 4.3. Amplification / DoS Risks
An attacker controlling many clients can send large amounts of early data to a server that *accepts* 0‑RTT, causing the server to allocate resources (memory, CPU for decryption) before the handshake is verified.  To mitigate this, TLS implementations enforce a **configurable early‑data size limit** (often a few kilobytes) and may refuse early data from unknown or suspicious tickets.

### 4.4. Binding to Server Identity
The early data is encrypted with a key that was **not** bound to the server’s **current** DH parameters.  If the server’s certificate changes between the original session (when the ticket was issued) and the resumed session, the early data may be accepted by a server that the client did **not** intend to communicate with.  In practice this is mitigated because the ticket is encrypted with a server‑side secret that only that server can open; however, in a multi‑tenant environment (e.g., shared hosting) the ticket must be scoped to a specific hostname to avoid cross‑tenant replay.

---

## 5. Formal Security Statement
Let \(\mathcal{A}\) be a PPT adversary that obtains the server’s ticket‑encryption key *K\_{ticket}* at time *t*.  For any early data \(M\) sent before the server receives a fresh DH handshake, \(\mathcal{A}\) can compute the early traffic key \(K\_{0-RTT}\) as:
\[ K\_{0-RTT} = \text{HKDF-Extract}(\text{null}, K\_{PSK}) \]
where \(K\_{PSK}\) is recoverable from the ticket encrypted under \(K\_{ticket}\).  Therefore \(\mathcal{A}\) can recover \(M\) from the ciphertext, violating *indistinguishability under chosen‑plaintext attack* for early data.  Hence the early‑data portion of TLS 1.3 is **not** forward‑secret and must be treated as a separate, weaker security layer.

---

## 6. Summary
* **Operation:**  The client presents a previously issued PSK (via a ticket) in the `ClientHello`, sends application data encrypted with the early traffic key derived from that PSK, and the server decides whether to accept the early data before completing the full handshake.
* **Benefits:**  Eliminates one RTT, reduces latency for repeat connections, and improves perceived performance on high‑latency links.
* **Weaknesses:**  Early data lacks forward secrecy, is vulnerable to replay attacks, introduces potential DoS amplification, and requires careful application‑level handling to avoid unintended side‑effects.
* **Mitigations:**  Limit early‑data size, make early‑data idempotent, bind tickets to hostnames, and keep the server‑side ticket‑encryption secret.

Thus 0‑RTT is a useful performance optimisation, but it comes with a **clear trade‑off**: speed is gained at the expense of weaker confidentiality and integrity guarantees for the early payload.
