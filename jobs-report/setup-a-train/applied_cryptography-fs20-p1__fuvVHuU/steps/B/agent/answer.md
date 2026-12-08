Define the MAC scheme for messages \(M\in\mathcal X'\) by
\[
\mathsf{Tag}'(K,M)=F(K,H(M)),
\]
and verification by
\[
\mathsf{Vrfy}'(K,M,T)=1 \iff T=F(K,H(M)).
\]

The required property of \(H\) is that it is **collision-resistant**: it should be computationally infeasible for an adversary to find distinct messages \(M_0,M_1\in\mathcal X'\) such that
\[
H(M_0)=H(M_1).
\]
Equivalently, in the ideal exact-security sense, \(H\) should be injective on \(\mathcal X'\). If \(H\) has a collision \(H(M_0)=H(M_1)\), then an adversary can query \(M_0\), obtain the tag \(T=F(K,H(M_0))\), and output \((M_1,T)\) as a strong forgery, since \(M_1\neq M_0\) but
\[
F(K,H(M_1))=F(K,H(M_0))=T.
\]
Thus collision resistance (or injectivity for a deterministic guarantee) is the property needed for strong unforgeability.
