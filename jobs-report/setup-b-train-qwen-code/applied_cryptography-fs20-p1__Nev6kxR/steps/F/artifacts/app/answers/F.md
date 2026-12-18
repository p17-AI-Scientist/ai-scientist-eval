# Problem 1 – Question F

**Carter‑Wegman MAC construction**

- Let \(F : \mathcal{K}_1 \times \mathcal{N} \rightarrow \mathcal{T}\) be a pseudorandom function (PRF).
- Let \(H : \mathcal{K}_2 \times \mathcal{M} \rightarrow \mathcal{T}\) be an \(\epsilon\)-difference‑unpredictable hash function (\(\epsilon\)-DUHF) with respect to the group operation \(+\) on \(\mathcal{T}\).
- The secret key of the MAC is the pair \(K = (K_1, K_2)\).
- For a *fresh* nonce \(N \in \mathcal{N}\) and a message \(M \in \mathcal{M}\) the tag is
  \[\tau \;=\; F(K_1, N) \; + \; H(K_2, M).\]
- Verification recomputes the same expression and checks equality.

We analyse the security of this scheme against a PPT adversary \(\mathcal{A}\) that receives oracle access to the Tag algorithm on *fresh* nonces.  The adversary wins if it outputs a triple \((N^*, M^*, \tau^*)\) such that \(\tau^* = F(K_1,N^*) + H(K_2,M^*)\) and the triple was never returned by the Tag oracle.

The analysis splits into two exhaustive cases.

---
## Case (i) – Fresh nonce (\(N^*\) never queried)

When \(N^*\) has never been supplied to the Tag oracle, the value \(F(K_1,N^*)\) is completely unknown to the adversary.  Because \(F\) is a PRF, the distribution of \(F(K_1,N^*)\) is computationally indistinguishable from a uniform random element of \(\mathcal{T}\), even given an arbitrary number of other PRF evaluations on distinct inputs.

The adversary’s only way to produce a valid tag is to guess the unknown PRF output and add the (known) value \(H(K_2,M^*)\).  The probability of guessing the correct group element is exactly \(1/|\mathcal{T}|\).  If we replace \(F\) by a truly random function, the event “forge on a fresh nonce” occurs with probability at most \(1/|\mathcal{T}|\).  When \(F\) is a PRF, the adversary’s advantage can increase by at most its PRF distinguishing advantage \(\mathrm{Adv}^{\text{PRF}}_{F}(\mathcal{B})\) (where \(\mathcal{B}\) is the standard PRF distinguisher built from \(\mathcal{A}\)).

Hence
\[
\Pr[\text{forge on fresh nonce}] \le \frac{1}{|\mathcal{T}|} + \mathrm{Adv}^{\text{PRF}}_{F}(\mathcal{B}).
\]
In practice \(|\mathcal{T}|\) is exponential in the security parameter, so the term \(1/|\mathcal{T}|\) is negligible.

---
## Case (ii) – Reused nonce (\(N^*\) appears in a prior query)

Assume the adversary has previously queried the Tag oracle on the same nonce \(N\) (we drop the asterisk for readability).  The oracle returned a tag
\[\tau_{\text{oracle}} = F(K_1, N) + H(K_2, M_{\text{oracle}})\]
for some message \(M_{\text{oracle}}\) that the adversary chose.  Because the nonce is the same, the PRF contribution \(F(K_1,N)\) is also the same for every Tag query using \(N\).  Consequently, the adversary can compute the *difference* between the received tag and the unknown PRF value:
\[\tau_{\text{oracle}} - F(K_1,N) = H(K_2, M_{\text{oracle}}).\]
While the adversary does not know \(F(K_1,N)\), it can eliminate it by forming the **difference** of two tags obtained with the same nonce.  In a forgery attempt the adversary outputs a new message \(M^*\) (different from any queried one) together with a tag \(\tau^*\).  Validity requires
\[\tau^* = F(K_1,N) + H(K_2,M^*).\]
Subtracting the known oracle tag eliminates the PRF term:
\[\tau^* - \tau_{\text{oracle}} = H(K_2,M^*) - H(K_2,M_{\text{oracle}}).\]
Thus a successful forgery with a reused nonce is equivalent to the adversary producing a **difference** \(\delta = H(K_2,M^*) - H(K_2,M_{\text{oracle}})\) that matches the observed difference of the tags.  By definition of an \(\epsilon\)-DUHF, for any distinct messages \(M_{\text{oracle}} \neq M^*\) and any value \(\delta\) we have
\[\Pr_{K_2}[H(K_2,M^*) - H(K_2,M_{\text{oracle}}) = \delta] \le \epsilon.
\]
The adversary can choose \(\delta\) arbitrarily (it is forced to be the observed tag difference), but the probability that the keyed hash realizes exactly that difference is bounded by \(\epsilon\).  Therefore the probability of forging with a reused nonce is at most \(\epsilon\).

---
## Putting the two cases together
The overall forging advantage of any PPT adversary \(\mathcal{A}\) is the sum of the two mutually exclusive events:
\[
\Pr[\text{forge}] \le \underbrace{\Big(\frac{1}{|\mathcal{T}|}+\mathrm{Adv}^{\text{PRF}}_{F}(\mathcal{B})\Big)}_{\text{fresh nonce}} \;+\; \underbrace{\epsilon}_{\text{reused nonce}}.
\]
Both \(1/|\mathcal{T}|\) and \(\epsilon\) are negligible when the underlying primitives are chosen with appropriate parameters, and the PRF advantage is negligible by assumption.  Consequently the Carter‑Wegman MAC enjoys **strong unforgeability** under chosen‑message attacks with fresh nonces.

---
## High‑level intuition
* **Fresh nonce** – the adversary has never seen the PRF value for that nonce, so the tag looks like a random group element; guessing succeeds only with negligible probability.
* **Reused nonce** – the PRF part cancels out, leaving the adversary to predict the *difference* of two hash outputs.  The \(\epsilon\)-DUHF property guarantees that any such difference is unpredictable beyond the bound \(\epsilon\).

Thus, regardless of which case the adversary falls into, its success probability is limited by the security of the PRF plus the \(\epsilon\) bound of the DUHF, establishing the security of the Carter‑Wegman construction.
