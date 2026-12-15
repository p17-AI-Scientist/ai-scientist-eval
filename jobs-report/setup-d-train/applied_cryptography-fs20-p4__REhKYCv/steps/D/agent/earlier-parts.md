# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 3

## Question C (4 points)

The TLS Handshake Protocol has cipher suite negotiation as a feature. Explain what this feature accomplishes, why it is important, and the mechanism by which it is performed in TLS.

## How to submit

Write your complete answer to `/app/answers/C.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 3

# TLS Cipher Suite Negotiation

**Question C (4 points)** – *The TLS Handshake Protocol has cipher suite negotiation as a feature. Explain what this feature accomplishes, why it is important, and the mechanism by which it is performed in TLS.*

---

## 1. What the feature accomplishes

Cipher‑suite negotiation is the process by which the client and server **agree on a single, mutually‑supported set of cryptographic algorithms** that will be used for the rest of the TLS session.  A *cipher suite* (e.g., `TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256`) bundles together:

1. **Key‑exchange algorithm** – how the premaster secret is established (e.g., RSA, Diffie‑Hellman, ECDHE).
2. **Authentication algorithm** – which certificate key type is used to prove identity (e.g., RSA, ECDSA).
3. **Bulk‑encryption algorithm** – the symmetric cipher for record protection (e.g., AES‑GCM, ChaCha20‑Poly1305).
4. **Message‑authentication / hash algorithm** – the PRF or MAC construction (e.g., SHA‑256).
5. **Optional extensions** – such as whether the suite supports TLS 1.3‑style early data.

By selecting exactly one suite, the two parties obtain a **complete, unambiguous security configuration** that covers confidentiality, integrity, and authentication for the session.

## 2. Why it is important

| Reason | Explanation |
|--------|-------------|
| **Interoperability** | Different implementations support different subsets of algorithms. Negotiation guarantees that both sides can actually run the chosen suite.
| **Security posture** | Clients can prefer modern, strong suites (e.g., ECDHE + AES‑GCM) and de‑prioritise or forbid weak, broken algorithms (e.g., RSA‑PKCS1‑v1.5, CBC‑MAC). This lets deployments phase out insecure primitives without breaking older peers.
| **Performance optimisation** | Some suites are computationally cheaper (e.g., ChaCha20‑Poly1305 on ARM) while still providing the required security level. Negotiation lets the parties pick the suite that best matches their hardware and latency constraints.
| **Policy compliance** | Organisations often have compliance requirements (e.g., FIPS‑validated algorithms). By exposing the list of supported suites, a server can enforce policy by refusing unsupported ones.
| **Future‑proofing** | New cipher suites are added in later TLS versions. Negotiation allows a client to take advantage of these advances when the server also supports them, without needing a new protocol version.

In short, cipher‑suite negotiation is the **foundation of TLS’s flexible, configurable security model**.

## 3. Mechanism in the TLS handshake

The negotiation happens **during the first two handshake messages**: `ClientHello` and `ServerHello`.

### 3.1 ClientHello

1. The client sends a `ClientHello` record (handshake type `client_hello`).
2. Among many fields, it includes a **list of cipher suites** ordered by the client’s preference.  The list is a vector of 2‑byte identifiers, e.g., `0x1301` for `TLS_AES_128_GCM_SHA256`.
3. The client may also send extensions such as `supported_versions` and `signature_algorithms` that further constrain the negotiation.

### 3.2 ServerHello

1. The server receives the `ClientHello` and examines the offered list.
2. It selects **the first cipher suite from the client list that it also implements and that satisfies any server‑side policy**.
3. The chosen suite’s identifier is placed in the `cipher_suite` field of the `ServerHello` record (handshake type `server_hello`).
4. The server also echoes the selected protocol version and may include extensions (e.g., key‑share for TLS 1.3).

### 3.3 Post‑negotiation usage

* After `ServerHello` (and possibly after a `HelloRetryRequest` in TLS 1.3), both parties **derive the master secret** (or early/application secrets) using the key‑exchange method of the selected suite.
* The derived keys are then used by the Record Layer to **protect all subsequent records** (handshake, application data, alerts) with the encryption and MAC algorithms specified by the suite.
* If the negotiation fails (no common suite), the server aborts with a fatal `handshake_failure` alert.

### 3.4 Example (TLS 1.2) – concrete flow

```
ClientHello → {cipher_suites = [TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384,
                               TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256,
                               TLS_RSA_WITH_AES_128_CBC_SHA]}

ServerHello ← {cipher_suite = TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256}
```
The server chose the second entry because it supports the ECDHE key‑exchange, RSA authentication, AES‑128‑GCM encryption, and SHA‑256 MAC.  From this point onward, the handshake and the data channel use those exact algorithms.

## 4. Summary of the feature

* **Accomplishment** – a mutually‑agreed, complete set of cryptographic algorithms for the session.
* **Importance** – ensures interoperability, enforces security policies, optimises performance, and enables gradual migration to stronger algorithms.
* **Mechanism** – the client advertises a prioritized list of suites in `ClientHello`; the server selects the first acceptable suite and indicates its choice in `ServerHello`.  That choice drives key‑exchange, authentication, encryption, and MAC operations for the rest of the TLS connection.

---
*Prepared for the exam question C (4 points).*
