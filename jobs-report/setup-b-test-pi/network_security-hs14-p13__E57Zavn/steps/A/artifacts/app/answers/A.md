# Question A: Authentication — Weak vs. Strong

## 1. Definitions

**Authentication** is the process of verifying that a claimed identity is genuine. In cryptographic and network-security terms, it means proving — to a verifier (server, protocol peer, or system) — that you are who you say you are.

---

## 2. Weak Authentication

### Definition
**Weak authentication** relies on a single factor that is either **static** (unchanging), **easily guessable**, **transmitted in cleartext**, or **vulnerable to replay, guessing, or offline brute-force attacks**. An attacker who intercepts or compromises the authenticator can impersonate the legitimate party without further difficulty.

### Key Characteristics
- **Single factor**: Typically only *something you know* (e.g., a password or PIN).
- **No mutual authentication**: Often only one side proves its identity; the other is trusted implicitly.
- **Vulnerable to common attacks**: Dictionary/brute-force, replay, credential stuffing, or eavesdropping.
- **No protection against offline attacks**: If the hash or challenge-response transcript is captured, an attacker can try millions of guesses offline.

### Example: Password-Only Login (e.g., unencrypted HTTP Basic Auth)

A user sends their username and password in cleartext (or with only base64 encoding, which provides **no cryptographic protection**) over a TCP connection:

```
Authorization: Basic <base64(username:password)>
```

**Why this is weak:**

1. **Eavesdropping**: An attacker on the network captures the credentials and logs in as the user.
2. **Replay**: The captured base64 string can be replayed on any connection (no nonce/timestamp).
3. **No server authentication**: The client cannot verify the server's identity, so it may fall prey to a man-in-the-middle (MITM) attack.
4. **Offline guessing**: If password hashes are later obtained from the server, an attacker can perform offline brute-force attacks.

---

## 3. Strong Authentication

### Definition
**Strong authentication** requires **multiple independent factors** (at least two of: *something you know*, *something you have*, *something you are*) and employs **cryptographic protocols** that protect against eavesdropping, replay, and offline attacks. It often includes **mutual authentication** and forward secrecy.

### Key Characteristics
- **Multi-factor (MFA)**: Combines two or more distinct factors, so compromising one is insufficient.
- **Challenge-response or key-exchange protocols**: Protocols like EAP-TLS, Kerberos, or FIDO2 WebAuthn ensure that each authentication session uses fresh, cryptographically bound nonces or ephemeral keys.
- **Mutual authentication**: Both parties verify each other's identities.
- **Resistance to attacks**: Protected against eavesdropping, replay, MITM, and offline dictionary attacks (due to use of salts, key stretching, and interactive challenge-response).
- **Often includes forward secrecy**: Compromise of long-term keys does not compromise past sessions.

### Example: Smart Card + PIN (Two-Factor Authentication via EAP-TLS or FIDO2)

A user inserts a **smart card** (contains a private key and certificate) and enters a **PIN** to unlock it. The authentication protocol (e.g., EAP-TLS) then proceeds:

1. The server sends a **random nonce** to the client.
2. The client (smart card) signs the nonce with the private key (PIN unlocks the key on the card).
3. The server verifies the signature using the client's certificate and its own certificate to authenticate back.

**Why this is strong:**

1. **Two factors**: The smart card (*something you have*) and the PIN (*something you know*). An attacker who steals the card cannot authenticate without the PIN, and an attacker who guesses the PIN cannot authenticate without the card.
2. **Replay protection**: Each session uses a fresh nonce; captured transcripts are useless.
3. **Mutual authentication**: Both client and server prove identity via certificates and signatures.
4. **Offline attacks are infeasible**: The private key never leaves the smart card. An attacker who captures the transcript cannot sign future nonces without the card.
5. **No password to brute-force**: No shared secret is transmitted or stored server-side in a recoverable form.

---

## 4. Summary Comparison

| Property                     | Weak Authentication                          | Strong Authentication                         |
|------------------------------|-----------------------------------------------|-----------------------------------------------|
| **Factors**                  | Single (usually *something you know*)         | Multiple (e.g., *have* + *know*)              |
| **Protocol**                 | Cleartext or simple challenge-response         | Cryptographic (TLS, EAP-TLS, Kerberos, etc.)  |
| **Replay protection**        | Usually absent                                 | Built-in (nonces, timestamps, counters)       |
| **Mutual authentication**    | Rare                                           | Standard                                      |
| **Offline brute-force**      | Possible                                       | Prevented (key never transmitted)             |
| **MITM resistance**          | Weak or none                                   | Strong (certificate-based or mutual proof)    |
| **Example**                  | HTTP Basic Auth with plain password            | EAP-TLS with smart card + PIN                 |

---

## 5. Formal Criterion (Kuhn & Perrig, 2005)

A formal framework for assessing authentication strength classifies an authenticator based on its resistance to:

1. **Eavesdropping** — Can the attacker learn the authenticator by listening?
2. **Interception** — Can the attacker prevent the legitimate exchange and inject their own?
3. **Offline guessing** — Can the attacker test guesses without interacting with the protocol?
4. **Replay** — Can the attacker reuse a previously valid authenticator?

**Weak authentication** fails at least one of these criteria. **Strong authentication** is designed to satisfy all four.
