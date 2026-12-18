# Problem 1 – Question E

**Security notion for a nonce‑based MAC**

Let a nonce‑based MAC be a triple of PPT algorithms \(\Pi = (\textsf{KGen},\textsf{Tag},\textsf{Vfy})\) with nonce space \(\mathcal{N}\), message space \(\mathcal{M}\) and tag space \(\mathcal{T}\).  The security definition is a *strong unforgeability under chosen‑message attacks with fresh nonces* (often abbreviated **SUF‑CMA‑N**).

---
### Formal game
1. **Setup** – The challenger runs \(K \gets \textsf{KGen}(1^{k})\) and gives \(K\) to the adversary \(\mathcal{A}\).
2. **Tag queries** – \(\mathcal{A}\) may adaptively query the tag oracle on any pair \((N_i, M_i)\) where \(N_i \in \mathcal{N}\) and \(M_i \in \mathcal{M}\).  The only restriction is that the nonce must be *fresh*: the same nonce must not have been used in any previous query.  The oracle returns \(\tau_i \gets \textsf{Tag}_K(N_i, M_i)\).
3. **Forgery output** – After at most \(q\) queries, \(\mathcal{A}\) outputs a triple \((N^*, M^*, \tau^*)\).
4. **Winning condition** – \(\mathcal{A}\) wins iff:
   - \(\tau^* = \textsf{Tag}_K(N^*, M^*)\) (the tag is valid for the given key, nonce and message), and
   - The triple \((N^*,M^*,\tau^*)\) was **not** among the \(q\) oracle responses.  In other words, the adversary either uses a fresh nonce that it never queried, or it re‑uses a previously queried nonce with a *different* message or a different tag – both constitute a strong forgery.

The adversary’s advantage is
\[\operatorname{Adv}^{\text{SUF‑CMA‑N}}_{\Pi}(\mathcal{A}) = \Pr[\mathcal{A}\ \text{wins the above game}].\]
A scheme is considered **secure** if for every PPT adversary \(\mathcal{A}\) this advantage is negligible in the security parameter \(k\).

---
### Intuition
- The freshness requirement on nonces prevents trivial replay attacks; the adversary must produce a *new* nonce‑message pair that it never saw previously.
- Strong unforgeability (as opposed to ordinary EUF‑CMA) also forbids the adversary from outputting a previously‑seen tag on a *new* message with the same nonce, which matches the usual security goal for MACs used together with a nonce.
- The definition thus captures the exact security guarantees needed for nonce‑based MAC constructions such as \(\tau = F(K, H(N\|M))\) or CTR‑mode MACs.

---
### Summary
A nonce‑based MAC is secure when **no polynomial‑time adversary** that is given access to a Tag oracle on fresh nonces can produce a *valid* tag for any new \((N,M)\) pair (including the case where the nonce is reused with a different message) with more than negligible probability.  This notion is the appropriate security definition for the schemes discussed in parts (a)–(d).