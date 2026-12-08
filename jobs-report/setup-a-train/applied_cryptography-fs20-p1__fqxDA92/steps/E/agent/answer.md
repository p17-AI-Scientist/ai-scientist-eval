A suitable security notion is **nonce-based strong unforgeability under chosen-message attack**, denoted \(\mathrm{nSUF\text{-}CMA}\).

Formally, consider the following game between an adversary \(A\) and a challenger:

1. The challenger samples \(K\leftarrow \mathrm{KGen}()\).
2. The adversary \(A\) is given access to a tagging oracle
   \[
   \mathcal O_{\mathrm{Tag}}(N,M)=\mathrm{Tag}(K,N,M).
   \]
   The adversary is **nonce-respecting**: if it makes tagging queries \((N_1,M_1),\dots,(N_q,M_q)\), then the nonces \(N_1,\dots,N_q\) are pairwise distinct.
3. Let
   \[
   Q=\{(N_i,M_i,T_i): T_i=\mathrm{Tag}(K,N_i,M_i)\}
   \]
   be the set of query/response triples obtained by \(A\).
4. At the end, \(A\) outputs a triple \((N^*,M^*,T^*)\). It wins if
   \[
   \mathrm{Vfy}(K,N^*,M^*,T^*)=1
   \quad\text{and}\quad
   (N^*,M^*,T^*)\notin Q.
   \]

The advantage of \(A\) is
\[
\operatorname{Adv}^{\mathrm{nSUF\text{-}CMA}}_{\Pi}(A)
=
\Pr[A\text{ wins}].
\]
The nonce-based MAC scheme \(\Pi=(\mathrm{KGen},\mathrm{Tag},\mathrm{Vfy})\) is **strongly unforgeable** if for every probabilistic polynomial-time nonce-respecting adversary \(A\), the advantage \(\operatorname{Adv}^{\mathrm{nSUF\text{-}CMA}}_{\Pi}(A)\) is negligible in the security parameter.

Intuitively, even after seeing valid tags for many distinct nonces and messages of its choice, the adversary cannot produce any new valid nonce/message/tag triple. In particular, it cannot produce a valid tag for a new message under a previously used nonce, nor can it produce a different valid tag for a previously queried nonce/message pair.
