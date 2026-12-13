# Problem 4 – 0‑RTT in TLS 1.3

**Question F (5 points)** – *Describe the 0‑RTT feature of TLS 1.3.  Your answer should describe its benefits, its operation, and its security weaknesses.*

---

## 1. What is 0‑RTT?

Zero‑Round‑Trip Time (0‑RTT) is an *early‑data* capability introduced in TLS 1.3 that allows a client to **send encrypted application data** to the server **in the first flight** of the handshake, i.e., **before the handshake has been completed**.  It is only available when the client and server have previously established a session and possess a **pre‑shared key (PSK)** derived from that earlier session.

## 2. Benefits of 0‑RTT

| Benefit | Explanation |
|--------|-------------|
| **Reduced latency** | The client can start transmitting request payloads (e.g., an HTTP GET or POST) immediately, eliminating the round‑trip latency that would otherwise be required for the full handshake.  In high‑latency networks (e.g., cellular, satellite) this can shave hundreds of milliseconds off the time‑to‑first‑byte. |
| **Improved user experience** | For repeat connections (web browsing, API calls), the perceived responsiveness is comparable to a non‑encrypted TCP connection while still benefitting from confidentiality and integrity guarantees. |
| **Server‑side scalability** | Because the server can process early data in parallel with the rest of the handshake, it can better utilize its processing pipeline and reduce per‑connection overhead. |
| **Energy savings on mobile devices** | Fewer round‑trips translate to less radio‑on time, extending battery life. |

## 3. How 0‑RTT Operates (High‑Level Flow)

1. **Initial Full Handshake (first connection)**
   - Client and server perform a normal TLS 1.3 handshake.
   - At the end, both derive a **PSK** (via the HKDF‑Extract/Expand process) and the server issues a **session ticket** (encrypted with the server’s ticket‑encryption key) that the client stores.
2. **Subsequent Connection (client wants 0‑RTT)**
   - **ClientHello** includes:
     - The same `supported_versions` and `cipher_suites` as before.
     - A **`pre_shared_key` extension** containing one or more **PSK identities** (the ticket) and a corresponding **obfuscator** (PSK binder). The binder is a MAC over the early part of the ClientHello, computed with the candidate PSK.
     - A **`key_share`** element with a fresh ECDHE public value (required to compute the handshake secrets for the *handshake* traffic keys).
     - **Early data**: the client appends an *EarlyData* record (type `application_data`) encrypted with **early‑data keys** derived from the PSK and the client’s ECDHE public value.
   - **Server processing**:
     - The server decrypts the `pre_shared_key` extension, looks up the ticket, validates the binder, and checks that the ticket is still valid (not expired, not revoked).
     - If the PSK is acceptable and the server **accepts early data**, it immediately processes the EarlyData record *before* completing the handshake.
     - The server sends a **`ServerHello`**, selects the same PSK, and proceeds with the normal handshake messages (EncryptedExtensions, Certificate, Finished) encrypted under the *handshake* keys.
   - **Completion**: After the server’s `Finished` is verified, both sides derive the *application* traffic keys.  All subsequent application data uses these keys; early data remains protected under the *early‑data* keys.

### Key Derivation Overview
```
early_secret = HKDF-Extract(0, PSK)
derived_secret = HKDF-Expand(early_secret, "tls13 derived", HashLen)
client_early_traffic_secret = HKDF-Expand(derived_secret, "c e traffic", HashLen)
client_early_key = HKDF-Expand(client_early_traffic_secret, "key", keylen)
```
The same secret is used on the server side to decrypt the EarlyData.

## 4. Security Weaknesses of 0‑RTT

### 4.1. Replay Attacks
- **Nature of the weakness:** Early data is encrypted with a **static key** derived from the PSK; there is **no unique per‑session nonce** that the server can verify (the AEAD nonce is derived only from the PSK and a zero counter).  Consequently, an attacker who intercepts the early data can replay it to the server later.
- **Mitigation:** The application layer must be **replay‑resistant** (e.g., by using idempotent operations, timestamps, nonces, or explicit duplicate detection).  TLS 1.3 itself does not provide a replay‑prevention mechanism for 0‑RTT.

### 4.2. Reduced Forward Secrecy for Early Data
- The early‑data keys are derived *only* from the PSK (which in turn is derived from the previous master secret).  If the server’s **ticket‑encryption key** or the **PSK** is compromised, all early data encrypted under that PSK can be decrypted, **even after the server’s long‑term keys are rotated**.  Thus, 0‑RTT sacrifices the forward‑secrecy guarantee that TLS 1.3 provides for normal data.

### 4‑**Reduced Confidentiality Guarantees**
- Because early data may be replayed, an adversary who can *guess* or *learn* the content (e.g., by influencing the client) might cause unintended actions on the server (e.g., duplicate transactions).  The confidentiality of the data itself is still protected, but the *integrity* guarantee is weakened by the lack of a fresh handshake‑derived MAC.

### 4.4. Server‑Side Policy Complexity
- Servers must decide **per‑ticket** whether to accept early data.  Factors include:
  - Ticket **age** (older tickets are more likely to be replayed).
  - **Client authentication** (if the client is unauthenticated, early data is more dangerous).
  - Application semantics (stateless GET requests are safer than state‑changing POST/PUT).
- Misconfiguration (e.g., accepting early data unconditionally) can expose the service to replay‑based DoS or transaction duplication.

### 4.5. Compatibility and Interoperability Issues
- Some middleboxes mistakenly treat early data as regular handshake data, causing connection failures.  Although this is not a cryptographic weakness, it limits the practical deployment of 0‑RTT.

## 5. Summary

- **Benefits:** dramatically lowers latency for repeat connections, improves user experience and energy efficiency, and allows servers to start processing requests earlier.
- **Operation:** relies on a previously obtained PSK (session ticket), a `pre_shared_key` extension, and encryption of early data with keys derived from that PSK; the server validates the PSK and may accept the early data before the full handshake completes.
- **Security weaknesses:** lack of replay protection, loss of forward secrecy for early data, reliance on application‑level mitigations, and the need for careful server‑side policies.

Proper use of 0‑RTT therefore requires **application‑level replay defenses** and **cautious acceptance policies** (e.g., only for idempotent GET requests or when the ticket is fresh).  When used appropriately, the latency advantage outweighs the added risk, but the risks must be explicitly managed.

---

*Answer written in Markdown, with LaTeX‑compatible symbols where appropriate, suitable for a university‑level Applied Cryptography exam.*