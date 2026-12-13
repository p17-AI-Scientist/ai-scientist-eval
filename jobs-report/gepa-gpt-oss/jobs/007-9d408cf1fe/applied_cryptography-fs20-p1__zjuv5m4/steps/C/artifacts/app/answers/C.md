# Problem 1 – Question C

**Nonce definition.**  In cryptography a *nonce* (number used once) is a value that is required to be **unique** for each execution of a primitive (encryption, MAC, signature, key‑exchange, etc.).  The uniqueness can be guaranteed by:
- a counter that never repeats,
- a sufficiently long random string with negligible collision probability, or
- a combination of a timestamp and a per‑session identifier.

The term does **not** require the nonce to be secret; its security guarantee comes from the fact that an adversary cannot see the same nonce value used twice with the same secret key.

**Why developers like nonce‑based schemes.**
1. **Simplicity of design.**  Many constructions (e.g., AES‑CTR, GCM, HMAC‑based MACs with a per‑message nonce) replace the need for a fresh random key with a simple counter.  The developer only has to maintain a monotonically increasing integer, which is easy to implement and reason about.
2. **Performance.**  Generating a fresh random key for every message can be expensive (requires a high‑quality RNG).  Re‑using a long‑term secret key together with a nonce avoids that overhead while still providing the same security level.
3. **Parallelism and statelessness.**  Some protocols (e.g., ChaCha20‑Poly1305) allow independent processing of messages as long as each nonce is distinct.  This permits parallel encryption/decryption without coordination beyond guaranteeing uniqueness.
4. **Replay protection.**  Because a nonce must never repeat, a receiver can easily detect replayed ciphertexts or MACs simply by storing previously seen nonces.  This adds an extra layer of integrity/authenticity without extra MAC tags.
5. **Composability.**  Nonces can be incorporated into derived‑key schemes (e.g., HKDF‑expand) to obtain independent sub‑keys for different purposes while keeping a single master secret.

In summary, a nonce is a uniquely‑used, usually public, value that, when combined with a secret key, prevents reuse of the underlying cryptographic primitive.  Its simplicity, efficiency, and the additional security guarantees (replay resistance, easy parallelisation) make nonce‑based designs attractive to developers.
