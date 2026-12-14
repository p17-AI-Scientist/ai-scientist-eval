# Problem 4 – Question C  

## Cipher‑Suite Negotiation in the TLS Handshake  

### 1.  What the feature **accomplishes**  

A *cipher suite* in TLS is a tuple that specifies  

| Component | Example |
|-----------|---------|
| Key‑exchange algorithm | `ECDHE`, `RSA`, `PSK` |
| Authentication method | `ECDSA`, `RSA`, none (PSK) |
| Symmetric encryption algorithm & mode | `AES_128_GCM`, `CHACHA20_POLY1305` |
| MAC / PRF hash function (TLS 1.2) | `SHA256`, `SHA384` |

The negotiation of a cipher suite **selects** a concrete set of cryptographic primitives that will be used for the rest of the connection.  Concretely it determines:

1. **How the shared secret (pre‑master secret) is created** – e.g. an ephemeral Diffie–Hellman exchange vs. RSA‑encrypted secret.  
2. **Which authentication credentials are required** – e.g. RSA certificates vs. ECDSA certificates.  
3. **Which bulk‑encryption algorithm protects the TLS records** – e.g. AES‑GCM (providing confidentiality + integrity) or ChaCha20‑Poly1305.  
4. **Which hash function underlies the PRF/HKDF** – influencing the security level of derived keys.  

Thus cipher‑suite negotiation **defines the entire cryptographic “policy”** for the session.

---

### 2.  Why it is **important**  

| Reason | Explanation |
|--------|-------------|
| **Algorithm agility** – Allows the protocol to evolve.** | New algorithms (e.g., post‑quantum KEMs, newer AEAD ciphers) can be introduced as additional suites without breaking older implementations. |
| **Interoperability** – Different implementations support different subsets.** | By exchanging lists of supported suites, two endpoints can find a common intersection, guaranteeing that they can actually communicate. |
| **Security posture control** – Prevents forced use of weak primitives.** | Each side can omit deprecated suites (e.g., `TLS_RSA_WITH_3DES_EDE_CBC_SHA`) from its list, thereby forcing the peer to use only acceptable algorithms. |
| **Performance optimisation** – Allows parties to pick suites best suited to their hardware.** | For example, a server may prefer `CHACHA20_POLY1305` for devices lacking AES‑NI, while a client with AES‑NI may list AES‑GCM first. |
| **Compliance & policy enforcement** – Organizations may mandate certain algorithms (FIPS‑140, GDPR, etc.).** | By configuring the allowed suite list, an implementation can guarantee compliance with such policies. |
| **Forward secrecy guarantee** – Selecting a suite that includes an *ephemeral* key‑exchange (e.g., `ECDHE`) gives FS; a suite lacking it (e.g., plain RSA) does not.** | Negotiation lets both sides agree on a security level they both accept. |

Without negotiation, a single hard‑wired suite would either be insecure for some deployments (if it were weak) or unusable for others (if it required hardware not available).  Negotiation therefore provides **flexibility** while preserving **security**.

---

### 3.  Mechanism by which negotiation is performed  

#### 3.1  Message‑level exchange  

1. **ClientHello** (`client → server`)  
   - Contains a **CipherSuites** field: an ordered vector of 16‑bit identifiers (`{CS_1, CS_2, …, CS_n}`) that the client *supports* and *prefers* (most‑preferred first).  
   - The list may be long (up to 2⁸‑1 entries) and can include both TLS 1.2 and TLS 1.3 suites (TLS 1.3 suites are distinguished by a special high‑order bit pattern).  

2. **ServerHello** (`server → client`)  
   - Contains a **CipherSuite** field (single 16‑bit value) that the server **selects** from the intersection of its own supported list and the client’s list.  
   - The chosen suite is the one the server prefers *most* among those advertised by the client (subject to server policy).  

> In TLS 1.3 the server may also send a **"supported_versions"** extension, but the cipher‑suite selection mechanism remains the same: the server replies with exactly one suite.

#### 3.2  Formal description  

Let  

- `C = (c₁, c₂, …, c_m)` be the client’s ordered set of advertised suites.  
- `S = {s₁, …, s_k}` be the server’s set of suites it is willing to use (unordered, but with an internal preference order).  

The server computes  

\[
I = C \cap S \quad\text{(set‑theoretic intersection)}
\]

If `I = ∅` the server must abort the handshake with an *handshake_failure* (or *protocol_version*) alert, because no common suite exists.

Otherwise the server selects  

\[
c^\* = \arg\min_{c\in I} \text{position}(c, C)
\]

i.e. the suite with the smallest index in `C` (the client’s most‑preferred suite that the server also supports).  

The chosen suite `c*` is placed in the ServerHello and is thereafter *binding* for the whole connection.

#### 3.3  Binding the selected suite to the session  

The selected suite becomes part of the **handshake transcript**.  Later, when the client and server compute their **Finished** MACs, the transcript—including the ServerHello’s cipher‑suite field—is authenticated.  Consequently, an attacker cannot later change the suite without causing the Finished verification to fail.  

In TLS 1.3 the suite is additionally *cryptographically bound* to the early‑handshake secret via the HKDF‑Expand‑Label function that derives the handshake traffic keys; any modification of the suite would alter the traffic keys and make decryption impossible.

#### 3.4  Interaction with other extensions  

- **SignatureAlgorithms**: The server can reject suites that require a signature algorithm not present in the client’s advertised list.  
- **SupportedGroups / KeyShare**: If the chosen suite mandates an ECDHE key‑exchange, the server must also select a compatible group (e.g., `x25519`) that appears in both the client’s `supported_groups` and the server’s own list.  
- **TLS_FALLBACK_SCSV**: A special suite value that, when present, signals that the client is intentionally falling back to an older version; the server must abort if the selected version is lower than the highest mutually supported one, preventing downgrade attacks.

---

### 4.  Summary  

- **Cipher‑suite negotiation** selects the exact cryptographic algorithms (key‑exchange, authentication, symmetric encryption, hash) that will be used for the TLS session.  
- It is essential for **security (preventing weak algorithms), compatibility (ensuring both ends can talk), performance (choosing the fastest supported suite), and policy compliance**.  
- The mechanism is a **two‑step exchange**: the client advertises an ordered list in *ClientHello*; the server picks a single suite from the intersection and returns it in *ServerHello*.  The chosen suite is then *cryptographically bound* to the handshake transcript, guaranteeing that any later alteration is detected.  

Consequently, cipher‑suite negotiation is a cornerstone of TLS’s **algorithm agility** and **robust security guarantees**.
