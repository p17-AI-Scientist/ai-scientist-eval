The concatenation removes the PRF’s masking of the hash value. In the intended Carter–Wegman construction the tag reveals only
\[
F(K_1,N)+H(K_2,M),
\]
so \(H(K_2,M)\) is hidden by the PRF output. With concatenation the tag is instead something like
\[
T=\bigl(F(K_1,N)\,\|\,H_{\mathrm{xpoly}}(K_2,M)\bigr),
\]
so the hash value \(H_{\mathrm{xpoly}}(K_2,M)\) is directly visible to the adversary. Since \(\mathrm{H}_{\mathrm{xpoly}}\) is an algebraic polynomial in the secret key \(K_2\), two chosen hash outputs suffice to recover \(K_2\).

Suppose the message vectors have length \(v\). Choose the two queries
\[
(N_1,M^{(0)})=(N_1,(0,\dots,0)),
\qquad
(N_2,M^{(1)})=(N_2,(0,\dots,0,1)),
\]
with distinct nonces \(N_1\neq N_2\). The tag oracle returns
\[
T_1=\bigl(P_1,H_0\bigr),
\qquad
T_2=\bigl(P_2,H_1\bigr),
\]
where \(P_i=F(K_1,N_i)\). For the two chosen messages,
\[
H_0
=
H_{\mathrm{xpoly}}(K_2,M^{(0)})
=
K_2^{\,v+1},
\]
while
\[
H_1
=
H_{\mathrm{xpoly}}(K_2,M^{(1)})
=
K_2^{\,v+1}+K_2.
\]
Therefore
\[
H_1-H_0=K_2,
\]
so the adversary immediately recovers the secret hash key
\[
K_2=H_1-H_0.
\]

Now let \(M=(a_1,\dots,a_v)\) be any target message. The adversary knows the PRF output \(P_1=F(K_1,N_1)\) from the first query, and can compute
\[
H_{\mathrm{xpoly}}(K_2,M)
=
K_2^{\,v+1}+a_1K_2^{\,v}+\cdots+a_vK_2
\]
because it knows \(K_2\). Hence it can output the forged tag
\[
T^*
=
\bigl(P_1,\;H_{\mathrm{xpoly}}(K_2,M)\bigr)
\]
for the nonce \(N_1\) and message \(M\). This tag passes verification: the first component equals \(F(K_1,N_1)\), and the second equals \(H_{\mathrm{xpoly}}(K_2,M)\).

For any message \(M\neq M^{(0)}\), this is a new valid tag and therefore a successful forgery. For \(M=M^{(0)}\), the adversary already obtained its valid tag in the first query. Thus, with only two chosen nonce/message queries, the adversary can compute valid tags for arbitrary messages. This shows that concatenating the PRF and the DUHF output completely breaks the Carter–Wegman MAC construction.
