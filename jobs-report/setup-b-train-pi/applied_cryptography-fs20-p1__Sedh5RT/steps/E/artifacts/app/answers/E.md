# Problem 1 – Question E

## Security notion: **Strong‑unforgeability under a nonce‑respecting chosen‑message attack**

Let a nonce‑based MAC be a triple \(\mathcal{M}= (\text{KGen},\,\text{Tag},\,\text{Vfy})\) with nonce space \(\mathcal{N}_\lambda\).  The security experiment is defined for a probabilistic polynomial‑time (PPT) adversary \(\mathcal{A}\) that is **nonce‑respecting**, i.e. it never submits the same pair \((M,N)\) to the Tag oracle twice.

---

### Experiment \(\textbf{EUF\!-\!CMA}^{\text{nonce}}_{\mathcal{M}}(\mathcal{A})\)
1. **Setup** – The challenger runs \(K \gets \text{KGen}(1^{\lambda})\) and gives \(K\) (or, equivalently, the adversary’s view of the oracle) to \(\mathcal{A}\).
2. **Tag queries** – \(\mathcal{A}\) may adaptively query the Tag oracle on any pair \((M,N)\) where \(M\in\mathcal{X}'\) and \(N\in\mathcal{N}_\lambda\).  The challenger returns
   \[\tau \gets \text{Tag}(K, M, N).\]
   The restriction is that the same \((M,N)\) cannot be queried twice; otherwise the experiment aborts and \(\mathcal{A}\) loses.
3. **Forgery** – After any number of queries, \(\mathcal{A}\) outputs a triple \((M^{*},N^{*},\tau^{*})\).
4. **Winning condition** – \(\mathcal{A}\) wins if **both** of the following hold:
   * **Validity:** \(\text{Vfy}(K, M^{*}, N^{*}, \tau^{*}) = 1\) (the tag is correct for the supplied nonce).
   * **Freshness / Novelty:** Either
     1. \((M^{*},N^{*})\) was never queried to the Tag oracle (the standard EUF‑CMA condition), **or**
     2. \((M^{*},N^{*})\) *was* queried but \(\tau^{*}\neq \text{Tag}(K,M^{*},N^{*})\) (a *strong* forgery).

The **advantage** of \(\mathcal{A}\) is
\[\text{Adv}^{\text{su}}_{\mathcal{M}}(\mathcal{A}) = \Pr[\mathcal{A}\text{ wins the experiment}] .\]
The MAC is said to be **strongly unforgeable** (or simply **secure**) if for every PPT adversary \(\mathcal{A}\) there exists a negligible function \(\mathrm{negl}(\lambda)\) such that
\[\text{Adv}^{\text{su}}_{\mathcal{M}}(\mathcal{A}) \le \mathrm{negl}(\lambda).\]

---

### Remarks
* The nonce‑respecting restriction models the practical requirement that a nonce must never be reused with the same key; it is part of the definition of a *nonce‑based* MAC.
* The definition is the natural extension of EUF‑CMA (existential unforgeability under a chosen‑message attack) to the setting where each query carries a fresh public nonce, and it includes the *strong* variant (allowing the adversary to output a different tag for a previously‑tagged pair).
* If a MAC satisfies this notion, then any successful forgery would either break the underlying PRF (or other primitive) or find a collision in the hash that maps messages to the PRF domain, both of which are assumed to be negligible.

---

*This completes the definition of a suitable security notion for nonce‑based MAC schemes.*
