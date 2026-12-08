**Generic security.** A composition method is *generically secure* if it yields an AE-secure scheme whenever its components have only their standard, minimal security properties. For E\&M this would mean:

> For every encryption scheme \(\Pi_E\) that is IND-CPA secure and every MAC \(\Pi_M\) that is UF-CMA secure, the E\&M composition is AE-secure.

E\&M is not generically secure because there exist an IND-CPA-secure encryption scheme and a UF-CMA-secure MAC whose E\&M composition is not IND-CPA secure, hence not AE-secure.

**Counterexample.** Let \(F\) be a secure PRF and define a deterministic MAC by
\[
\mathrm{Tag}_K(M)=F_K(M),\qquad
\mathrm{Vfy}_K(M,T)=1 \iff T=F_K(M).
\]
This MAC is UF-CMA secure under the PRF assumption. It provides no privacy, which is allowed by the MAC security definition.

Let \(\Pi_E=(\mathrm{KGen}_E,\mathrm{Enc},\mathrm{Dec})\) be any IND-CPA-secure randomized encryption scheme, for example a randomized one-time-pad/CTR-style scheme with a fresh random nonce. In E\&M, encryption of \(M\) is
\[
(C,T)=\bigl(\mathrm{Enc}_{K_E}(M),\ \mathrm{Tag}_{K_M}(M)\bigr)
=\bigl(\mathrm{Enc}_{K_E}(M),\ F_{K_M}(M)\bigr).
\]
The tag \(T\) is a deterministic function of the plaintext \(M\).

**IND-CPA attack on E\&M.** Choose two distinct equal-length messages \(M_0\neq M_1\). The adversary does the following:

1. Query the encryption oracle on \(M_0\), receiving
   \[
   (C_0,T_0)=\bigl(\mathrm{Enc}_{K_E}(M_0),\ F_{K_M}(M_0)\bigr).
   \]
2. Submit the challenge pair \((M_0,M_1)\), receiving
   \[
   (C^*,T^*)=\bigl(\mathrm{Enc}_{K_E}(M_b),\ F_{K_M}(M_b)\bigr).
   \]
3. If \(T^*=T_0\), output \(0\); otherwise output \(1\).

If \(b=0\), then \(T^*=F_{K_M}(M_0)=T_0\) always, so the adversary outputs \(0\) and is correct.

If \(b=1\), then \(T^*=F_{K_M}(M_1)\). Since \(F_{K_M}\) is a secure PRF and \(M_1\neq M_0\), the probability that \(F_{K_M}(M_1)=F_{K_M}(M_0)\) is negligible. Equivalently, if this collision happened with non-negligible probability, then using the oracle value \(T_0=F_{K_M}(M_0)\), the adversary could output \((M_1,T_0)\) as a MAC forgery, contradicting UF-CMA security.

Thus
\[
\Pr[\text{adversary wins}]
=
\frac12\Pr[T^*=T_0\mid b=0]
+
\frac12\Pr[T^*\neq T_0\mid b=1]
=
\frac12\cdot 1+\frac12\cdot(1-\mathrm{negl}(\lambda))
=
1-\mathrm{negl}(\lambda).
\]
Therefore
\[
\mathrm{Adv}^{\mathrm{ind\text{-}cpa}}_{\mathrm{E\&M}}(\mathcal A)
\ge \frac12-\mathrm{negl}(\lambda),
\]
which is non-negligible. Hence the E\&M composition is not IND-CPA secure and therefore is not AE-secure. This proves that E\&M is not generically secure.
