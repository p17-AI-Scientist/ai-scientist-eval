# Problem 2(A): IND-CPA and INT-CTXT definitions

Let \(\Pi=( \mathsf{Gen},\mathsf{Enc},\mathsf{Dec})\) be an authenticated encryption scheme. For concreteness, write the randomized, no-associated-data case; for a nonce-based or AD-based scheme, replace \(\mathsf{Enc}_K(m)\) by \(\mathsf{Enc}_K(N,A,m)\), include \((N,A)\) in all oracle inputs, and require the adversary to be nonce-respecting.

## IND-CPA security

### Game

For \(b\in\{0,1\}\), define:

\[
\begin{array}{l}
\underline{\mathrm{Exp}^{\mathrm{ind\text{-}cpa}\text{-}b}_{\Pi,\mathcal A}(\lambda)}\\
K\leftarrow \mathsf{Gen}(1^\lambda)\\
b' \leftarrow \mathcal A^{\mathrm{LR}_b(\cdot,\cdot)}(1^\lambda)\\
\text{return } b'
\end{array}
\]

The left-or-right oracle is

\[
\mathrm{LR}_b(m_0,m_1)=
\begin{cases}
\mathsf{Enc}_K(m_b), & \text{if } |m_0|=|m_1|,\\
\bot, & \text{otherwise}.
\end{cases}
\]

The adversary may make adaptive chosen-plaintext queries to \(\mathrm{LR}_b\). In the nonce-based setting, a query is \((N,A,m_0,m_1)\) with \(|m_0|=|m_1|\), the answer is \(\mathsf{Enc}_K(N,A,m_b)\), and no nonce \(N\) may be reused in encryption or left-or-right queries.

The IND-CPA advantage of \(\mathcal A\) is

\[
\mathrm{Adv}^{\mathrm{ind\text{-}cpa}}_{\Pi}(\mathcal A)
=
\left|
\Pr\!\left[\mathrm{Exp}^{\mathrm{ind\text{-}cpa}\text{-}1}_{\Pi,\mathcal A}(\lambda)=1\right]
-
\Pr\!\left[\mathrm{Exp}^{\mathrm{ind\text{-}cpa}\text{-}0}_{\Pi,\mathcal A}(\lambda)=1\right]
\right|.
\]

Equivalently, if the game samples \(b\leftarrow\{0,1\}\), runs \(\mathcal A\), and sets \(b'\) to the output, then
\[
\mathrm{Adv}^{\mathrm{ind\text{-}cpa}}_{\Pi}(\mathcal A)
=
2\left|\Pr[b'=b]-\frac12\right|.
\]

### Meaning

\(\Pi\) is IND-CPA secure if every probabilistic polynomial-time adversary \(\mathcal A\) has negligible advantage in \(\lambda\). Concretely, \(\Pi\) is \((t,q_e,\mu,\varepsilon)\)-IND-CPA secure if every adversary running in time at most \(t\), making at most \(q_e\) left-or-right/encryption queries of total plaintext length at most \(\mu\) bits, has

\[
\mathrm{Adv}^{\mathrm{ind\text{-}cpa}}_{\Pi}(\mathcal A)\le \varepsilon.
\]

Thus an IND-CPA-secure AE scheme ensures that an adversary with those resources cannot distinguish encryptions of equal-length messages better than guessing.

## INT-CTXT security

### Game

\[
\begin{array}{l}
\underline{\mathrm{Exp}^{\mathrm{int\text{-}ctxt}}_{\Pi,\mathcal A}(\lambda)}\\
K\leftarrow \mathsf{Gen}(1^\lambda)\\
S\leftarrow \varnothing\\
(N,A,C) \leftarrow \mathcal A^{\mathsf{Enc}_K(\cdot),\mathsf{Dec}_K(\cdot)}(1^\lambda)\\
\text{if } (N,A,C)\notin S \text{ and } \mathsf{Dec}_K(N,A,C)\ne \bot\\
\qquad \text{return } 1\\
\text{else return } 0
\end{array}
\]

Here \(S\) is the set of all ciphertexts/tuples \((N,A,C)\) returned by the encryption oracle during the game. Equivalently, the adversary wins if it makes a decryption query on a valid ciphertext/tuple that was never output by the encryption oracle. In the randomized no-AD case, ignore \(N,A\) and require only \(C\notin S\).

The INT-CTXT advantage is

\[
\mathrm{Adv}^{\mathrm{int\text{-}ctxt}}_{\Pi}(\mathcal A)
=
\Pr\!\left[\mathrm{Exp}^{\mathrm{int\text{-}ctxt}}_{\Pi,\mathcal A}(\lambda)=1\right].
\]

### Meaning

\(\Pi\) is INT-CTXT secure if every probabilistic polynomial-time adversary \(\mathcal A\) has negligible advantage in \(\lambda\). Concretely, \(\Pi\) is \((t,q_e,q_d,\mu,\varepsilon)\)-INT-CTXT secure if every adversary running in time at most \(t\), making at most \(q_e\) encryption queries and \(q_d\) decryption queries, with total query/response length at most \(\mu\) bits, satisfies

\[
\mathrm{Adv}^{\mathrm{int\text{-}ctxt}}_{\Pi}(\mathcal A)\le \varepsilon.
\]

Thus an INT-CTXT-secure AE scheme ensures that an adversary with those resources cannot create a new valid ciphertext except with probability at most \(\varepsilon\).

## AE security

An AE scheme is secure as an authenticated encryption scheme if it is both IND-CPA secure and INT-CTXT secure. Concretely, \(\Pi\) is \((t,q_e,q_d,\mu,\varepsilon)\)-AE secure if every adversary running in time at most \(t\), making at most \(q_e\) encryption/left-or-right queries and \(q_d\) decryption queries, with total data at most \(\mu\), satisfies

\[
\mathrm{Adv}^{\mathrm{ind\text{-}cpa}}_{\Pi}(\mathcal A)
+
\mathrm{Adv}^{\mathrm{int\text{-}ctxt}}_{\Pi}(\mathcal A)
\le \varepsilon.
\]

In the asymptotic formulation, \(\Pi\) is AE secure if both advantages are negligible in the security parameter \(\lambda\) for every probabilistic polynomial-time adversary; i.e., no feasible adversary with polynomial time and polynomially many encryption/decryption queries can break confidentiality of equal-length messages or forge a new valid ciphertext except with negligible probability.
