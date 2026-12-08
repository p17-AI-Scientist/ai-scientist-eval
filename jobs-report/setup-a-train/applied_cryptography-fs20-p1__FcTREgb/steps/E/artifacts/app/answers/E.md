A suitable notion is **strong unforgeability under chosen-message attack for nonce-respecting adversaries** (nonce-based SUF-CMA).

Let \(\Pi=(\mathrm{KGen},\mathrm{Tag},\mathrm{Vfy})\) be a nonce-based MAC scheme. Consider the following experiment with a probabilistic polynomial-time adversary \(A\):

1. A key \(K\leftarrow \mathrm{KGen}(1^\lambda)\) is generated.
2. \(A\) is given access to a tagging oracle \(\mathrm{Tag}(K,\cdot,\cdot)\). The adversary is **nonce-respecting**: it never makes two Tag queries with the same nonce.
3. At the end, \(A\) outputs a triple \((N^*,M^*,T^*)\).
4. \(A\) wins if
   \[
   \mathrm{Vfy}(K,N^*,M^*,T^*)=1,
   \]
   the forgery is fresh in the strong sense that \((N^*,M^*,T^*)\) was not returned by any previous Tag query, and the nonce \(N^*\) was not used in any previous Tag query.

The advantage of \(A\) is
\[
\operatorname{Adv}^{\mathrm{nMAC\text{-}suf\text{-}cma}}_{\Pi}(A)
=
\Pr[A \text{ wins}].
\]
The scheme is **strongly unforgeable** if for every PPT adversary \(A\), this advantage is negligible in \(\lambda\).

Equivalently, in the nonce-respecting setting one may say that \(A\) wins only if it produces a valid tuple with a fresh nonce; strong unforgeability means that even producing a new valid tag for a previously used nonce/message pair is considered a forgery, except when it is exactly a tag already returned by the Tag oracle.
