# Problem 1C — Nonce-Based Cryptography

## What a Nonce Is

A **nonce** (from "number used once") is a value that is required to be unique for every invocation of a cryptographic primitive under a given key. In practice:

- A nonce is typically much shorter than a secret key (e.g., 96 bits for AES-GCM, as opposed to a 128- or 256-bit key).
- Nonces are usually transmitted in the clear, alongside the ciphertext or authentication tag.
- Nonce reuse with the same key must be avoided: doing so can lead to complete breakdown of confidentiality, integrity, or both.

Common ways to ensure nonce uniqueness are:
- **Counters** that are incremented per message (deterministic nonces),
- **Randomly generated** values (e.g., 96 or 128 random bits), where the probability of collision is negligible if the nonce is sufficiently long.

## Why Nonce-Based Schemes Are Attractive to Developers

### 1. Statelessness

In a nonce-based scheme, the nonce is part of the public data (e.g., prepended to the ciphertext). The verifier only needs to check whether a nonce has been reused under the current key — it does not need to track sequence numbers or maintain persistent per-message state. This is especially valuable in:
- Distributed systems where messages arrive out of order,
- Stateless services that handle requests from multiple replicas,
- Storage systems where old ciphertexts may be independently verified.

By contrast, stateful schemes (e.g., those using monotonically increasing counters as part of the protocol) require the verifier to remember the last accepted counter value, creating a single point of failure if state is lost.

### 2. Simplicity of API

When nonce generation and enforcement are handled by the cryptographic library (e.g., auto-incrementing a counter internally), the application programmer does not need to:
- Track sequence numbers,
- Synchronize state across threads or replicas,
- Implement recovery logic for lost state.

This reduces the chance of implementation errors that can have catastrophic security consequences.

### 3. Performance and Parallelism

Nonce-based authenticated encryption schemes such as **GCM** (Galois/Counter Mode) and **OCB** (Offset CBC Mode) are designed to support:
- **Parallel encryption** of multiple blocks,
- **Parallel authentication** of the ciphertext and associated data.

This enables high throughput on modern processors with SIMD instructions or multi-core architectures, making these schemes ideal for high-bandwidth applications (e.g., TLS 1.3, IPSec, wiretunneling).

### 4. Forgery Resilience via Early Detection

Nonce-based MACs and AEAD schemes allow the receiver to verify authenticity before processing the message payload. Combined with a random nonce, this means an adversary who guesses or manipulates the nonce can only succeed with probability $1/|\mathcal{N}|$ (where $\mathcal{N}$ is the nonce space). A bad tag is detected and discarded without revealing any useful information.

### Summary

| Benefit | Explanation |
|---------|-------------|
| **Stateless** | Verifier needs no persistent state; nonce is part of the message |
| **Simple API** | Library handles nonce generation/enforcement, reducing developer error |
| **Parallelizable** | Schemes like GCM/OCB support concurrent encryption and authentication |
| **Flexible deployment** | Messages can be reordered, stored, and independently verified |

The main trade-off is that the developer must still guarantee that the nonce is never reused with the same key — this is why schemes using deterministic (counter-based) nonces are often preferred when state can be reliably maintained.
