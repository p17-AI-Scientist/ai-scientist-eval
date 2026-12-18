# Question B – TLS Handshake and TLS Record Protocols  

---

## 1.  High‑level view of the **TLS Handshake**  

The TLS Handshake is a **session‑establishment** protocol whose goal is to agree on all cryptographic material that will later be used by the TLS Record Protocol.  It proceeds as a sequence of *handshake messages* that are exchanged over the underlying transport (usually TCP).  The essential steps are:

| Phase | Messages (client → server) | Messages (server → client) | Main purpose |
|-------|---------------------------|----------------------------|--------------|
| **Negotiation** | `ClientHello` | `ServerHello` | Agree on protocol version, cipher‑suite, compression method, and exchange random nonces (`client_random`, `server_random`). |
| **Authentication & Key‑exchange** | – (optional) `Certificate` (if client auth) <br> – `ClientKeyExchange` | `Certificate` (server) <br> `ServerKeyExchange` (if required, e.g. DH/ECDHE) <br> `CertificateRequest` (optional) <br> `ServerHelloDone` | • Server proves identity (certificate signed by a trusted CA). <br> • Both sides contribute to a *pre‑master secret* (e.g. RSA‑encrypted secret, DH public values, or PSK). |
| **Key derivation** | – | – | Both sides compute the **master secret**:  

\[
\text{master\_secret}= \text{PRF}\bigl(\text{pre\_master\_secret},
\; \text{"master secret"},
\; \text{client\_random} \parallel \text{server\_random}\bigr)
\]

The PRF is a HMAC‑based function (TLS 1.2) or HKDF‑based (TLS 1.3). |
| **Finished** | `ChangeCipherSpec` <br> `Finished` | `ChangeCipherSpec` <br> `Finished` | Switch to the newly derived keys and send a MAC of all handshake traffic so far (verifies that the handshake was not tampered with). |

*Key points*  

* The handshake **authenticates** the server (and optionally the client) by verifying the certificate chain.  
* The exchange of a **pre‑master secret** (via RSA, DH, ECDHE, or PSK) provides **confidentiality** of the master secret and, when using (EC)DHE, also **forward secrecy**.  
* After the `Finished` messages both peers have **identical key material** (encryption keys, MAC keys, IVs) derived from the master secret, the nonces, and the selected cipher suite.  

---

## 2.  High‑level view of the **TLS Record Protocol**  

The Record Protocol is the **data‑transfer layer** that protects all application data (including the handshake messages themselves) after the handshake has finished.  Its responsibilities are:

1. **Fragmentation** – Split the plaintext into fragments ≤ 2¹⁴ bytes.  
2. **Optional compression** – Apply the negotiated compression algorithm (rarely used today).  
3. **Message authentication** – Compute a MAC (or AEAD tag) over the fragment, its sequence number, content type and length.  
4. **Encryption** – Encrypt the MAC‑appended fragment with the negotiated symmetric algorithm (e.g. AES‑GCM, ChaCha20‑Poly1305).  
5. **Record framing** – Prefix the encrypted payload with a 5‑byte header:  

```
struct {
    uint8  ContentType;   // 20=change_cipher_spec, 21=alert,
                         // 22=handshake, 23=application_data
    uint16 ProtocolVersion;
    uint16 Length;        // length of encrypted fragment
} TLSPlaintext;
```

The resulting **TLSCiphertext** is sent over the transport.  The receiver reverses the steps, checks the MAC (or AEAD tag) and sequence number, then reassembles the original plaintext.

*Key security properties*  

* **Confidentiality** – Symmetric encryption with keys derived from the master secret.  
* **Integrity & authenticity** – MAC or AEAD tag bound to a monotonically increasing sequence number prevents replay and tampering.  
* **Ordering** – Sequence numbers enforce implicit ordering; out‑of‑order or duplicated records are rejected.  

---

## 3.  Interaction between Handshake and Record Protocols  

1. **Handshake messages are carried inside records.**  
   *During the handshake the `ContentType` field of each record is set to **22 (handshake)**.  The Record Protocol therefore *encapsulates* the handshake messages exactly as it would any other payload.*  

2. **Initial records are in clear‑text (or use a provisional cipher).**  
   *Before any keys are derived, both sides use the “null” cipher suite: no encryption, MAC = HMAC over the handshake data.  This allows the handshake to be exchanged safely because the MAC authenticates each fragment.*  

3. **Key material derived by the handshake is handed over to the record layer.**  
   *When the `ChangeCipherSpec` message is sent, both parties switch the record layer from the null cipher to the newly negotiated suite and start using the keys derived from the master secret.*  

4. **The `Finished` messages are the first records protected by the new keys.**  
   *The `Finished` handshake messages are also carried in records (type 22) but now encrypted and MACed with the freshly derived keys.  Successful verification of the peer’s `Finished` confirms that the key‑exchange and key‑derivation steps were not tampered with, completing the handshake.*  

5. **After the handshake, only the record protocol is used for application data.**  
   *Subsequent traffic uses `ContentType` 23 (application_data).  The record layer continues to provide confidentiality, integrity, and ordering for the rest of the TLS session, using the same keys until a renegotiation or session termination occurs.*  

In summary, the **TLS Handshake** is *responsible for* establishing **who you are talking to** and *what cryptographic primitives* will protect the connection.  The **TLS Record Protocol** is *responsible for* actually **protecting every byte** that traverses the connection, both during the handshake (using provisional keys) and after it (using the negotiated keys).  Their tight coupling—handshake messages encapsulated in records, and the record layer switching to the newly derived keys exactly at the point indicated by the handshake—ensures a seamless transition from unauthenticated negotiation to a fully authenticated, confidential, and integrity‑protected channel.
