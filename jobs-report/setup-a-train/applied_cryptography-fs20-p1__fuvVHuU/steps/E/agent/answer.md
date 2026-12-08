# Problem 1E: Security notion for nonce-based MACs

A suitable security notion is **strong unforgeability under chosen-message attack with nonce-respecting adversaries**, denoted \(\mathrm{SuF\text{-}CMA}\).

Let
\[
\Pi=(\mathsf{KGen},\mathsf{Tag},\mathsf{Vfy})
\]
be a nonce-based MAC with key space \(\mathcal K\), nonce space \(\mathcal N\), message space \(\mathcal M\), and tag space \(\mathcal T\).

Define the experiment \(\mathrm{SuF\text{-}CMA}_{\Pi}(A)\) as follows:

1. The challenger samples a key
   \[
   K\leftarrow \mathsf{KGen}.
   \]

2. The adversary \(A\) is given an oracle
   \[
   \mathsf{Tag}(K,\cdot,\cdot).
   \]
   It may make adaptively chosen queries \((N_i,M_i)\in\mathcal N\times\mathcal M\). It must be **nonce-respecting**, meaning that all nonces used in its tagging queries are distinct:
   \[
   N_i\neq N_j \quad\text{for all } i\neq j.
   \]
   For each query, \(A\) receives
   \[
   T_i\leftarrow \mathsf{Tag}(K,N_i,M_i).
   \]
   Let
   \[
   Q=\{(N_i,M_i,T_i)\}
   \]
   be the set of all query-response tuples.

3. At the end, \(A\) outputs a candidate forgery
   \[
   (N^*,M^*,T^*)\in \mathcal N\times\mathcal M\times\mathcal T.
   \]

4. The adversary wins if
   \[
   \mathsf{Vfy}(K,N^*,M^*,T^*)=1
   \]
   and
   \[
   (N^*,M^*,T^*)\notin Q.
   \]

The advantage of \(A\) is
\[
\mathsf{Adv}^{\mathrm{suf\text{-}cma}}_{\Pi}(A)
=
\Pr\bigl[A\text{ wins}\bigr].
\]

The scheme \(\Pi\) is **strongly unforgeable under chosen-message attack** if for every efficient nonce-respecting adversary \(A\), the advantage
\[
\mathsf{Adv}^{\mathrm{suf\text{-}cma}}_{\Pi}(A)
\]
is negligible.

This is a **strong** notion because \(A\) must produce a valid triple not previously returned by the tagging oracle. In particular, a new valid tag for an already queried nonce-message pair would also count as a forgery if the tagging algorithm were randomized; for deterministic tagging, the strong condition mainly rules out any fresh valid \((N^*,M^*,T^*)\) not among the recorded oracle outputs. The nonce-respecting restriction captures the intended use of nonces: the adversary is not allowed to obtain tags for two different messages under the same nonce during the chosen-message attack.
