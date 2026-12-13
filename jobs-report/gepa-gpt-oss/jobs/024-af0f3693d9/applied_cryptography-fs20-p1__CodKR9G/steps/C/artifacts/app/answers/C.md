# Problem 1 – Question C

**Nonce in cryptography**

A *nonce* (number used once) is a value that is required to be unique for each execution of a cryptographic primitive.  Formally, for a given key \(K\) and a given algorithm, a nonce \(N\) must satisfy:

1. **Freshness/uniqueness** – For any two distinct protocol runs (or two distinct messages) the associated nonces are different with overwhelming probability.  In many constructions the requirement is *strict* uniqueness (no reuse at all), while in others it is *probabilistic* uniqueness (the probability of a collision is negligible).
2. **Publicness** – A nonce is typically transmitted in clear; it is not a secret value.  Its security effect comes from the fact that it changes the input to the underlying primitive, preventing the same key‑message pair from being processed twice.

---

**Why developers find nonce‑based schemes attractive**

| Reason | Explanation |
|---|---|
| **Simplicity of implementation** | Adding a nonce often amounts to concatenating a counter, a timestamp, or a random value to the message before applying the primitive (e.g., `Tag = F(K, N‖M)`).  No additional key material or complex key‑derivation functions are needed.
| **Statelessness** | In many protocols the server does **not** need to store per‑session state if the nonce is self‑contained (e.g., a counter encoded in the message).  Verification can be performed by recomputing the same function with the received nonce.
| **Replay‑attack protection** | Because each nonce is unique, an adversary cannot reuse a previously observed ciphertext/tag/message without being detected; the verification algorithm will reject a repeated nonce‑message pair.
| **Performance** | Nonce‑based constructions often avoid the extra round‑trip or MAC computation required by challenge‑response protocols.  A single hash or PRF evaluation suffices, which is computationally cheap.
| **Composability** | Nonces can be used as inputs to a wide range of primitives (encryption, MACs, digital signatures, key‑exchange).  This uniform pattern lets developers reuse code and libraries across different security goals.
| **Compatibility with existing APIs** | Many cryptographic libraries expose simple APIs such as `encrypt(key, nonce, plaintext)` or `mac(key, nonce, data)`.  Developers can plug a nonce into these calls without modifying the underlying algorithm.
| **Deterministic yet unique output** | When the nonce is deterministic (e.g., a counter), the same plaintext always yields the same ciphertext/tag for a given key, which can simplify debugging and testing while still guaranteeing uniqueness.

---

**Summary**

A nonce is a public, unique value that is combined with a secret key and the message before applying a cryptographic primitive.  Its primary security role is to guarantee that the same key is never used on the same data twice, thereby preventing replay attacks and collapsing of security reductions (e.g., turning a PRF into a strong MAC).  Developers favor nonce‑based schemes because they are easy to implement, require little or no extra state, give strong replay‑protection, and integrate cleanly with existing cryptographic APIs, all while incurring minimal computational overhead.