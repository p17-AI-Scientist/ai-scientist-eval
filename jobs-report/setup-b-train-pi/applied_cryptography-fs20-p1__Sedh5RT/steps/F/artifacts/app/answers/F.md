# Problem 1 – Question F

## Carter‑Wegman MAC
The scheme uses two independent secret keys \(K_1\in\mathcal{K}_1\) and \(K_2\in\mathcal{K}_2\).
* **PRF**: \(F : \mathcal{K}_1 \times \mathcal{N} \rightarrow \mathcal{T}\) (outputs lie in a group \((\mathcal{T},+ )\)).
* **\(\epsilon\)-DUHF**: \(H : \mathcal{K}_2 \times \mathcal{M} \rightarrow \mathcal{T}\).

The three algorithms are
* **KGen**: choose \(K_1 \gets \mathcal{U}(\mathcal{K}_1)\), \(K_2 \gets \mathcal{U}(\mathcal{K}_2)\) and output \(K = (K_1,K_2)\).
* **Tag**: on input a message \(M\) and a public nonce \(N\) compute
  \[\tau \;=\; F(K_1, N) \;+\; H(K_2, M) \;\in\; \mathcal{T}.\]
* **Vfy**: accept iff the supplied tag equals the value above.

The security proof follows the classic **Carter‑Wegman** argument: a forgery must either break the PRF or break the \(\epsilon\)-DUHF property.  We analyse the two possible situations.

---

## Case (i): Fresh nonce (\(N^*\) never queried)
The adversary has never seen the PRF value \(F(K_1, N^*)\).  A forged tag must be of the form
\[\tau^* = F(K_1, N^*) + H(K_2, M^*).\]
From the adversary’s point of view the value \(F(K_1, N^*)\) is a **uniformly random** group element that is independent of everything it has observed (because a PRF is indistinguishable from a random function).  Hence, even if the adversary knows \(H(K_2, M^*)\), the only way to output the correct \(\tau^*\) is to guess the random mask \(F(K_1, N^*)\).

*Probability bound.*  For a group of size \(|\mathcal{T}|\) the probability of guessing the correct value is at most \(1/|\mathcal{T}|\).  More formally, we construct a PRF‑distinguishing adversary \(B\) that forwards the adversary’s queries to its own oracle.  If the oracle is a true PRF, the forgery succeeds with probability at most \(1/|\mathcal{T}|\); if the oracle is a random function, the success probability is exactly \(1/|\mathcal{T}|\).  The difference between the two probabilities is bounded by the PRF advantage \(\mathrm{Adv}^{\text{prf}}_F(B)\).  Therefore
\[
\Pr[\text{forge with fresh }N^*] \le \mathrm{Adv}^{\text{prf}}_F(B) + \frac{1}{|\mathcal{T}|}.
\]
Thus a successful forgery in this case would break the PRF security.

---

## Case (ii): Re‑used nonce (\(N^*\) appears in a previous Tag query)
Assume the adversary queried the Tag oracle on some pair \((M_i, N^*)\) and obtained the tag
\[\tau_i = F(K_1, N^*) + H(K_2, M_i).\]
Now it outputs a forgery \((M^*, N^*, \tau^*)\) with the **same nonce** \(N^*\) but a *different* message (or a different tag for the same message).  Subtracting the two equations eliminates the PRF term:
\[\tau^* - \tau_i \;=\; H(K_2, M^*) - H(K_2, M_i).\]
The left‑hand side is a value the adversary can compute (it knows both tags).  Consequently, forging reduces to **predicting the difference** between the DUHF outputs on two distinct messages.

The \(\epsilon\)-DUHF property guarantees that for any fixed difference \(\delta\) and any distinct messages \(m_1,m_2\)
\[\Pr_{K_2}[ H(K_2,m_1) - H(K_2,m_2) = \delta ] \le \epsilon.
\]
Here the adversary chooses \(m_1=M^*,\; m_2=M_i\) and the required difference is \(\delta = \tau^* - \tau_i\).  Hence the probability that the equality holds – i.e., the forgery is accepted – is at most \(\epsilon\).

Formally we can build a DUHF‑distinguishing adversary \(C\) that receives a key \(K_2\) and an oracle for either \(H(K_2,\cdot)\) or a truly random function.  It simulates the Tag oracle using the known PRF value \(F(K_1,N^*)\) (which can be obtained from the challenger or guessed, but the key point is that the PRF value cancels out).  If the oracle is the real DUHF, the forgery succeeds with probability at most \(\epsilon\); if the oracle is random, the difference between two independent random group elements is uniformly distributed, giving success probability exactly \(1/|\mathcal{T}|\).  The overall advantage is therefore bounded by \(\epsilon + 1/|\mathcal{T}|\), which is negligible when \(\epsilon\) is negligible and \(|\mathcal{T}|\) is exponential.

---

## Putting the two cases together
Let \(q\) be the number of Tag queries the adversary makes.  The overall forgery advantage satisfies
\[
\Adv^{\text{su}}_{\text{CW‑MAC}}(\mathcal{A}) \;
\le\; \Adv^{\text{prf}}_{F}(B) \;+\; q\,\epsilon \;+\; \frac{1}{|\mathcal{T}|}.
\]
* The first term covers case (i) (fresh nonce).
* The second term accounts for every possible reuse of a nonce; each such reuse is bounded by \(\epsilon\) because of the DUHF property.
* The last term is the negligible probability of guessing the PRF output when the nonce is fresh.

When \(F\) is a secure PRF, \(\epsilon\) is negligible, and \(|\mathcal{T}|\) is exponential, the right‑hand side is negligible.  Hence the Carter‑Wegman construction yields a **strongly unforgeable nonce‑based MAC**.

---

*This high‑level argument explains why a forgery either breaks the PRF (case i) or violates the \(\epsilon\)-DUHF bound (case ii), giving security of the overall MAC.*
