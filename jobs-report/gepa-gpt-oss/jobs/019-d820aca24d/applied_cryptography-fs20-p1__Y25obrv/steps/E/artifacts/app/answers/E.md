# Question E – Security notion for nonce‑based MACs

**Nonce‑based Strong Unforgeability under Chosen‑Message Attack (SUF‑CMA‑N).**

The security experiment is parametrised by a security parameter \(\lambda\) and proceeds as follows.

1. **Key generation.**  The challenger runs \(K \gets \mathsf{KGen}(1^{\lambda})\) and gives \(K\) to the adversary \(\mathcal A\).
2. **Tag queries.**  \(\mathcal A\) may adaptively request tags on message‑nonce pairs \((M_i,N_i)\).  For each query the challenger:
   * checks that the nonce \(N_i\) has **not** been used before with this key (freshness); if it has, the game aborts and \(\mathcal A\) loses.
   * returns \(T_i \gets \mathsf{Tag}(K, N_i, M_i)\).
   The adversary may make at most \(q\) such queries.
3. **Forgery output.**  After the query phase \(\mathcal A\) outputs a tuple \((M^*,N^*,T^*)\).
4. **Winning condition.**  \(\mathcal A\) wins iff all of the following hold:
   * \(\mathsf{Vfy}(K, N^*, M^*, T^*) = \text{accept}\), i.e. the tag is valid for the presented key, nonce and message.
   * The pair \((M^*,N^*)\) was **not** among the queried message‑nonce pairs (strongness).
   * The nonce \(N^*\) is fresh with respect to the queried nonces (i.e. \(N^* \neq N_i\) for all \(i\)).

The **advantage** of \(\mathcal A\) is
\[
   \text{Adv}^{\text{SUF‑CMA‑N}}_{\mathcal A}(\lambda) \;=\; \Pr[\mathcal A \text{ wins the experiment}].
\]
A nonce‑based MAC is *secure* if for every PPT adversary \(\mathcal A\) there exists a negligible function \(\mu(\lambda)\) such that
\[
   \text{Adv}^{\text{SUF‑CMA‑N}}_{\mathcal A}(\lambda) \le \mu(\lambda).
\]

The definition mirrors the standard strong‑unforgeability notion for MACs, with the additional explicit freshness requirement on the nonces, which models the real‑world restriction that a nonce must never be reused with the same secret key.
