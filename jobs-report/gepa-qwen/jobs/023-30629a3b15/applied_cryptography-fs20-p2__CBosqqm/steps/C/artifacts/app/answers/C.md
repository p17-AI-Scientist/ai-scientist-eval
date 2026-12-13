# Problem 2C: Why E&M Is Not Generically Secure

## What "Generic Security" Means

A composition method is said to be **generically secure** if, when instantiated with *any* IND-CPA secure symmetric encryption scheme and *any* strongly unforgeable MAC (SUF-CMA) scheme, the resulting composed scheme is an IND-CCA2 secure AE scheme.

Formally, let $\Phi$ be a composition method that takes two schemes $(\mathcal{SE}, \mathcal{M})$ and produces an AE scheme $\Phi(\mathcal{SE}, \mathcal{M})$. The composition $\Phi$ is generically secure if:

> For **every** IND-CPA secure encryption scheme $\mathcal{SE}$ and **every** SUF-CMA secure MAC scheme $\mathcal{M}$, the composed scheme $\Phi(\mathcal{SE}, \mathcal{M})$ is IND-CCA2 secure.

The critical word is *every*. If one can exhibit even **one** IND-CPA secure $\mathcal{SE}$ and **one** SUF-CMA secure $\mathcal{M}$ for which the composition fails, then the composition is not generically secure.

---

## Demonstration: E&M Is Not Generically Secure

We construct a specific counterexample. Let $\mathcal{SE} = (\mathcal{K}_E, \mathcal{E}, \mathcal{D})$ be **any** IND-CPA secure encryption scheme, and let $\mathcal{M} = (\mathcal{K}_M, \mathcal{T}, \mathcal{V})$ be a deterministic SUF-CMA secure MAC. We show that E&M composed with these schemes **fails IND-CPA security**.

### The Attack

Consider the following adversary $\mathcal{A}$ against the E&M composition:

```
Adversary A against E&M:
──────────────────────────────────────
  Phase 1 (pre-challenge queries):
    1. Choose an arbitrary message m* (e.g., m* = 0^|m|).
    2. Query the encryption oracle for m* and observe the output:
       (C*, τ*) ← E_{k}(m*)     where C* = E_{k_E}(m*), τ* = T_{k_M}(m*)
    3. Record τ*.

  Phase 2 (challenge):
    4. Choose two messages m₀ and m₁ of equal length, where m₀ = m*.
    5. Receive the challenge ciphertext (C_b, τ_b), where b ← {0, 1} is random:
       C_b = E_{k_E}(m_b),   τ_b = T_{k_M}(m_b)
    6. If τ_b = τ*, output b' = 0.
       Otherwise, output b' = 1.

  Advantage of A:
    • If b = 0: then m_b = m* = m₀, so τ_b = T_{k_M}(m*) = τ*, and A outputs 0. ✓
    • If b = 1: then m_b = m₁ ≠ m*, and since the MAC is deterministic and secure,
      Pr[T_{k_M}(m₁) = T_{k_M}(m*)] = Negl(λ), so A outputs 1 with overwhelming probability.
    • Therefore: Pr[A wins] = 1/2 · 1 + 1/2 · (1 − Negl(λ)) = 1 − Negl(λ)/2.
    • Adv_ind-cpa(A) = |Pr[A wins] − 1/2| = 1/2 − Negl(λ)/2 ≈ 1/2.
```

### Why This Attack Works

The core issue is that in E&M, the MAC tag $\tau = \mathcal{T}_{k_M}(m)$ is computed over the **plaintext** $m$, which is a deterministic function of $m$. Since the tag is part of the ciphertext and is never randomized (it is purely a function of the message), it acts as a **deterministic identifier** for the message.

This breaks IND-CPA because:

1. **The tag leaks equality information.** If the adversary sees $\tau$ for message $m^*$ in a pre-challenge query, and then receives $\tau_b$ for the challenge message, comparing $\tau_b$ to $\tau^*$ immediately reveals whether the challenge message equals $m^*$.

2. **The encryption scheme's semantic security is irrelevant.** Even though $C_b = \mathcal{E}_{k_E}(m_b)$ is perfectly hiding (IND-CPA secure), the tag $\tau_b$ completely leaks information about $m_b$. An adversary can always win by comparing tags rather than ciphertexts.

3. **This is unavoidable for deterministic MACs.** Any deterministic MAC $\mathcal{T}_{k_M}(m)$ will produce the same tag for the same message, enabling this replay-and-compare attack. A randomized MAC would not be SUF-CMA secure in the standard sense (MACs are inherently deterministic), so we are constrained.

### Why the Attack Is Not an Artifact

One might argue that the attack relies on the MAC being deterministic, but **all standard MACs are deterministic** (e.g., HMAC, CMAC, GMAC). A randomized authenticator would essentially be a one-time pad over the tag space, which would violate the standard definition of a MAC (an adversary could not verify a tag that they did not previously obtain from the tagging oracle).

Even if we consider a MAC with a nonce (like GCM), the nonce must be fresh for each encryption, and in the IND-CPA experiment, the adversary can request encryptions of chosen messages and observe the associated tags. If two encryptions use the same key and the same plaintext (with the same or predictable nonce), the tags collide, leaking equality. In the worst case (a purely deterministic tag), the collision is guaranteed.

### Conclusion

Since there exists an IND-CPA secure encryption scheme $\mathcal{SE}$ and an SUF-CMA secure MAC scheme $\mathcal{M}$ (specifically, any deterministic MAC) for which the E&M composition is **not** IND-CPA secure, the E&M composition is **not generically secure**.

This stands in contrast to **EtM** (Encrypt-then-MAC), which Bellare and Namprempre (2000) proved *is* generically secure: it achieves IND-CCA2 for any IND-CPA encryption scheme and any SUF-CMA MAC scheme.
