# Problem 1C — Nonces in Cryptography

## What a Nonce Is

A **nonce** ("number used once") is a value that must never be reused under the same key in a cryptographic protocol. It is a string of bits, typically 64 or 128 bits long, that serves as a unique identifier for each use of a cryptographic primitive.

Formally, in a nonce-based MAC scheme $\Pi_{\text{nonce}} = (\text{KeyGen}, \text{Tag}, \text{Verify})$, the Tag algorithm takes two inputs: a key $K$ and a pair $(N, M)$ consisting of a nonce $N$ and a message $M$. The security requirement is that the scheme remains secure as long as **no nonce is ever repeated under the same key**, even if the same message is re-enciphered.

## Why Nonce-Based Schemes Are Attractive to Developers

1. **Efficiency.** Nonce-based constructions enable faster primitives than deterministic ones. For example, HMAC (deterministic) requires two passes through the hash function (a "double-hash"), while nonce-based constructions like PMAC, OMAC1, or CMAC exploit the nonce to allow single-pass or otherwise optimized computation. This matters for high-throughput or low-latency applications.

2. **Flexibility in message space.** Deterministic MACs can only be secure when every message is signed at most once (since the tag is always the same). This is often impractical — real-world protocols naturally re-send or re-authenticate the same messages. Nonce-based schemes allow the *same* message to be authenticated under the same key, provided the nonce differs, which matches the patterns common in network protocols.

3. **Simplification for implementers in some settings.** Counter-based MACs (e.g., HMAC with a running counter) are a simple and widely used instantiation of nonce-based MACs. The developer's job is reduced to ensuring a monotonic counter, which is easy to implement correctly compared to generating fresh random nonces.

4. **Compatibility with streaming and parallel processing.** Nonce-based authenticated encryption modes (such as GCM, CCM, or ChaCha20-Poly1305) allow authentication to be computed in streaming or parallel fashion, which is much harder or impossible with deterministic two-pass constructions.

5. **Key reuse without message uniqueness constraints.** In a deterministic MAC, using the same key twice on the same message leaks nothing wrong on its own but means the scheme can only safely authenticate each distinct message once. With a nonce-based MAC, key reuse is the norm and expected — the nonce handles uniqueness, so the key can be used to authenticate an unbounded number of messages, including duplicates.

## Caveat

The main drawback is that the system must **guarantee non-reuse** of nonces under the same key. In practice, this is why implementations often rely on counters (e.g., TLS record numbers, IPsec sequence numbers) rather than random nonces — counter-based nonces can only increment, making accidental reuse extremely unlikely, whereas random nonces carry a birthday-collision risk.
