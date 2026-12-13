# Problem 1C — Nonces in Cryptography

## What a Nonce Is

A **nonce** (from "number used once") is a value — typically a counter, timestamp, or randomly generated number — that is required to be unique per key within a cryptographic scheme. Nonces are most commonly associated with symmetric-key encryption (e.g., nonce-based modes such as CTR, GCM, ChaCha20-Poly1305) and nonce-based message authentication codes (e.g., GMAC, HMAC with a nonce, or nonce-based PRFs).

Formally, a **nonce-based cryptographic scheme** (such as a nonce-based PRF or nonce-based MAC) takes three inputs: a secret key $K$, a public nonce $N$, and a message $M$. The requirement is that **the same nonce $N$ must never be reused with the same key $K$**. If this condition is violated, the security guarantees of the scheme may break down completely.

## Why Nonce-Based Schemes Are Attractive to Developers

1. **Efficiency — no state tracking of long-term secrets.**
   In traditional MAC schemes (such as those in part (a)), the security proof requires that the PRF be evaluated on *distinct* messages. For long or streaming messages, this is not a constraint. But in symmetric encryption, traditional block-cipher modes (like CBC) require IVs to be unpredictable/random, which often demands a cryptographically secure random number generator. Nonce-based modes only require *uniqueness*, not *unpredictability*, so a simple monotonic counter suffices — incrementing a counter is far cheaper and more reliable than generating high-quality random bits.

2. **Random nonces are an option, avoiding counter maintenance.**
   A nonce can be a large random value (e.g., 96 or 128 bits), making the probability of collision negligible. This lets developers avoid implementing and maintaining state (counters) entirely. For short-lived sessions or stateless protocols, a random nonce is simple and safe.

3. **Simpler protocols.**
   Many protocols (TLS, IPSec, Signal, etc.) already generate unique session identifiers or timestamps that naturally serve as nonces. This avoids the need for extra random-number generation or stateful counter machinery.

4. **Strong security bounds.**
   Nonce-based schemes can achieve strong security guarantees — such as IND-CPA for encryption or strong unforgeability for MACs — with simpler constructions than stateless, nonce-free alternatives. For example, the PMAC and OMAC constructions show how to securely process multiple blocks with a nonce-based PRF in a single-pass, authenticated manner.
