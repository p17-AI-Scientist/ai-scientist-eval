# Problem 1G: Forging the concatenated Carter–Wegman variant

Let the mis-implemented tag algorithm be
\[
\mathsf{Tag}'((K_1,K_2),N,M)
=
F(K_1,N)\,\|\,H_{\mathrm{xpoly}}(K_2,M),
\]
where \(\|\) denotes concatenation. Verification parses the received tag into a PRF part and a hash part and checks each part separately.

The crucial error is that concatenation **exposes the hash value directly**, instead of masking it by adding the PRF output. Hence two chosen-message queries already reveal two evaluations of
\[
H_{\mathrm{xpoly}}(K_2,\cdot),
\]
which can be used to recover \(K_2\).

Suppose messages have length \(v\), and write \(K=K_2\). Choose the two messages
\[
M^{(0)}=(0,\ldots,0),
\qquad
M^{(1)}=(1,0,\ldots,0).
\]
Choose two nonces \(N_0,N_1\)—if the oracle enforces nonce uniqueness, take them distinct. Query
\[
(N_0,M^{(0)}),
\qquad
(N_1,M^{(1)}),
\]
and receive tags
\[
T_0=P_0\,\|\,h_0,
\qquad
T_1=P_1\,\|\,h_1,
\]
where
\[
P_i=F(K_1,N_i),
\]
and
\[
h_0=H_{\mathrm{xpoly}}(K,M^{(0)})=K^{v+1},
\]
\[
h_1=H_{\mathrm{xpoly}}(K,M^{(1)})=K^{v+1}+K^v.
\]
Because the tags are concatenations, the adversary can read off \(h_0\) and \(h_1\).

Now compute
\[
d=h_1-h_0=K^v.
\]
If \(h_0=0\), then \(K^{v+1}=0\), so \(K=0\). In that case the hash value is zero for every message.

Otherwise \(K\neq0\), so \(d=K^v\neq0\), and the adversary recovers
\[
K=\frac{h_0}{d}
=
\frac{K^{v+1}}{K^v}.
\]
Thus, with only two chosen tag queries, the adversary learns the entire hash key \(K_2=K\).

Now let \(M^*=(b_1,\ldots,b_w)\) be any target message. Using the recovered \(K\), the adversary computes
\[
h^*
=
K^{w+1}+b_1K^w+\cdots+b_wK
=
H_{\mathrm{xpoly}}(K,M^*).
\]
It also knows at least one PRF value, for example \(P_0=F(K_1,N_0)\) from the first query. If \(M^*=M^{(0)}\), it instead uses \(P_1=F(K_1,N_1)\) from the second query, since then \((N_1,M^*)\) was not queried. More generally, the adversary chooses a previously queried nonce whose corresponding message was not \(M^*\), which is always possible with two queries unless both queried messages equal \(M^*\).

Finally, the adversary outputs
\[
(N,M^*,P\,\|\,h^*),
\]
where \(P\) is the corresponding known PRF value. Verification computes
\[
F(K_1,N)\,\|\,H_{\mathrm{xpoly}}(K_2,M^*)
=
P\,\|\,h^*,
\]
so the tag is accepted. Since this is a valid tag for a nonce-message pair not previously queried, it is a successful forgery.

Therefore, concatenating the PRF and DUHF outputs completely destroys the Carter–Wegman security guarantee: two chosen-message queries reveal enough information to recover the xpoly key and then forge valid tags for arbitrary messages.
