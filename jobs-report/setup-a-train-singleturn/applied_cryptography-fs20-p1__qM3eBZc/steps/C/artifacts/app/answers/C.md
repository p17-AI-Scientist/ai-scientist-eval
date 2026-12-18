**Answer – Question C**

A **nonce** (number used once) is a value that is required to be *unique* for each execution of a cryptographic primitive (e.g., encryption, MAC, signature).  Formally, for a given key \(K\) and algorithm \(\mathcal{A}\), a nonce \(N\) must satisfy  

\[
\forall\; i\neq j:\; N_i \neq N_j
\]

with overwhelming probability (or with absolute certainty when the nonce is generated deterministically, e.g., by a counter).  The nonce does **not** need to be secret; its security guarantee comes solely from its novelty.

---

### Why developers like nonce‑based schemes  

| Reason | Explanation |
|--------|-------------|
| **Prevention of replay attacks** | If a fresh nonce is included in each message, an adversary who simply re‑sends a previously observed transcript will be detected because the verifier will have already processed that nonce. |
| **Deterministic construction, no randomness needed** | Many symmetric primitives (e.g., AES‑CTR, GCM, or a PRF‑based MAC) become secure simply by XOR‑ing a counter‑derived nonce with the key.  The implementation can avoid costly or error‑prone random‑number generation. |
| **Simpler security proofs** | For many schemes (e.g., encrypt‑then‑MAC, authenticated encryption with associated data), the security definition assumes a *fresh* nonce for each query.  This reduces the adversary’s ability to create collisions and makes the reduction to underlying primitives (PRFs, PRPs) cleaner. |
| **Stateless protocols** | When the nonce is generated locally (e.g., a client‑side counter) the server does not need to keep per‑session state; it only needs to verify that the received nonce has not been used before, which can be done with a simple replay‑cache. |
| **Performance** | In hardware or high‑throughput software, deterministic nonces (counters) can be incremented in constant time, avoiding the latency of entropy collection. |
| **Interoperability** | Many standards (TLS 1.2/1.3, IPSec, QUIC) prescribe nonce‑based constructions; using the prescribed pattern guarantees compatibility with existing libraries and devices. |

In summary, a nonce is a *fresh* (unique) value attached to each cryptographic operation.  Its freshness guarantees that each instance of the primitive is independent of all previous ones, which thwarts replay and collision attacks while allowing implementations to be simple, fast, and easier to reason about formally.  Consequently, developers find nonce‑based designs attractive because they provide strong security guarantees with minimal overhead and implementation complexity.
