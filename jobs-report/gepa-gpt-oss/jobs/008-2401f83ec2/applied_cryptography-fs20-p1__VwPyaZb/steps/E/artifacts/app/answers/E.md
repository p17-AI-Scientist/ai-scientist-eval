# Question E – Security notion for nonce‑based MAC schemes

A **nonce‑based MAC** consists of three PPT algorithms \((\mathsf{KGen},\mathsf{Tag},\mathsf{Vfy})\) that incorporate a public nonce \(N\) in the tagging process.  The appropriate security notion is **strong unforgeability under a chosen‑tag (nonce‑fresh) attack** (often abbreviated **SUF‑CMA** with nonce freshness).  The definition is given below.

---
## Formal definition (SUF‑CMA for nonce‑based MACs)

1. **Key generation** – The challenger runs \(K \gets \mathsf{KGen}(1^\lambda)\) where \(\lambda\) is the security parameter.

2. **Tag oracle** – The adversary \(\mathcal{A}\) receives oracle access to \(\mathsf{Tag}(K,\cdot,\cdot)\).  Each query consists of a pair \((N,M)\) where:
   - \(N \in \mathcal{N}\) is a nonce, and
   - \(M \in \mathcal{M}\) is a message.
   The oracle **rejects** any query that re‑uses a nonce already supplied in a previous query; thus the set of queried nonce‑message pairs \(\mathcal{Q}\) always contains distinct nonces.
   For a valid query the oracle returns \(T = \mathsf{Tag}(K,N,M)\).

3. **Forgery output** – After at most \(q\) Tag queries, \(\mathcal{A}\) outputs a triple \((N^*,M^*,T^*)\).

4. **Winning condition** – \(\mathcal{A}\) wins if:
   \[
   \mathsf{Vfy}(K, N^*, M^*, T^*) = 1 \quad\text{and}\quad (N^*,M^*) \notin \mathcal{Q}.
   \]
   The nonce in the forgery must be fresh (not previously queried) or the message must differ from any previously queried pair with the same nonce; both are allowed as long as the exact \((N^*,M^*)\) pair has not been seen.

5. **Advantage** – The advantage of \(\mathcal{A}\) is
   \[
   \text{Adv}^{\text{SUF‑CMA}}_{\Pi}(\mathcal{A}) = \Pr[\mathcal{A}\;\text{wins}].
   \]
   The MAC scheme \(\Pi\) is **secure** if for every PPT adversary \(\mathcal{A}\) there exists a negligible function \(\mathsf{negl}(\cdot)\) such that
   \[
   \text{Adv}^{\text{SUF‑CMA}}_{\Pi}(\mathcal{A}) \le \mathsf{negl}(\lambda).
   \]

---
## Intuition
- **Strong**: the adversary may not only forge a new message for a previously seen nonce, but also output a *different* valid tag for a previously queried \((N,M)\).  This is stronger than ordinary existential unforgeability.
- **Nonce freshness**: requiring the oracle to reject repeated nonces forces the adversary to respect the “used‑once” property of the scheme; a violation would trivially break security because re‑using a nonce with the same key often leads to trivial forgeries.
- **Chosen‑tag**: the adversary can adaptively request tags for any messages of its choice under fresh nonces, modelling realistic usage where a legitimate sender creates many authenticated messages.

---
## Summary
The suitable security notion for a nonce‑based MAC is **strong unforgeability under a chosen‑tag attack with the restriction that each nonce supplied to the tag oracle is fresh**.  The definition captures the requirement that no efficient adversary can output a new valid (nonce, message, tag) triple that was not previously queried, even when allowed to obtain many authentic tags on distinct nonces.
