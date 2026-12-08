## Answer C

Suppose a PKE scheme \(\Pi=(\mathsf{KGen},\mathsf{Enc},\mathsf{Dec})\) has a deterministic encryption algorithm \(\mathsf{Enc}\). Then for every public key \(pk\) and message \(m\), there is a unique ciphertext
\[
\mathsf{Enc}(pk,m),
\]
because no randomness is used.

Consider the IND-CCA game. The adversary is given \(pk\) and must distinguish between encryptions of two equal-length messages \(m_0\) and \(m_1\). Since \(\mathsf{Enc}\) is deterministic and \(pk\) is public, the adversary can locally compute
\[
c_0=\mathsf{Enc}(pk,m_0)
\qquad\text{and}\qquad
c_1=\mathsf{Enc}(pk,m_1).
\]
It then submits \(m_0,m_1\) to the challenger and receives the challenge ciphertext
\[
c^*=\mathsf{Enc}(pk,m_b)
\]
for a hidden bit \(b\leftarrow\{0,1\}\).

Because encryption is deterministic, if \(b=0\), then \(c^*=c_0\); if \(b=1\), then \(c^*=c_1\). Therefore the adversary can determine \(b\) by comparing \(c^*\) with \(c_0\) and \(c_1\), and output
\[
b'=
\begin{cases}
0, & \text{if } c^*=c_0,\\
1, & \text{if } c^*=c_1.
\end{cases}
\]
This succeeds with probability \(1\) (assuming \(m_0\neq m_1\) are valid distinct equal-length messages, which is required for a meaningful PKE scheme). Hence its IND-CCA advantage is
\[
\mathsf{Adv}^{\mathrm{IND\text{-}CCA}}_{\Pi,\mathcal A}(\lambda)=1,
\]
which is not negligible.

Notice that the adversary does not need to make any decryption query at all, so the restriction that it may not query the challenge ciphertext \(c^*\) is irrelevant. The attack works already because the public key allows anyone to recompute deterministic ciphertexts. Therefore a PKE scheme with deterministic encryption cannot be IND-CCA secure. In fact, it is already not IND-CPA secure for the same reason.
