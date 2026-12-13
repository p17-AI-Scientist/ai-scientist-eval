# Problem 1 – Question E

**Security notion: Strong Unforgeability under a Nonce‑based Chosen‑Message Attack (SUF‑NCMA)**

We define a game between a challenger and an adversary \(\mathcal{A}\).  The adversary may query a *tag* oracle that requires a fresh nonce for every request.  The notion captures the requirement that a legitimately generated tag is always accepted and that the adversary cannot output any new valid (nonce, message, tag) triple, even if it re‑uses a previously queried message with a different tag.

---

### Experiment \(\mathsf{SUF\_NCMA}^{\Pi}(\mathcal{A},\lambda)\)
Let \(\Pi = (\mathsf{KGen},\mathsf{Tag},\mathsf{Vfy})\) be a nonce‑based MAC.

1. **Key generation** – The challenger runs \(K \gets \mathsf{KGen}(1^{\lambda})\).  The key is kept secret.
2. **Tag oracle** – The adversary may adaptively request tags on pairs \((N_i, M_i)\).  For each query the challenger checks that the nonce \(N_i\) has never been used before with this key (i.e., \((K,N_i)\) is fresh).  If the check passes, the challenger returns \(\tau_i \gets \mathsf{Tag}_K(N_i, M_i)\) and stores the triple \((N_i, M_i, \tau_i)\) in a list \(\mathcal{Q}\).  If the nonce has already been used, the challenger aborts and the adversary loses.
3. **Forgery output** – After at most \(q\) oracle queries, \(\mathcal{A}\) outputs a candidate triple \((N^*, M^*, \tau^*)\).
4. **Winning condition** – \(\mathcal{A}\) wins if:
   - \(\mathsf{Vfy}_K(N^*, M^*, \tau^*) = 1\) (the tag is valid), and
   - \((N^*, M^*, \tau^*) \not\in \mathcal{Q}\) (the forged triple is new; this includes the case where the nonce‑message pair \((N^*,M^*)\) was queried but the adversary supplies a *different* tag, as well as the case of a completely fresh nonce‑message pair).

The **advantage** of \(\mathcal{A}\) in this experiment is
\[
  \mathrm{Adv}^{\mathsf{SUF\_NCMA}}_{\Pi}(\mathcal{A}) = \Pr[\mathcal{A}\ \text{wins}].
\]
A nonce‑based MAC \(\Pi\) is **secure** if for every probabilistic polynomial‑time adversary \(\mathcal{A}\) making a polynomial number of queries the advantage is negligible in the security parameter \(\lambda\).

---

### Remarks
* The freshness requirement on nonces is part of the *game* – the adversary cannot win by simply re‑using a nonce it has already queried.
* The definition is *strong* because the adversary is forbidden from outputting any previously seen tag, even for a previously queried message (or nonce‑message pair).  This matches the strong‑unforgeability notion for ordinary MACs, extended to the nonce setting.
* If the MAC is built from a PRF as in part (a) and the hash function used for domain extension is collision‑resistant (as required in part (b)), then the scheme satisfies the above notion under the standard PRF and collision‑resistance assumptions.

---

**In summary**, the appropriate security notion for a nonce‑based MAC is *strong unforgeability under a nonce‑based chosen‑message attack* (SUF‑NCMA), defined by the experiment above.