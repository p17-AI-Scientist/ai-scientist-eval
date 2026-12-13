# Answer to Problem 1 (E)

## Security notion for a nonce‑based MAC

Let a nonce‑based MAC be the triple of PPT algorithms \((\text{KGen},\text{Tag},\text{Vfy})\) defined in part (D).  The appropriate security definition is **strong unforgeability under a chosen‑message attack with nonce freshness** (often abbreviated SUF‑CMA‑NF).

### Game description
1. **Setup** – The challenger runs \(K \leftarrow \text{KGen}(1^{\lambda})\) and gives the adversary implicit access to the tagging oracle.
2. **Query phase** – The adversary may adaptively request tags on pairs \((M_i, N_i)\).  For each query the challenger returns \(T_i = \text{Tag}(K, N_i, M_i)\).  All nonces supplied must be **distinct** (nonce‑freshness); i.e. \(N_i \neq N_j\) for \(i \neq j\).
3. **Forgery attempt** – After the query phase the adversary outputs a tuple \((M^*, N^*, T^*)\).
   The output is a **successful strong forgery** if:
   * \(\text{Vfy}(K, N^*, M^*, T^*) = 1\) (the tag verifies), and
   * the pair \((M^*, N^*)\) was never queried to the tagging oracle.

The adversary’s advantage is
\[
\operatorname{Adv}^{\text{SUF‑CMA‑NF}}_{\Pi}(\mathcal{A}) \;=\; \Pr[\mathcal{A}\ \text{wins the game}].
\]
The MAC scheme is considered secure if this advantage is negligible for every PPT adversary \(\mathcal{A}\).

### Remarks
- **Strong** unforgeability forbids re‑using a previously obtained tag on any *new* message–nonce pair, which is stricter than weak unforgeability.
- The **nonce‑freshness** condition reflects the requirement that the adversary never sees two tags generated with the same nonce under the same key; many constructions rely on this to reduce security to the underlying PRF.
