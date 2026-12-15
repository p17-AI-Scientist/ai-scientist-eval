# C — Nonces in Cryptography

## What is a nonce?

A **nonce** (from the English phrase *"number used once"*) is a cryptographic value that is required to be used at most once in a single cryptographic communication. In practice, a nonce is a randomly or pseudorandomly generated bit string whose length is typically at least 64–128 bits (to make accidental reuse negligibly probable), though some schemes require longer nonces.

More formally, let $\mathcal{K}$ be the key space and $N$ the nonce space. For any encryption or authentication scheme using a secret key $k \in \mathcal{K}$, the nonce $n \in N$ is an input such that for a given key $k$, the same pair $(k, n)$ must never be reused. In many schemes (e.g., counter-based modes), the nonce serves as a **per-message initialisation parameter** that ensures different messages produce different ciphertexts even under the same key.

Nonces come in several varieties:

- **Random / unpredictable nonces**: Chosen uniformly at random from a large space. The security relies on the collision resistance of the random choice (birthday bound: collision probability becomes non-negligible after roughly $\sqrt{|N|}$ messages).
- **Counter-based (deterministic) nonces**: Incremented monotonically per message (e.g., $n = 0, 1, 2, \ldots$). Collision is impossible as long as the counter never wraps around without re-keying.
- **Tweak-based nonces**: Used in authenticated encryption or hash-based MACs, where the nonce is effectively a *tweak* that ensures domain separation.

The critical security requirement is: **never reuse the same (key, nonce) pair.** Violating this property can lead to catastrophic key recovery, message forgery, or privacy leakage depending on the scheme.

---

## Why nonce-based schemes are attractive to developers

1. **Simplicity and composability.** A nonce-based scheme lets developers obtain strong security guarantees—often *indistinguishability under chosen-plaintext attack* (IND-CPA) or authenticated encryption (AE)—by simply including a unique value with each message. There is no need to manage complex per-session state or derive separate keys for each message from a master key using a separate key-derivation function, as the nonce itself provides the necessary domain separation.

2. **Performance.** Nonce-based constructions (such as stream-cipher modes like ChaCha20, counter modes like AES-CTR, or GCM) are typically very fast. They avoid the overhead of block-cipher-based constructions that require additional rounds or modes (e.g., CBC, which is error-prone). Stream-based schemes with nonces are essentially one linear pass over the data.

3. **Parallelisability.** Many nonce-based modes (e.g., AES-GCM, ChaCha20-Poly1305) allow parallel encryption and authentication of blocks, which is attractive for high-throughput systems.

4. **Clear interface.** The contract of "generate a random nonce, send it with the ciphertext, never reuse it under the same key" is conceptually straightforward. Developers do not need deep cryptographic expertise to use the scheme correctly; the nonce parameter is just an extra field to carry.

5. **Domain separation across keys.** Because each nonce effectively instantiates a fresh pseudorandom function or stream under the given key, nonce-based schemes naturally support safe sharing of a long-lived master key across many messages or sessions. This avoids the operational burden of frequent key rotation.

6. **Wide library support.** Modern cryptographic libraries (libsodium, OpenSSL, Go `crypto` package, etc.) implement nonce-based authenticated-encryption primitives (e.g., `crypto_secretbox`, AES-GCM) with built-in nonces, making them the de-facto choice for application-layer encryption.

---

### Summary

A nonce is a *"number used once"* that serves as a per-message unique identifier ensuring that repeated use of the same key produces different ciphertexts. Nonce-based schemes are attractive because they combine strong security guarantees (IND-CPA, authentication) with excellent performance, simplicity of interface, parallelisability, and broad library support—making them the go-to choice for practical cryptographic applications.
