Let the misimplemented scheme use the tag
\[
\operatorname{Tag}(K_1,K_2,N,M)
=
F(K_1,N)\,\|\,H_{\mathrm{xpoly}}(K_2,M),
\]
and let verification recompute both components and accept iff both match.

Because the two components are concatenated rather than combined with the group operation, the hash value \(H_{\mathrm{xpoly}}(K_2,M)\) is exposed directly in every tag. This leaks enough information to recover the hash key \(K_2\) from just two chosen queries.

Write the secret hash key as \(K\in\mathbb F\). Let messages have length \(v\), and choose the two message vectors
\[
M_0=(0,0,\dots,0),
\qquad
M_1=(0,0,\dots,0,1),
\]
i.e. they differ only in the last coordinate. Choose two distinct nonces \(N_0\neq N_1\), and query the Tag oracle on \((N_0,M_0)\) and \((N_1,M_1)\). The responses have the form
\[
T_0=(P_0\,\|\,H_0),
\qquad
T_1=(P_1\,\|\,H_1),
\]
where
\[
P_i=F(K_1,N_i),
\]
and
\[
H_0=H_{\mathrm{xpoly}}(K,M_0)=K^{v+1},
\]
while
\[
H_1=H_{\mathrm{xpoly}}(K,M_1)
=
K^{v+1}+K.
\]
Therefore
\[
H_1-H_0=(K^{v+1}+K)-K^{v+1}=K.
\]
Thus the adversary recovers the hash key
\[
K=H_1-H_0
\]
directly from the two tags.

Now the adversary can forge for any message \(M\). It uses the first nonce \(N_0\) and the already observed PRF component \(P_0=F(K_1,N_0)\), and computes
\[
H^*=H_{\mathrm{xpoly}}(K,M)
\]
using the recovered key \(K\). It then outputs
\[
T^*=P_0\,\|\,H^*.
\]
The verifier checks
\[
F(K_1,N_0)=P_0
\]
and
\[
H_{\mathrm{xpoly}}(K,M)=H^*,
\]
so it accepts \(T^*\) as a valid tag for \((N_0,M)\).

For any message \(M\neq M_0\), this is a new valid forgery. For \(M=M_0\), the adversary already knows the valid tag from the first query. Hence, after only two chosen nonce/message queries, the adversary can produce valid tags for arbitrary messages.

The attack works because concatenating the PRF output and the DUHF output exposes the DUHF value instead of masking it with a one-time pad.
