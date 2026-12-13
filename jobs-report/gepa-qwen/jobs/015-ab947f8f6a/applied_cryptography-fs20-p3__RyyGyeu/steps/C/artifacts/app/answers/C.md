# Problem 3C — Deterministic Encryption Is Never IND-CCA Secure

## Key Observation

A deterministic encryption algorithm satisfies:

\[
\forall\,\mathsf{pk},\ \forall\,m_1, m_2 \in \mathcal{M}:\quad m_1 = m_2 \;\implies\; \mathsf{Enc}_{\mathsf{pk}}(m_1) = \mathsf{Enc}_{\mathsf{pk}}(m_2).
\]

Equivalently, for every $(\mathsf{pk}, m)$, the output of $\mathsf{Enc}_{\mathsf{pk}}(m)$ is unique (no internal randomness).

## Proof by Explicit Attack

We construct an adversary $\mathcal{A}$ that breaks IND-CCA with **advantage $1/2$** — i.e., wins the game with probability $1$, which is maximally far from negligible.

### The Adversary's Strategy

1. **Receive $\mathsf{pk}$** from the challenger (Setup phase).

2. **Issue any decryption oracle queries** if desired (Phases 1 and 2 are irrelevant to this attack, but the adversary is free to query the oracle).

3. **Challenge phase:** $\mathcal{A}$ chooses two distinct messages $m_0 \neq m_1 \in \mathcal{M}$ and submits them to the challenger.

4. The challenger selects $b \xleftarrow{\ \ }\ \{0, 1\}$ uniformly at random and returns $c^* = \mathsf{Enc}_{\mathsf{pk}}(m_b)$.

5. **$\mathcal{A}$ computes both candidate encryptions:**

   \[
   c_0 \;=\; \mathsf{Enc}_{\mathsf{pk}}(m_0), \qquad c_1 \;=\; \mathsf{Enc}_{\mathsf{pk}}(m_1).
   \]

   Because encryption is deterministic, these are the *only* possible ciphertexts for $m_0$ and $m_1$.

6. **$\mathcal{A}$ compares:**

   - If $c^* = c_0$, output $b' = 0$.
   - If $c^* = c_1$, output $b' = 1$.

   (Since $m_0 \neq m_1$ and encryption is deterministic, $c_0 \neq c_1$, so exactly one case holds.)

7. **Output $b'$.**

### Analysis

The adversary's success probability is:

\[
\Pr\big[b' = b\big] \;=\; \tfrac{1}{2}\,\Pr[b' = 0 \mid b = 0] \;+\; \tfrac{1}{2}\,\Pr[b' = 1 \mid b = 1].
\]

When $b = 0$, we have $c^* = \mathsf{Enc}_{\mathsf{pk}}(m_0) = c_0$, and since encryption is deterministic, the comparison yields $c^* = c_0$, so $b' = 0$. Thus $\Pr[b' = 0 \mid b = 0] = 1$. Symmetrically, $\Pr[b' = 1 \mid b = 1] = 1$. Therefore:

\[
\Pr\big[b' = b\big] = \tfrac{1}{2} \cdot 1 + \tfrac{1}{2} \cdot 1 = 1.
\]

The adversary's advantage is:

\[
\mathsf{Adv}_{\mathsf{PKE},\,\mathcal{A}}^{\mathsf{ind\text{-}cca}}(\lambda) \;=\; \Big|\,\Pr[b' = b] - \tfrac{1}{2}\,\Big| \;=\; \Big|\,1 - \tfrac{1}{2}\,\Big| \;=\; \tfrac{1}{2}.
\]

### Conclusion

An advantage of $1/2$ is constant and **not negligible** for any security parameter $\lambda$. Therefore, no deterministic PKE scheme can be IND-CCA secure (in fact, it is not even IND-CPA secure, as the same attack works without any decryption oracle queries).

The root cause is **determinism**: since identical messages always produce identical ciphertexts, the adversary can independently compute the encryption of each candidate message and trivially identify which one was encrypted. IND-CCA security — indeed any meaningful indistinguishability notion — requires **probabilistic encryption**, so that the same message can encrypt to different ciphertexts, preventing such a trivial distinguishing attack.
