# Question C — TLS Cipher Suite Negotiation (4 points)

## 1. What Cipher Suite Negotiation Accomplishes

Cipher suite negotiation is the process by which a TLS client and server **mutually agree on a single cryptographic suite** from a set of offered and acceptable options. This suite defines all the symmetric-key algorithms that will be used for the remainder of the connection, including:

- **Key exchange algorithm** — How the shared secret is established (e.g., `(ec)DHE`, `RSA`, `PSK`)
- **Authentication algorithm** — How the server (and optionally client) proves its identity (e.g., `RSA`, `ECDSA`, `DSA`, `EdDSA`)
- **Bulk encryption cipher** — How application data is encrypted (e.g., `AES_128_GCM`, `AES_256_GCM`, `ChaCha20_Poly1305`, `AES_128_CBC`)
- **Pseudorandom function (PRF) / key derivation** — How traffic keys are derived from the master secret (e.g., `TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256` uses SHA-256)
- **Message authentication / integrity** — How data integrity is ensured (in TLS 1.3 this is folded into the AEAD cipher; in TLS 1.2 this is a separate MAC algorithm such as `SHA256` or `SHA384`)

A cipher suite name encodes all of these choices into a single 2-byte identifier (e.g., `0x1301` = `TLS_AES_128_GCM_SHA256` in TLS 1.3, `0xC030` = `ECDHE_RSA_WITH_AES_128_GCM_SHA256` in TLS 1.2).

In essence, cipher suite negotiation **selects the single cryptographic policy for the session**, determining every symmetric primitive that both sides will use for the rest of the connection.

---

## 2. Why Cipher Suite Negotiation Is Important

### 2.1 Interoperability Across Diverse Endpoints

TLS must work across a vast heterogeneity of implementations:

- **Different cryptographic capabilities**: An older embedded device may only support AES-128-CBC, while a modern server supports AES-256-GCM and ChaCha20-Poly1305.
- **Different legal/regulatory constraints**: Some countries restrict the use of certain key lengths or prohibit specific algorithms. Negotiation lets each endpoint advertise only what it is permitted to use.
- **Different performance requirements**: A mobile device on a 3G connection benefits from lightweight AEAD ciphers like ChaCha20-Poly1305; a data-center server can handle expensive AES-GCM with hardware acceleration.

Without negotiation, every TLS implementation would need to support every possible cipher, increasing attack surface, memory footprint, and implementation complexity.

### 2.2 Security Policy Enforcement

Negotiation allows each party to **enforce its own security policy**:

- The server can refuse to connect with weak ciphers (e.g., disable RC4, 3DES, or export-grade ciphers).
- The client can insist on forward secrecy by offering only DHE-based suites.
- Either party can refuse connections that use algorithms it considers broken or deprecated.

This ensures that both parties are comfortable with the cryptographic strength of the session.

### 2.3 Graceful Degradation Under Capability Mismatch

If two endpoints share only a single cipher suite in common (e.g., both only support `TLS_AES_128_GCM_SHA256`), negotiation finds that single common ground. If there is **no common cipher suite**, the handshake fails — and this is the correct behavior, because it would be unsafe to proceed without mutual agreement on a shared cryptographic policy.

### 2.4 Forward-Looking Cryptographic Upgrades

As cryptanalysis progresses, algorithms are declassified:

- MD5 and SHA-1 are deprecated for MAC / PRF usage.
- RC4 and 3DES are broken.
- Static RSA key transport is abandoned in favor of (ec)DHE.
- CBC-mode ciphers are removed in TLS 1.3.

Negotiation provides a clean mechanism for **gradual transition**: older endpoints drop weak suites from their lists, while newer endpoints continue to support legacy suites until all peers upgrade. In TLS 1.3, this is even more dramatic — only five AEAD ciphers are allowed, reflecting the current consensus on strong, well-analyzed algorithms.

---

## 3. The Mechanism of Cipher Suite Negotiation

Cipher suite negotiation is performed by having each endpoint **explicitly advertise its capabilities** and then selecting from the intersection.

### 3.1 TLS 1.2 Mechanism

#### Step 1: Client Hello — Client Offers Cipher Suites

The client sends a `ClientHello` message containing:

- **`cipher_suites`**: A list of 2-byte cipher suite identifiers, ordered by the client's preference (strongest / most-preferred first).

```
uint16 cipher_suites;   // length = 2 × N for N offered suites
```

