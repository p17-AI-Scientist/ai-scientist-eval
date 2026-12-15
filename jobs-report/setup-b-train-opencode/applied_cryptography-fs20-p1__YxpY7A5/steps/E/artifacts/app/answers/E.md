# Problem 1 – Question E

## Security notion for a nonce‑based MAC

Let a nonce‑based MAC be a triple \(\Pi = (\text{KGen},\text{Tag},\text{Vfy})\) with nonce space \(\mathcal{N}\), message space \(\mathcal{M}\) and tag space \(\mathcal{T}\).

### **Nonce‑based Strong Unforgeability under Chosen‑Message Attack (NU‑SUF‑CMA)**

The experiment \(\mathsf{Exp}^{\text{NU‑SUF}}_{\Pi}(\mathcal{A})\) is defined as follows:

1. **Key generation.** The challenger runs \(K \leftarrow \text{KGen}(1^{\lambda})\) where \(\lambda\) is the security parameter.
2. **Tag oracle.** The adversary \(\mathcal{A}\) may adaptively issue queries of the form \((M, N)\) where \(M\in\mathcal{M}\) and \(N\in\mathcal{N}\).  The challenger checks that the nonce \(N\) has **never** been used in any previous query; if it has, the query is rejected (the experiment aborts).  For a fresh nonce the challenger returns
   \[ T \leftarrow \text{Tag}(K, M, N). \]
   The pair \((M,N)\) together with its tag is recorded in a list \(\mathcal{L}\).
3. **Forgery output.** After the query phase, \(\mathcal{A}\) outputs a tuple \((M^{*}, N^{*}, T^{*})\).
4. **Winning condition.** \(\mathcal{A}\) wins if **both** of the following hold:
   * \(\text{Vfy}(K, M^{*}, N^{*}, T^{*}) = 1\) (the tag is valid for the claimed message and nonce), and
   * **either**
     - the pair \((M^{*}, N^{*})\) was never queried to the Tag oracle (a *new‑message* forgery), **or**
     - the pair \((M^{*}, N^{*})\) was queried but the returned tag differs from \(T^{*}\) (a *different‑tag* forgery).

The **advantage** of \(\mathcal{A}\) in this game is
\[
\operatorname{Adv}^{\text{NU‑SUF}}_{\Pi}(\mathcal{A}) = \Pr\big[\mathcal{A}\ \text{wins } \mathsf{Exp}^{\text{NU‑SUF}}_{\Pi}(\mathcal{A})\big].
\]

A nonce‑based MAC \(\Pi\) is said to be **secure** if for every probabilistic polynomial‑time (PPT) adversary \(\mathcal{A}\) the advantage \(\operatorname{Adv}^{\text{NU‑SUF}}_{\Pi}(\mathcal{A})\) is negligible in the security parameter \(\lambda\).

### Remarks
* The freshness requirement on nonces (the challenger rejects repeated nonces) captures the *nonce‑based* setting: security is only promised when nonces are never reused under the same key.
* The definition is a direct analogue of the standard **strongly unforgeable MAC** (SUF‑CMA) definition, with the extra constraint that the adversary cannot replay a previously used nonce.  This prevents trivial forgeries that arise from nonce reuse.
* If a construction also requires the nonce to be unpredictable, the experiment can be strengthened by forcing the challenger to generate the nonce itself (e.g., a random \(N\) supplied to the adversary) rather than allowing the adversary to choose it.

Thus, NU‑SUF‑CMA is the appropriate security notion for nonce‑based MAC schemes.
