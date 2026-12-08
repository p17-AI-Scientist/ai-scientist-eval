Let \(\Pi=(\mathcal K,\mathcal E,\mathcal D)\) be an authenticated-encryption scheme. For nonce-based AE, write \(C\leftarrow \mathcal E_K(N,M,A)\) and \(M/\bot\leftarrow \mathcal D_K(N,C,A)\), where \(A\) denotes associated data if present; for randomized AE omit \(N\). In the definitions below, all encryption queries use distinct nonces when the scheme is nonce-based, and associated data is treated as part of the query/ciphertext tuple.

## IND-CPA security

IND-CPA captures that an adversary with access to an encryption oracle cannot distinguish encryptions of two chosen plaintexts of the same length.

**Experiment \(\mathrm{Exp}^{\mathrm{ind\text{-}cpa}}_{\Pi,\mathcal A}(\lambda)\):**

1. \(K\leftarrow \mathcal K\).
2. \(b\leftarrow \{0,1\}\).
3. The adversary \(\mathcal A\) is given an encryption oracle \(\mathrm{Enc}_K(\cdot)\). It may make chosen-plaintext queries \((N,M,A)\), receiving \(C\leftarrow \mathcal E_K(N,M,A)\).
4. At some point \(\mathcal A\) submits a challenge query \((N^*,M_0,M_1,A^*)\) with \(|M_0|=|M_1|\), where \(N^*\) has not been used, and receives
   \[
   C^*\leftarrow \mathcal E_K(N^*,M_b,A^*).
   \]
5. After the challenge, \(\mathcal A\) may continue to make encryption queries, subject to the nonce restriction, and outputs a bit \(b'\).
6. The experiment outputs \(1\) if \(b'=b\), and \(0\) otherwise.

The IND-CPA advantage of \(\mathcal A\) is
\[
\mathrm{Adv}^{\mathrm{ind\text{-}cpa}}_{\Pi}(\mathcal A)
=
\left|\Pr[\mathrm{Exp}^{\mathrm{ind\text{-}cpa}}_{\Pi,\mathcal A}(\lambda)=1]-\frac12\right|
=
\left|\Pr[b'=1\mid b=1]-\Pr[b'=1\mid b=0]\right|.
\]

We say that \(\Pi\) is \((t,q_e,\mu,\varepsilon)\)-IND-CPA secure if every adversary \(\mathcal A\) running in time at most \(t\), making at most \(q_e\) encryption queries, and with total queried plaintext length at most \(\mu\) bits has
\[
\mathrm{Adv}^{\mathrm{ind\text{-}cpa}}_{\Pi}(\mathcal A)\le \varepsilon.
\]
The scheme is IND-CPA secure if, for all polynomially bounded resources \(t,q_e,\mu\) in the security parameter \(\lambda\), the advantage is negligible in \(\lambda\).

## INT-CTXT security

INT-CTXT captures that an adversary with access to an encryption oracle cannot produce a new ciphertext that decrypts successfully.

**Experiment \(\mathrm{Exp}^{\mathrm{int\text{-}ctxt}}_{\Pi,\mathcal A}(\lambda)\):**

1. \(K\leftarrow \mathcal K\).
2. Run \(\mathcal A\) with access to the encryption oracle \(\mathrm{Enc}_K(\cdot)\). Let \(S\) be the set of all ciphertexts returned by this oracle.
3. At the end, \(\mathcal A\) outputs a ciphertext tuple \((N^*,C^*,A^*)\).
4. The adversary wins if
   \[
   \mathcal D_K(N^*,C^*,A^*)\neq \bot
   \qquad\text{and}\qquad
   (N^*,C^*,A^*)\notin S.
   \]
   Equivalently, the adversary may be given a verification/decryption oracle and wins if it ever submits a ciphertext not previously returned by the encryption oracle that decrypts successfully. Both formulations define the same standard INT-CTXT notion.

The INT-CTXT advantage is
\[
\mathrm{Adv}^{\mathrm{int\text{-}ctxt}}_{\Pi}(\mathcal A)
=
\Pr[\mathrm{Exp}^{\mathrm{int\text{-}ctxt}}_{\Pi,\mathcal A}(\lambda)=1].
\]

We say that \(\Pi\) is \((t,q_e,q_d,\mu,\varepsilon)\)-INT-CTXT secure if every adversary \(\mathcal A\) running in time at most \(t\), making at most \(q_e\) encryption queries and at most \(q_d\) decryption/verification queries, and with total query length at most \(\mu\) bits has
\[
\mathrm{Adv}^{\mathrm{int\text{-}ctxt}}_{\Pi}(\mathcal A)\le \varepsilon.
\]
The scheme is INT-CTXT secure if, for all polynomially bounded resources \(t,q_e,q_d,\mu\) in \(\lambda\), the advantage is negligible in \(\lambda\).

## Security of an AE scheme

An AE scheme is secure if it is both IND-CPA secure and INT-CTXT secure. More formally, \(\Pi\) is \((t,q_e,q_d,\mu,\varepsilon)\)-AE secure if every adversary using at most those resources satisfies
\[
\mathrm{Adv}^{\mathrm{ind\text{-}cpa}}_{\Pi}(\mathcal A)\le \varepsilon_{\mathrm{cpa}}
\quad\text{and}\quad
\mathrm{Adv}^{\mathrm{int\text{-}ctxt}}_{\Pi}(\mathcal A)\le \varepsilon_{\mathrm{ctxt}},
\]
where \(\varepsilon_{\mathrm{cpa}}+\varepsilon_{\mathrm{ctxt}}\le \varepsilon\) (up to the usual convention for constant factors). Thus, for security in the asymptotic sense, both advantages must be negligible in the security parameter for every probabilistic polynomial-time adversary using polynomially bounded time and query resources.
