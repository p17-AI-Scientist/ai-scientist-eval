# Question F: TLS 1.3 0-RTT Early Data

## Overview

TLS 1.3 supports **0-RTT resumption**, also called **early data**. A client that has previously established a TLS 1.3 connection and received a resumption PSK (via `NewSessionTicket`) can, on a later connection, send application data in its very first flight, together with the `ClientHello`, without waiting for the server to complete the handshake. This saves a round trip compared with ordinary 1-RTT resumption.

## Benefits

The main benefit is **latency reduction**. In a normal TLS 1.3 full or resumption handshake, the client must wait for the server’s `ServerHello` and handshake messages before sending application data. With 0-RTT, the client can send data immediately, reducing time-to-first-byte and improving performance on high-latency links.

This is useful for resuming connections where the client has a valid ticket and wants to send a request that is safe to process without waiting for the handshake to complete, such as idempotent API calls, cacheable GET requests, or other replay-tolerant operations.

## Operation

### Establishing the resumption PSK

After an initial TLS 1.3 connection, the server sends one or more `NewSessionTicket` messages. Each ticket is associated with a PSK derived from the connection’s resumption master secret and a ticket nonce. The ticket also carries parameters such as lifetime and `max_early_data_size`. A nonzero `max_early_data_size` indicates that the server is willing to accept early data for that ticket.

### Sending early data

On a later connection, the client includes in its `ClientHello`:

- the `pre_shared_key` extension, identifying the ticket/PSK and carrying a **PSK binder**, which is a MAC over the truncated `ClientHello` computed with a key derived from the PSK;
- the `early_data` extension, indicating that the client intends to send early data;
- optionally, a key share for (EC)DHE key establishment.

The client derives an **early traffic secret** from the PSK and the `ClientHello` transcript, then derives early traffic keys from it. It encrypts early application data with these keys and sends it immediately after the `ClientHello`, before receiving any server response.

### Server processing and acceptance

The server receives the `ClientHello`, verifies the PSK binder, checks the ticket and any anti-replay state, and decides whether to accept early data. If it accepts, it includes the `early_data` extension in `EncryptedExtensions` and derives the same early traffic secret to decrypt the early data. If it rejects, it omits that extension and does not process the early data; the client must not send further early data and may retransmit application data after the handshake if the application requires it.

If early data is accepted, the client later sends an `EndOfEarlyData` message, protected under the client handshake traffic keys, to mark the end of early data before its `Finished` message. After the handshake completes, subsequent application data uses the stronger 1-RTT application traffic keys.

## Security weaknesses

### Replay

The most important weakness is that **0-RTT data can be replayed by an active attacker**. The PSK binder authenticates the client and the `ClientHello`, and the early data is encrypted and integrity-protected, but the protocol gives no freshness guarantee for early data. An attacker who observes a `ClientHello` plus early data can attempt to send the same flight again. If the server accepts it again, the application may process the same request twice.

TLS 1.3 therefore requires the server to implement anti-replay measures before accepting early data, for example single-use tickets, ticket-age checks, or shared state across servers. However, anti-replay is difficult in distributed deployments and is not perfectly guaranteed by the protocol. Applications must also defend themselves: 0-RTT should be used only for idempotent or replay-safe operations, or with application-level replay protection such as unique request identifiers.

### No forward secrecy for early data

The early traffic keys are derived from the PSK, not from a fresh (EC)DHE shared secret, because the client sends early data before receiving the server’s key share. Therefore early data does **not** have forward secrecy. If the PSK is later compromised, an attacker who recorded the early data can decrypt it. If resumption uses PSK with (EC)DHE, the later 1-RTT data gains forward secrecy from the ephemeral key exchange, but the already-sent 0-RTT data does not.

### Data is sent before the server confirms acceptance

The client sends 0-RTT data before knowing whether the server will accept it. If the server rejects early data, the client may need to retransmit after the handshake. Applications must handle this correctly: they must not assume that transmitted early data was processed, and they must avoid unsafe duplicate side effects if retransmission or replay occurs.

### Weaker security properties than 1-RTT data

0-RTT data is authenticated by the PSK and protected with AEAD, so it is confidential and integrity-protected against outsiders who do not know the PSK. However, it lacks the freshness, forward secrecy, and full handshake authentication properties of 1-RTT data. It should therefore be treated as a performance optimization for safe data, not as equivalent to normal post-handshake application data.

## Summary

TLS 1.3 0-RTT allows a client with a valid resumption PSK to send encrypted application data immediately in the first flight, reducing latency. It works by deriving early traffic keys from the PSK and sending early data alongside the `ClientHello`, with the server accepting or rejecting it via the `early_data` extension. Its main security weaknesses are replayability and lack of forward secrecy for early data, so servers must enforce anti-replay and applications must restrict 0-RTT to replay-safe operations.
