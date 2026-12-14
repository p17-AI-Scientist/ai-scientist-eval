# Security Notion for Nonce-Based MAC Schemes

A suitable security notion for nonce-based MAC schemes is **strongly unforgeable under chosen message attacks (SUF-CMA) with respect to nonces**. This security notion captures the essential security requirements for such schemes:

1. **Strong Unforgeability**: The scheme should be strongly unforgeable, meaning that an adversary, even with access to a tagging oracle, cannot produce a valid tag for a new message that was not previously tagged.

2. **Nonce Uniqueness**: The security notion must ensure that nonces are unique for each message. This prevents existential forgeries where an adversary might reuse a nonce to create a valid tag for a different message.

3. **Message-Nonce Pairing**: The verification algorithm must check both the message and the nonce. This ensures that a valid tag for one message-nonce pair cannot be used to verify a different message with the same nonce.

4. **Reduction to PRF Security**: The security of the nonce-based MAC scheme should reduce to the security of the underlying pseudorandom function (PRF). This means that if the PRF is secure, then the MAC scheme is also secure under the defined notion.

## Formal Definition

A nonce-based MAC scheme is secure if for any probabilistic polynomial-time adversary A, the advantage of A in forging a valid tag is negligible. Formally, we define the advantage of A as:

```
Adv[A] = Pr[K ← KGen; (M, N) ← A^Tag_K; T ← Tag(K, M, N) : Vfy(K, M, N, T') = 1 for T' ≠ T]
```

where the probability is taken over the random choice of K and the random bits of A.

This security notion ensures that nonce-based MAC schemes provide strong authentication guarantees while preventing various types of attacks, including forgery and replay attacks.