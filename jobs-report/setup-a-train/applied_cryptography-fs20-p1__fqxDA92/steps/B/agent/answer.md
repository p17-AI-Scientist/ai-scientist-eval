Let \(H:\mathcal X'\to\mathcal X\) be a hash function. Define a MAC for messages in \(\mathcal X'\) by
\[
\operatorname{Tag}'(K,M)=F\bigl(K,H(M)\bigr)=F_K(H(M)),
\]
for \(K\in\{0,1\}^k\) and \(M\in\mathcal X'\), and verify by recomputing
\[
\operatorname{Verify}'(K,M,T)=1
\iff
T=F_K(H(M)).
\]

The required property on \(H\) is **collision resistance**: it should be computationally infeasible to find distinct \(M,M'\in\mathcal X'\) such that
\[
H(M)=H(M').
\]

Indeed, if such a collision can be found and an adversary obtains the tag \(T=F_K(H(M))\) for message \(M\), then the same tag \(T\) is also valid for the distinct message \(M'\), giving a strong forgery when the MAC is deterministic. Thus collision resistance of \(H\), together with the PRF security of \(F\), is sufficient for the hash-and-MAC construction to be strongly unforgeable.

\[
\boxed{\operatorname{Tag}'(K,M)=F_K(H(M)),\quad H\text{ collision-resistant}.}
\]
