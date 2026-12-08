# Question F — TLS 1.3 0-RTT (Early Data)

## Benefits

TLS 1.3 **0-RTT** allows a client to send application data in its **first flight**, immediately after the `ClientHello`, on a resumed connection. Normally, even a resumed TLS 1.3 handshake requires one round trip before application data can be sent. With 0-RTT, the client can avoid waiting for the server’s response, reducing latency by one RTT for the first application data.

This is useful for latency-sensitive applications and for connections with high round-trip times. However, the benefit comes with weaker security guarantees than normal TLS 1.3 application data, so 0-RTT should only be used for data whose security requirements permit those weaker guarantees, typically **idempotent or replay-safe** requests.

## Operation

0-RTT is based on a **PSK** established during a previous connection.

1. **Ticket issuance.** After a full handshake, the server may send one or more `NewSessionTicket` messages. A ticket contains a resumption PSK identity and secret. If the server permits 0-RTT, the ticket also advertises a `max_early_data_size` in the `early_data` extension.

2. **Client caching.** The client stores the ticket, PSK, and the maximum early-data size associated with the server.

3. **Next connection.** On a later connection, the client sends a `ClientHello` containing:
   - the `pre_shared_key` extension with the ticket identity and a binder,
   - the `early_data` extension, indicating that it intends to send early data,
   - optionally a `key_share` for a fresh (EC)DHE exchange.

4. **Early key derivation.** The client derives an **early secret** from the PSK:
   \[
   \text{early\_secret} = \mathrm{HKDF\text{-}Extract}(0, \text{PSK}),
   \]
   and then derives the client early traffic secret from the early secret and the `ClientHello` transcript:
   \[
   \text{client\_early\_traffic\_secret}
   = \mathrm{DeriveSecret}(\text{early\_secret}, \text{“c e traffic”}, \text{ClientHello}).
   \]
   The client encrypts its early application data with an AEAD using keys derived from this secret and sends it as early-data records after the `ClientHello`.

5. **Server decision.** The server may **accept** or **reject** the early data. If it accepts, it includes the `early_data` extension in `EncryptedExtensions`, derives the same early traffic secret, and decrypts the early records. If it rejects, it omits the extension and the early data is ignored; the client must retransmit the data after the handshake completes. The client cannot know whether the early data was accepted until it receives the server’s response.

6. **Handshake completion.** The rest of the handshake proceeds. If a fresh (EC)DHE exchange is used, it contributes to the later handshake and application traffic keys, but **not** to the early-data keys.

## Security weaknesses

### 1. Replay attacks

The most important weakness is that 0-RTT data is **replayable**. The early traffic secret depends only on the PSK and the `ClientHello`; there is no fresh server contribution known to the client at the time the early data is sent. An attacker who observes a `ClientHello` plus early data can replay them to the server, possibly causing the application to process the same request multiple times.

TLS 1.3 implementations are expected to use anti-replay mechanisms, such as single-use tickets, tracking recently seen tickets, time windows, or client-address binding. These mitigations are not perfect, especially in distributed server deployments or when tickets are shared across servers. Therefore, 0-RTT data must be treated as replayable by the application. It should not be used for non-idempotent operations such as “transfer money” or “increment counter” unless the application provides its own replay protection.

### 2. No forward secrecy for early data

Early data is protected using keys derived only from the PSK and `ClientHello`. It does **not** incorporate a fresh ephemeral Diffie–Hellman secret, because the client sends it before receiving the server’s key share. Consequently, 0-RTT data lacks forward secrecy: if the PSK is later compromised, an attacker who recorded the early data can decrypt it. This is in contrast to normal TLS 1.3 application data, which is protected by keys that include a fresh (EC)DHE contribution.

### 3. Weaker authentication and no server freshness

The client sends early data before it has received the `ServerHello` and before it can verify the server’s fresh handshake. The early data is authenticated only by possession of the PSK; it is not bound to a fresh server signature or a fresh (EC)DHE exchange. Thus the client has no proof of the server’s current liveness or of a fresh session at the moment it sends the early data. If the PSK is compromised, an attacker can derive the early keys, decrypt early data, and forge early-data records.

### 4. PSK compromise

Because 0-RTT keys are derived solely from the PSK, compromise of the PSK compromises the confidentiality and integrity of all early data protected by that PSK. The attacker may also impersonate the client for 0-RTT data. The later (EC)DHE handshake can limit the damage to later traffic, but it cannot retroactively protect early data.

### 5. Resource exhaustion and rejection issues

A server may be induced to process early data before the handshake is fully authenticated, which can be a denial-of-service concern. Servers must limit early-data size and decide carefully when to accept it. Also, the client must handle rejection: if the server rejects 0-RTT, the client must buffer and resend the data after the handshake, which can complicate application behavior.

### 6. Not covered by the handshake `Finished` transcript

The early data records themselves are not part of the handshake transcript authenticated by the `Finished` MACs. Their integrity is protected by the AEAD under the early key, but they do not receive the full transcript-based authentication of normal application data. This reinforces that 0-RTT data has weaker end-to-end guarantees than 1-RTT application data.

## Conclusion

TLS 1.3 0-RTT provides a valuable latency optimization for resumed connections, allowing application data to be sent in the first flight. Its benefits come at the cost of **replayability**, **lack of forward secrecy for early data**, and **weaker freshness/authentication guarantees**. It should therefore be used only for replay-safe, idempotent data and only with appropriate anti-replay mechanisms and application-level safeguards.
