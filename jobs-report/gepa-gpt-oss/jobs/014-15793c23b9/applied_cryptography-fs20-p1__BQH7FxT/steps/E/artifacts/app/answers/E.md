# Problem 1 – Question E

**Security notion for a nonce‑based MAC**

Let a nonce‑based MAC be a triple of PPT algorithms \((\mathsf{KGen},\mathsf{Tag},\mathsf{Vfy})\) with key space \(\mathcal{K}\), message space \(\mathcal{M}\), nonce space \(\mathcal{N}\) and tag space \(\mathcal{T}\).
The appropriate security notion is **strong unforgeability under a nonce‑restricted chosen‑message attack (SUF‑CMA‑N)**.

---

### Experiment  \(\mathsf{Exp}^{\text{SUF‑CMA‑N}}_{\mathcal{A}}(\lambda)\)
1. **Key generation.**  \(K \gets \mathsf{KGen}(1^{\lambda})\).
2. **Oracle access.**  The adversary \(\mathcal{A}\) receives a tagging oracle
   \[\mathcal{O}_{\text{Tag}}(N,M)\] that, on each query, checks that the nonce \(N\) has **not** been used before with this key.  If \(N\) is fresh, the oracle returns \(\tau = \mathsf{Tag}(K,N,M)\) and records the tuple \((N,M,\tau)\).  If \(N\) has already been used, the oracle returns a special failure symbol (the adversary gains no information).
3. **Forgery attempt.**  After making at most \(q\) oracle queries, \(\mathcal{A}\) outputs a triple \((N^{*},M^{*},\tau^{*})\).
4. **Winning condition.**  \(\mathcal{A}\) wins if **all** of the following hold:
   - The nonce \(N^{*}\) was never used in any previous query to the tagging oracle (freshness).
   - \(\mathsf{Vfy}(K,N^{*},M^{*},\tau^{*}) = 1\) (the tag is valid).
   - Either
     * \(M^{*}\) is a new message for the nonce \(N^{*}\) (i.e., the pair \((N^{*},M^{*})\) was never queried), **or**
     * The pair \((N^{*},M^{*})\) was queried but the tag \(\tau^{*}\) is different from the genuine tag returned by the oracle (strong‑forgeability).

The **advantage** of \(\mathcal{A}\) is
\[\operatorname{Adv}^{\text{SUF‑CMA‑N}}_{\mathcal{A}}(\lambda) = \Pr\big[\mathsf{Exp}^{\text{SUF‑CMA‑N}}_{\mathcal{A}}(\lambda) = 1\big].\]
A nonce‑based MAC is **secure** if for every PPT adversary \(\mathcal{A}\) the advantage is negligible in the security parameter \(\lambda\).

---

### Discussion
*The restriction that each nonce may be used only once eliminates replay attacks and forces the adversary to create a fresh \((N^{*},M^{*})\) pair.  The definition is “strong’’ because the adversary is not allowed to simply replay a previously seen tag for a previously queried message‑nonce pair; it must either produce a new message for a fresh nonce or output a different valid tag for an already‑queried pair.*

This notion captures the intended security guarantees of nonce‑based MAC schemes used in practice (e.g., GCM‑based authenticated encryption, constructions that derive per‑message keys from a master key and a nonce).