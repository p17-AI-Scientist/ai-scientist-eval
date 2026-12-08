For messages \(M\in \mathcal X'\), define the MAC by first hashing and then applying the PRF:
\[
\operatorname{Tag}'(K,M)=F\bigl(K,H(M)\bigr),
\]
and verify by recomputing
\[
\operatorname{Vrfy}'(K,M,T)=1
\iff
T=F\bigl(K,H(M)\bigr).
\]

The required property on \(H\) is **collision resistance**: it should be computationally infeasible to find distinct \(M,M'\in\mathcal X'\) with
\[
H(M)=H(M').
\]
If \(H\) is collision resistant and \(F\) is a secure PRF, then the resulting MAC is strongly unforgeable. Indeed, any successful forgery on a new message \(M^*\) either gives a forgery for the original PRF-based MAC on the hashed value \(H(M^*)\), or yields a collision \(H(M^*)=H(M_i)\) for some previously queried message \(M_i\).

Thus:
\[
\boxed{
\operatorname{Tag}'(K,M)=F(K,H(M))
\quad\text{for }M\in\mathcal X',
}
\]
where \(H:\mathcal X'\to\mathcal X\) is collision resistant.
