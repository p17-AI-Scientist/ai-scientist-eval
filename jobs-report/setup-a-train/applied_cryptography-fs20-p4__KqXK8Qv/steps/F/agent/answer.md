# TLS 1.3 0-RTT (Early Data)

## Benefits

0-RTT (“zero round-trip time”) allows a client that has previously established a TLS 1.3 session to send application data in its very first flight, together with the `ClientHello`. In a normal TLS 1.3 resumption, the client must wait for the server’s `ServerHello` before sending application data; with 0-RTT, that waiting time is eliminated. This reduces latency, especially on high-latency or mobile networks, and can improve responsiveness for applications such as HTTP requests or other replay-safe operations.

## Operation

1. **Ticket issuance.** During an earlier connection, the server sends one or more `NewSessionTicket` messages. Each ticket contains a PSK identity, a secret PSK, a ticket lifetime, and possibly a `max_early_data_size` value. The client stores this state.

2. **Client first flight.** On a later connection, the client sends a `ClientHello` containing:
   - the `pre_shared_key` extension with the ticket identity and a binder;
   - the `early_data` extension, if it wants to send 0-RTT data.

   The binder is an HMAC over the truncated `ClientHello` using a binder key derived from the PSK and the early secret. It proves that the client knows the PSK and binds the PSK identity to the current handshake transcript.

3. **Early traffic keys.** The client derives the early traffic secret from the PSK and the transcript hash of the `ClientHello`:
   \[
   \text{early\_secret} = \mathrm{HKDF\text{-}Extract}(0, \mathrm{PSK}),
   \]
   \[
   \text{client\_early\_traffic\_secret}
   = \mathrm{Derive\text{-}Secret}(\text{early\_secret},
     \text{“c e traffic”}, \text{ClientHello hash}).
   \]
   It uses this secret to encrypt and integrity-protect the 0-RTT application data, which it sends immediately after the `ClientHello`.

4. **Server decision.** The server verifies the PSK identity and binder. It may then accept or reject the early data:
   - **Accept:** the server indicates acceptance in the `early_data` extension in `EncryptedExtensions`, decrypts and processes the early data (up to `max_early_data_size`), and the client later sends `EndOfEarlyData` before its `Finished`.
   - **Reject:** the server does not process the early data; the client must retransmit it after the handshake, using the normal application traffic keys.

5. **Handshake completion.** The handshake continues. If the PSK is combined with (EC)DHE, the later handshake and application data gain forward secrecy, but the already-sent 0-RTT data does not.

## Security Weaknesses

1. **Replay.** This is the most important limitation. 0-RTT data has no inherent replay protection: an attacker who observes a `ClientHello` plus early data can retransmit the exact flight, and the server may process it again. TLS 1.3 leaves anti-replay to the server, which can use single-use tickets, time windows, client-address tracking, or other stateful mechanisms. These mechanisms are not guaranteed to work across distributed server fleets, NAT, or load balancers. Therefore 0-RTT must be restricted to replay-safe operations; non-idempotent actions such as purchases or state-changing requests require application-level protection.

2. **No forward secrecy for early data.** The early traffic secret is derived solely from the PSK; no fresh (EC)DHE secret protects the 0-RTT data. If the PSK is compromised—or if the server’s ticket-encryption key is compromised and the PSK can be recovered—then recorded 0-RTT data can be decrypted. The rest of the session may still be forward secret if (EC)DHE is used, but the early data is not.

3. **Weaker authentication guarantees.** The client sends 0-RTT data before the server has demonstrated freshness or completed the handshake. The data is protected only by the PSK and is not covered by the fresh handshake authentication. A stolen or compromised ticket/PSK can therefore allow an attacker to decrypt or forge early data, and the client has no liveness guarantee for the server before sending.

4. **Rejection and retransmission complexity.** The server is free to reject early data, for example because the ticket is unknown, expired, or anti-replay checks fail. The client must be prepared to retransmit the data after the handshake. Applications must handle this correctly, and a rejected 0-RTT attempt can waste bandwidth.

5. **Resource-exhaustion risk.** A server must process 0-RTT data before the handshake is complete, which can consume resources and can be abused through replayed early data. Servers should therefore bound the amount of early data, enforce anti-replay checks, and apply rate limiting.

In summary, 0-RTT provides a useful latency improvement for resumption, but it is a deliberately weaker mode: it is replayable and lacks forward secrecy for the early data. It is safe only when the application treats early data as replayable and non-sensitive, or when it adds its own replay protection and access controls.