For example:
```
Cipher Suites (length = 30):
  0xC02C  ECDHE_ECDSA_WITH_AES_256_GCM_SHA384
  0xC02F  ECDHE_RSA_WITH_AES_256_GCM_SHA384
  0x1302  TLS_AES_256_GCM_SHA384         (for compatibility with TLS 1.3)
  0x1301  TLS_AES_128_GCM_SHA256
  0xC013  ECDHE_RSA_WITH_AES_128_CBC_SHA256
  0x009E  DHE_RSA_WITH_AES_128_GCM_SHA256
  ...
  0x002F  DES-CBC3-SHA                  (legacy, for old peers)
```

#### Step 2: Server Hello — Server Selects One

The server examines the client's list and selects the **first cipher suite** from the client's list that appears in its own list of acceptable suites. It returns this single selected suite:

```
CipherSuite cipher_suite;   // exactly 1 value
```

For example:
```
Cipher Suite: 0xC02C  ECDHE_ECDSA_WITH_AES_256_GCM_SHA384
```

**Selection rule**: The server picks the highest-preferred (first in the client's list) suite that it supports. This respects the client's preference ordering while ensuring the server only uses suites it can handle.

#### Step 3: Implicit Agreement on PRF and Hash

In TLS 1.2, the PRF hash is implicitly determined by the cipher suite name (e.g., `SHA256` in `AES_128_GCM_SHA256`). There is no separate negotiation of the hash algorithm — the cipher suite name encodes it.

#### Step 4: Extension-Based Negotiation (Additional Parameters)

Many parameters that complement the cipher suite are negotiated via extensions in `ClientHello` / `ServerHello`:

- **`supported_versions`** — Tells the server which TLS versions the client supports. In TLS 1.3, this affects which cipher suites are relevant.
- **`supported_groups`** — Named curves or groups for (ec)DHE key exchange.
- **`key_share`** — Actual DH public values for key exchange.
- **`signature_algorithms`** — Which hash + signature combinations the client accepts for certificate verification.
- **`supported_activesignaturealgorithms`** (TLS 1.3) — Fine-grained signature algorithm preferences.

These extensions refine the negotiation but do not change the fact that the **cipher suite field** is the primary selector.

### 3.2 TLS 1.3 Mechanism

TLS 1.3 streamlines cipher suite negotiation because the protocol itself constrains the allowed algorithms. The five permitted cipher suites are:

| Cipher Suite | Key Exchange | Authentication | AEAD Cipher | Hash |
|---|---|---|---|---|
| `TLS_AES_256_GCM_SHA384` | (ec)DHE | RSA/ECDSA/EdDSA | AES-256-GCM | SHA-384 |
| `TLS_AES_128_GCM_SHA256` | (ec)DHE | RSA/ECDSA/EdDSA | AES-128-GCM | SHA-256 |
| `TLS_CHACHA20_POLY1305_SHA256` | (ec)DHE | RSA/ECDSA/EdDSA | ChaCha20-Poly1305 | SHA-256 |
| `TLS_AES_128_CCM_SHA256` | (ec)DHE | RSA/ECDSA/EdDSA | AES-128-CCM | SHA-256 |
| `TLS_AES_128_CCM_8_SHA256` | (ec)DHE | RSA/ECDSA/EdDSA | AES-128-CCM-8 | SHA-256 |

All TLS 1.3 suites:
- Use (ec)DHE key exchange (mandatory — perfect forward secrecy).
- Use AEAD encryption (no separate MAC).
- Use SHA-256 or SHA-384 for the PRF.

#### Key Difference: The `key_share` Extension Drives the Key Exchange

In TLS 1.3, the actual DH parameters are sent in the `key_share` extension of `ClientHello`:

```
struct {
    KeyShareEntry client_shares<1..2^16-1>;
} KeyShareClientHello;

struct {
    KeyExchangeAlgorithm group;
    opaque key_exchange<1..2^16-1>;
} KeyShareEntry;
```

The client sends **its preferred groups with pre-generated key shares** (e.g., X25519, secp256r1, secp384r1). The server selects the **first group** from the client's `key_share` list that it supports, and responds with its own key share in `ServerHello`.

This means the server's choice of `cipher_suite` and the client's choice of group in `key_share` must be **consistent**: the server cannot select a suite that requires a group it does not support (and that the client did not offer).

#### Steps of TLS 1.3 Negotiation

1. **`ClientHello`**:
   - `cipher_suites`: Client's preferred list from the five TLS 1.3 suites (or a mix with TLS 1.2 suites for compatibility — see below).
   - `supported_versions`: Lists TLS 1.3, then TLS 1.2, etc.
   - `key_share`: List of (group, public key) pairs.
   - `signature_algorithms`: Preferred signature algorithms for certificate verification.

2. **`ServerHello`**:
   - `cipher_suite`: The single selected cipher suite.
   - `supported_versions`: TLS 1.3.
   - `key_share`: The server's selected group and its own public key.

3. **Post-`ServerHello`**: All subsequent handshake messages (EncryptedExtensions, Certificate, CertificateVerify, Finished) are encrypted with the keys derived from the selected cipher suite's algorithms.

### 3.3 TLS 1.3 and TLS 1.2 Compatibility (Mixed Mode)

A TLS 1.3 server that wishes to interoperate with TLS 1.2 clients includes TLS 1.2 cipher suites in its `ClientHello.cipher_suites` list (sent by the client). If the server sees `supported_versions = {TLS 1.3, TLS 1.2}`, it must decide which protocol version to use:

- **If it selects TLS 1.3** (by responding with `supported_versions = TLS 1.3`), it uses the TLS 1.3 cipher suite negotiation (key_share extension).
- **If it selects TLS 1.2** (by responding with `supported_versions = TLS 1.2`), it falls back to TLS 1.2 negotiation, using the traditional `cipher_suite` selection.

This compatibility mechanism is imperfect: the server has no way of knowing whether the client will prefer TLS 1.3 unless the client also signals its TLS 1.3 preference. The server must make a guess, which is why the TLS 1.3 specification recommends servers prefer TLS 1.3 when the client signals support for it.

### 3.4 The Selection Algorithm (Pseudocode)

The server's selection logic can be summarized as:

```
for each suite in client.cipher_suites:      // iterate in client preference order
    if suite in server.accepted_suites:     // server only uses suites it supports
        if key_share_group_supported(suite, client.key_share):
            selected_suite = suite
            selected_group = extract_group(suite)
            break
if no suite is selected:
    send Alert(handshake_failure)
    close connection
```

---

## 4. Security Considerations in Cipher Suite Negotiation

### 4.1 Downgrade Attacks

An active attacker could strip cipher suites from the `ClientHello.cipher_suites` list, forcing the client and server to negotiate a weaker suite. This is why:

- In TLS 1.2, the handshake transcript (including the original `ClientHello`) is bound into the `Finished` messages, so any modification is detected.
- In TLS 1.3, the transcript is hashed and used to derive all traffic keys, and the `Finished` message includes a MAC over this transcript. A modified handshake results in wrong keys, causing decryption failure.
- The `supported_versions` extension includes a **downgrade signal** (e.g., the `TLS_1_2_DOWNGRADE_SENTINEL` marker in TLS 1.3) that is included in the handshake transcript hash. If a TLS 1.3 session falls back to TLS 1.2, this marker is present and the server can detect whether the downgrade was legitimate or attacker-induced.

### 4.2 Preference Ordering Is Client-Driven, Not Server-Enforced

The client lists suites in its preferred order, and the server picks the highest-preferred compatible one. This means **the client has significant influence** over which suite is selected. A malicious client could:

- Offer only weak suites, forcing the server to accept a weak cipher (if the server does not properly filter).
- Omit strong suites, preventing their use even if the server supports them.

Therefore, the server **must** enforce its own security policy by only accepting suites that meet its minimum security requirements.

### 4.3 Algorithm Independence

Each component of a cipher suite is independent. For example:

- A suite like `ECDHE_RSA_WITH_AES_128_GCM_SHA256` uses ECDHE for key exchange, RSA for authentication, AES-128-GCM for encryption, and SHA-256 for the PRF.
- An attacker who can break RSA signatures does not compromise the confidentiality of the session, because ECDHE provides forward secrecy and AES-128-GCM is unaffected by signature weaknesses.

This independence is a deliberate design property of the cipher suite taxonomy: breaking one component does not compromise the entire session.

---

## 5. Summary

| Aspect | Description |
|---|---|
| **What** | Mutual agreement on a single cryptographic suite defining key exchange, authentication, encryption, and integrity algorithms. |
| **Why** | Enables interoperability across diverse endpoints, enforces security policies, allows graceful degradation, and supports cryptographic evolution. |
| **How (TLS 1.2)** | Client sends `cipher_suites` list in `ClientHello`; server selects the first supported suite and returns it in `ServerHello`. |
| **How (TLS 1.3)** | Client sends `cipher_suites` list + `key_share` extension; server selects the first compatible suite and group. |
| **Security** | Downgrade attacks are mitigated by transcript-binding in `Finished` messages and the `supported_versions` downgrade sentinel. |
