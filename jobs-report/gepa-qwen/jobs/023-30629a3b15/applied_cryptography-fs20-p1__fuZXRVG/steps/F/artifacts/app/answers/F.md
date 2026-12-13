# Problem 1F: Why the Carter-Wegman MAC is Secure

## Construction

The Carter-Wegman nonce-based MAC combines a PRF and an $\epsilon$-DUHF as follows:

$$\text{Tag}(K_1, K_2, N, M) = F(K_1, N) + H(K_2, M),$$

where:
- $F : \{0,1\}^{k_1} \times \mathcal{N} \rightarrow \mathcal{T}$ is a PRF.
- $H : \{0,1\}^{k_2} \times \mathcal{M} \rightarrow \mathcal{T}$ is an $\epsilon$-DUHF.
- $+$ is the group operation on $\mathcal{T}$, and $-$ denotes its inverse.
- $K_1, K_2$ are independent, uniformly chosen keys.
- $N$ is the nonce, $M$ is the message.

Verification: $\mathsf{Vfy}(K_1, K_2, N, M, T) = 1$ iff $T = F(K_1, N) + H(K_2, M)$.

---

## Security Analysis (Two Cases)

Consider an adversary $A$ interacting with the tag oracle and producing a forgery $(N^*, M^*, T^*)$. We analyze two cases based on whether $N^*$ is a **new** nonce or a **reused** nonce.

---

### Case (i): The adversary outputs a forgery on a **new** nonce

That is, $N^*$ was never queried by $A$ in any tag oracle request.

**Why the forgery fails:** The tag for $(N^*, M^*)$ is $T^* = F(K_1, N^*) + H(K_2, M^*)$. Since $N^*$ was never queried, the value $F(K_1, N^*)$ has never been revealed to $A$ (nor has any function of it, because the oracle always returns $F(K_1, N) + H(K_2, M)$ for previously queried nonces $N$).

Because $F$ is a PRF, $F(K_1, N^*)$ is pseudorandom — specifically, it is computationally indistinguishable from a uniformly random value $R \xleftarrow{\$} \mathcal{T}$, independent of all information available to $A$. Therefore, $T^* = R + H(K_2, M^*)$ where $R$ is uniform in $\mathcal{T}$ and unknown to $A$.

Given no information about $R$, $A$ cannot predict $T^*$ any better than random guessing, succeeding with probability at most $1/|\mathcal{T}|$, which is negligible.

**Intuition:** The PRF component $F(K_1, N)$ acts as a one-time pad on the tag space. Each new nonce introduces a fresh, independent secret "mask" that the adversary cannot predict, rendering any forgery on a new nonce impossible (except by brute-force guessing).

---

### Case (ii): The adversary outputs a forgery on a **reused** nonce

That is, $N^*$ was previously queried, say with message $M$, and the oracle returned $T = F(K_1, N^*) + H(K_2, M)$. The adversary now tries to produce a valid tag $T^*$ for $(N^*, M^*)$ where $M^* \neq M$ (since if $M^* = M$, the pair $(N^*, M^*, T^*)$ would already be in the oracle's history, and a deterministic scheme produces at most one valid tag per nonce-message pair).

**Why the forgery fails (DUHF property):** From the oracle response, the adversary knows:
$$F(K_1, N^*) = T - H(K_2, M).$$

The correct tag for $(N^*, M^*)$ is:
$$T^* = F(K_1, N^*) + H(K_2, M^*) = T - H(K_2, M) + H(K_2, M^*) = T + H(K_2, M^*) - H(K_2, M).$$

The adversary knows $T$, but does **not** know $H(K_2, M^*) - H(K_2, M)$ because $K_2$ is unknown. By the $\epsilon$-DUHF property:
$$\Pr_{K_2}\bigl[H(K_2, M^*) - H(K_2, M) = \delta\bigr] \leq \epsilon \quad \text{for any } \delta \in \mathcal{T}.$$

In other words, **the difference between the hash of two distinct messages is nearly uniform and unpredictable**. No matter what strategy $A$ uses to guess the difference $H(K_2, M^*) - H(K_2, M)$, the probability of guessing correctly is at most $\epsilon$. Therefore, the forgery succeeds with probability at most $\epsilon$.

**Intuition:** The DUHF component $H(K_2, M)$ handles the "same nonce, different message" case. Even though the adversary can cancel out the PRF contribution (since $F(K_1, N^*)$ is the same for both messages), the hash difference is unpredictable by the DUHF property. This is the key insight of Carter-Wegman: the hash function provides a "difference-unpredictable" shield against tag tampering within the same nonce.

---

## Summary

| Case | Adversary's information | Security mechanism | Forgery success probability |
|------|------------------------|-------------------|----------------------------|
| **New nonce** | No information about $F(K_1, N^*)$ | PRF pseudorandomness | $\leq 1/|\mathcal{T}|$ |
| **Reused nonce** | Knows $F(K_1, N^*) + H(K_2, M)$; must guess $H(K_2, M^*) - H(K_2, M)$ | DUHF property | $\leq \epsilon$ |

The overall advantage of any adversary is at most $\max(1/|\mathcal{T}|, \epsilon) + \mathsf{Adv}_F^{\mathsf{prf}}(B)$ for some distinguisher $B$, where the PRF advantage bounds the indistinguishability between the real and ideal random cases in the new-nonce scenario.

The Carter-Wegman construction is elegant because it **separates concerns**: the PRF handles freshness (new nonces), and the hash function handles message variation within the same nonce. This modular design enables information-theoretic security in the hash component (via the DUHF property) while requiring only computational security for the PRF component.
