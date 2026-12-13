# Answer to Problem 1 (C)

**What a nonce is**

In cryptography a *nonce* (number used once) is a value that is required to be **unique** for each execution of a particular algorithm, typically for a given key.  Uniqueness may be guaranteed by random selection, a counter, a timestamp, or a combination thereof.  A nonce is **not** required to be secret; its security purpose lies in preventing replay or duplication of a cryptographic operation.

**Why developers find nonce‑based schemes attractive**

1. **Simplicity of implementation** – Adding a nonce often reduces the design to a single deterministic primitive (e.g., a PRF or block cipher) while still achieving strong security properties such as confidentiality or integrity.  The developer does not need to manage complex stateful protocols; they only need to generate a fresh value.
2. **Replay‑attack resistance** – By ensuring each ciphertext, MAC tag, or key‑exchange message contains a fresh nonce, an adversary cannot reuse a previously captured transcript to cause a useful effect.  This matches intuitive expectations of “one‑time” use.
3. **Statelessness** – In many constructions (e.g., AES‑GCM, ChaCha20‑Poly1305) the nonce can be sent along with the ciphertext, allowing the receiver to verify authenticity without keeping per‑message state on the server.  This is appealing for high‑throughput or distributed systems.
4. **Performance** – Nonces avoid the need for costly random‑oracle calls or heavyweight key‑derivation steps.  Generating a counter or timestamp is extremely cheap compared to, for example, re‑keying a symmetric cipher.
5. **Compatibility with existing primitives** – Many widely‑available libraries expose "nonce‑based" APIs (e.g., `encrypt(key, nonce, plaintext)`).  Developers can plug these directly into their codebases without designing custom protocols.

In summary, a nonce is a uniqueness guarantee that, when combined with a well‑designed primitive, yields strong security while keeping the implementation simple, efficient, and stateless—qualities that are highly valued by developers.
