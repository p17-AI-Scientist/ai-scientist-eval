# Problem 1 – Question E

**Security notion for a nonce‑based MAC**

A *nonce‑based MAC* consists of algorithms \(\text{KGen},\ \text{Tag},\ \text{Vfy}\).  The canonical security requirement is **strong unforgeability under chosen‑message attacks (SUF‑CMA)**, adapted to the presence of a nonce.

---

### Game‑based definition (SUF‑CMA for nonce‑based MACs)

1. **Key generation.**  The challenger runs \(K \gets \text{KGen}(1^k)\) and gives \(K\) to the adversary \(\mathcal{A}\).
2. **Tag oracle.**  \(\mathcal{A}\) may adaptively query the oracle on any pair \((N_i,M_i)\) where \(N_i\) is a nonce from the nonce space \(\mathcal{N}\).  The challenger returns \(\tau_i \gets \text{Tag}_K(N_i,M_i)\).  The game enforces that the same nonce is never reused with the same key; i.e., for any two queries \((N_i,M_i)\) and \((N_j,M_j)\) we must have \(N_i \neq N_j\) (the adversary is not allowed to query the same nonce twice).
3. **Forgery.**  After any number of queries, \(\mathcal{A}\) outputs a triple \((N^*,M^*,\tau^*)\).

   The output is considered a *successful forgery* if:
   - \(\text{Vfy}_K(N^*,M^*,\tau^*) = \text{accept}\), and
   - The pair \((N^*,M^*)\) was **not** among the adversary’s tag‑oracle queries **or** the tag \(\tau^*\) is different from the tag previously returned for that same pair (strong unforgeability).

4. **Advantage.**  The adversary’s advantage is
   \[
   \mathsf{Adv}^{\text{SUF}}_{\Sigma}(\mathcal{A}) \;=\; \Pr[\text{Forge}].
   \]
   The scheme is **secure** if for every probabilistic polynomial‑time adversary \(\mathcal{A}\) this advantage is negligible in the security parameter \(k\).

---

### Remarks

* The freshness requirement on the nonce (no reuse) is part of the security model; it prevents trivial replay attacks.
* “Strong” unforgeability means the adversary must not be able to produce a *new* valid tag for a previously queried message‑nonce pair, not merely a new message‑nonce pair.
* The definition mirrors the standard SUF‑CMA notion for MACs, with the additional constraint that the adversary’s queries respect nonce uniqueness.

---

*Thus, a nonce‑based MAC is considered secure when no efficient adversary can win the above SUF‑CMA game with non‑negligible probability.*
