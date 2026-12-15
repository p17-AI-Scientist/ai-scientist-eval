# Problem 1 – Question E

**Security notion: Strong Unforgeability under Chosen‑Message Attack with Fresh‑Nonce Requirement (SUF‑CMA‑N).**

Let a nonce‑based MAC be a triple \(\Pi=(\text{KGen},\text{Tag},\text{Vfy})\) with message space \(\mathcal{M}\), nonce space \(\mathcal{N}\) and tag space \(\mathcal{T}\).

### Game definition (SUF‑CMA‑N)
1. **Setup.**  The challenger runs \(K \leftarrow \text{KGen}(1^k)\) and gives \(K\) to the adversary \(\mathcal{A}\).
2. **Tag oracle.**  \(\mathcal{A}\) may adaptively request a tag on any pair \((M,N)\) with \(M\in\mathcal{M}, N\in\mathcal{N}\).  The challenger checks that the nonce \(N\) has not been used in any previous query (freshness).  It returns \(T = \text{Tag}_K(M,N)\).
3. **Forge.**  After at most \(q\) queries, \(\mathcal{A}\) outputs a tuple \((M^*,N^*,T^*)\).
4. **Winning condition.**  \(\mathcal{A}\) wins iff
   * (freshness) \(N^*\) was never supplied in any Tag query, and
   * (validity) \(\text{Vfy}_K(M^*,N^*,T^*) = 1\).
   For *strong* unforgeability we also allow a win when \(N^*\) was used before but \((M^*,N^*,T^*)\) is not identical to any triple previously returned by the Tag oracle.

The **advantage** of \(\mathcal{A}\) is
\[\operatorname{Adv}^{\text{SUF‑N}}_{\Pi}(\mathcal{A}) = \Pr[\text{\(\mathcal{A}\) wins the above game}] .\]

### Security requirement
A nonce‑based MAC is *secure* if for every probabilistic‑polynomial‑time adversary \(\mathcal{A}\) that makes at most a polynomial number of Tag queries, the advantage \(\operatorname{Adv}^{\text{SUF‑N}}_{\Pi}(\mathcal{A})\) is negligible in the security parameter \(k\).

This notion captures the essential property that an attacker cannot produce a valid tag for any *fresh* nonce (or a new tag for a previously used nonce) without having previously obtained that exact tag from the Tag oracle.
