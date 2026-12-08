## Generic security

In this context, *generic security* of a composition means that the composed AE scheme is secure whenever its components satisfy their standard security notions, without making any further assumptions about how those components are implemented. For E\&M this would mean:

> If the encryption scheme is IND-CPA secure and the MAC is strongly unforgeable under chosen-message attack (sUF-CMA), then E\&M is an AE-secure scheme.

Equivalently, the construction should be a secure AE scheme for *all* IND-CPA-secure encryption schemes and *all* sUF-CMA-secure MAC schemes, using only independent keys and treating the components as black boxes.

E\&M does **not** have this property. A MAC is only required to be unforgeable; it is not required to hide the message. In particular, many secure MACs are deterministic, and then the tag leaks equality of plaintexts. The E\&M construction sends this tag in the clear, so confidentiality can fail.

## Counterexample showing E\&M is not generically secure

Let \(F:\{0,1\}^\lambda\times\{0,1\}^*\to\{0,1\}^\lambda\) be a pseudorandom function. Define the MAC scheme by

\[
\mathrm{KGen}_M(1^\lambda):\ K\leftarrow\{0,1\}^\lambda,
\qquad
\mathrm{Tag}_K(m)=F_K(m),
\qquad
\mathrm{Vfy}_K(m,T)=1 \iff T=\mathrm{Tag}_K(m).
\]

This is a deterministic sUF-CMA-secure MAC under the standard PRF assumption.

Let \(\Pi_E\) be any IND-CPA-secure encryption scheme, for example CTR mode with a random IV/nonce. Keys \(K_E\) and \(K_M\) are chosen independently.

In the E\&M composition, encryption is

\[
\mathrm{AE\text{-}Enc}_{K_E,K_M}(m)
=
\bigl(C,T\bigr)
=
\bigl(\mathrm{Enc}_{K_E}(m),\ \mathrm{Tag}_{K_M}(m)\bigr),
\]

so the tag of the plaintext is transmitted in the clear.

Now consider the following IND-CPA adversary for the E\&M scheme. Choose two distinct equal-length messages \(m_0,m_1\). The adversary makes two left-or-right queries:

1. Query \((m_0,m_0)\), receiving \((C,T)\).
2. Query \((m_0,m_1)\), receiving \((C',T')\).
3. If \(T'=T\), output \(0\); otherwise output \(1\).

If the challenge bit is \(b=0\), then the second plaintext is \(m_0\), so because the MAC is deterministic,

\[
T'=\mathrm{Tag}_{K_M}(m_0)=T,
\]

and the adversary outputs \(0\), which is correct.

If the challenge bit is \(b=1\), then the second plaintext is \(m_1\), and the adversary outputs \(1\) unless

\[
\mathrm{Tag}_{K_M}(m_1)=\mathrm{Tag}_{K_M}(m_0).
\]

Thus, letting

\[
\delta=\Pr\bigl[\mathrm{Tag}_{K_M}(m_0)=\mathrm{Tag}_{K_M}(m_1)\bigr],
\]

the adversary’s success probability is

\[
\Pr[\text{correct}]
=
\frac12\cdot 1
+
\frac12\cdot(1-\delta)
=
1-\frac{\delta}{2}.
\]

Hence its IND-CPA advantage is

\[
\mathrm{Adv}^{\mathrm{ind\text{-}cpa}}_{\mathrm{E\&M}}(\mathcal A)
=
2\left|\Pr[\text{correct}]-\frac12\right|
=
1-\delta.
\]

Since \(F\) is a PRF, for distinct \(m_0,m_1\) the collision probability \(\delta\) is negligible. Therefore the advantage is non-negligible, in fact close to \(1\). So the E\&M composition is not IND-CPA secure, even though both components are secure under their standard definitions.

Therefore E\&M is **not generically secure**: security of the encryption scheme and of the MAC does not by itself imply security of E\&M. Additional assumptions—such as requiring a private/randomized MAC or a stronger encryption notion—would be needed.
