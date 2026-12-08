## Question B

Let \(\Pi=(\mathsf{KGen},\mathsf{Enc},\mathsf{Dec})\) be a public-key encryption scheme. The standard notion is **indistinguishability under adaptive chosen-ciphertext attack**, denoted \(\mathrm{IND\text{-}CCA}\) (more precisely \(\mathrm{IND\text{-}CCA2}\)). It is defined by the following game between a challenger and an adversary \(\mathcal A\).

### The \(\mathrm{IND\text{-}CCA}\) game

1. **Setup.** The challenger runs \((\mathsf{pk},\mathsf{sk})\leftarrow\mathsf{KGen}(1^\lambda)\) and gives the public key \(\mathsf{pk}\) to \(\mathcal A\).
2. **Pre-challenge decryption queries.** The adversary may adaptively query a decryption oracle
   \[
   \mathcal O_{\mathsf{Dec}}(c)=\mathsf{Dec}_{\mathsf{sk}}(c)
   \]
   on any ciphertext \(c\) of its choice.
3. **Challenge.** The adversary chooses two messages \(m_0,m_1\in\mathcal M_{\mathsf{pk}}\) with
   \[
   |m_0|=|m_1|.
   \]
   The challenger samples a uniformly random bit \(b\leftarrow\{0,1\}\), computes
   \[
   c^*\leftarrow\mathsf{Enc}_{\mathsf{pk}}(m_b),
   \]
   and returns \(c^*\) to \(\mathcal A\).
4. **Post-challenge decryption queries.** The adversary may continue to query the decryption oracle on arbitrary ciphertexts \(c\), except that it is not allowed to query the challenge ciphertext \(c^*\) itself. (Equivalently, the oracle refuses such a query.)
5. **Guess.** The adversary outputs a bit \(b'\).

The adversary wins if \(b'=b\). Its advantage is
\[
\mathsf{Adv}^{\mathrm{IND\text{-}CCA}}_{\Pi,\mathcal A}(\lambda)
=
\left|
\Pr\bigl[b'=1\mid b=1\bigr]
-
\Pr\bigl[b'=1\mid b=0\bigr]
\right|,
\]
or equivalently
\[
\mathsf{Adv}^{\mathrm{IND\text{-}CCA}}_{\Pi,\mathcal A}(\lambda)
=
\left|
2\Pr[b'=b]-\frac12
\right|
\cdot 2
=
\left|2\Pr[b'=b]-1\right|.
\]

The scheme \(\Pi\) is \(\mathrm{IND\text{-}CCA}\)-secure if for every probabilistic polynomial-time adversary \(\mathcal A\), the advantage \(\mathsf{Adv}^{\mathrm{IND\text{-}CCA}}_{\Pi,\mathcal A}(\lambda)\) is negligible in \(\lambda\).

### \((q_d,t,\epsilon)\)-security

We say that \(\Pi\) is \((q_d,t,\epsilon)\)-\(\mathrm{IND\text{-}CCA}\)-secure if for every adversary \(\mathcal A\) that runs in time at most \(t\) and makes at most \(q_d\) decryption-oracle queries, it holds that
\[
\mathsf{Adv}^{\mathrm{IND\text{-}CCA}}_{\Pi,\mathcal A}(\lambda)\le \epsilon.
\]
Here \(q_d\), \(t\), and \(\epsilon\) may be functions of the security parameter \(\lambda\). Thus the definition bounds the success probability of any adversary with bounded running time and bounded access to the decryption oracle.

### Why \(\mathrm{IND\text{-}CCA}\) is important in practice

The chosen-ciphertext model captures an active attacker who can observe or influence decryption of ciphertexts other than the challenge ciphertext. Such an attacker can modify ciphertexts, inject ciphertexts into a protocol, and learn whether decryption succeeds or what error occurs. This models real attacks such as padding-oracle attacks, error-message side channels, and protocol interactions where the victim decrypts attacker-supplied data.

\(\mathrm{IND\text{-}CPA}\) security only protects against a passive eavesdropper and is insufficient in this setting. In particular, many natural PKE schemes are malleable. For example, textbook RSA encryption of \(m\) is \(c=m^e\bmod N\). Given a challenge ciphertext \(c^*=(m_b)^e\bmod N\), an attacker can choose \(r\) and compute
\[
c'=c^*\cdot r^e=(m_b r)^e \pmod N.
\]
If it can obtain the decryption of \(c'\neq c^*\), it learns \(m_b r\bmod N\) and hence recovers \(m_b\). This is a chosen-ciphertext attack; therefore raw RSA is not \(\mathrm{IND\text{-}CCA}\)-secure. Practical RSA encryption must use a randomized, CCA-secure padding such as RSA-OAEP, or a CCA-secure KEM combined with a DEM.

Thus \(\mathrm{IND\text{-}CCA}\) security ensures confidentiality even against active attackers with decryption-oracle access, prevents malleability-based attacks, and is the appropriate notion when encryption is composed inside larger protocols. In practice one should use CCA-secure schemes such as RSA-OAEP or CCA-secure KEM/DEM constructions.
