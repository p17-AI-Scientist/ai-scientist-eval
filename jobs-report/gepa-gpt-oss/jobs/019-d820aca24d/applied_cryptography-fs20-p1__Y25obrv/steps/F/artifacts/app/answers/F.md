# Question F – Security intuition for the Carter‑Wegman MAC

The Carter‑Wegman MAC combines
* a pseudorandom function \(F : \mathcal{K}_1 \times \mathcal{N} \to \mathcal{T}\) (output in the group \((\mathcal{T},+ )\)), and
* an \(\epsilon\)-difference‑unpredictable hash function \(H : \mathcal{K}_2 \times \mathcal{M} \to \mathcal{T}\).

For a key pair \((K_1,K_2)\) the tag on a message \(M\) with nonce \(N\) is
\[
   \operatorname{Tag}(K_1,K_2,N,M) \;=\; F(K_1,N) \;+\; H(K_2,M) \; .
\]
The verification algorithm checks exactly this equality.
We argue informally why an adversary \(\mathcal A\) that obtains tags for chosen \((N,M)\) pairs cannot forge a new valid pair.
The analysis splits into the two natural cases.

---

## Case (i) – Fresh nonce (\(N^*\) never queried)

*The adversary has never seen the PRF value \(F(K_1,N^*)\).*  All tags it observed are of the form
\[t_i = F(K_1,N_i) + H(K_2,M_i)\]
with \(N_i \neq N^*\).
When \(\mathcal A\) outputs a forgery \((N^*,M^*,T^*)\) it must satisfy
\[T^* = F(K_1,N^*) + H(K_2,M^*) .\tag{1}\]
Because \(N^*\) is fresh, the value \(F(K_1,N^*)\) is a *new* output of the PRF, independent of everything the adversary has seen.  If we replace \(F\) by a truly random function, the term \(F(K_1,N^*)\) is a uniform, unknown element of \(\mathcal{T}\).  The only way for \(\mathcal A\) to satisfy (1) is to guess this random group element.

Hence the probability of success in this case is bounded by the PRF distinguishing advantage of \(\mathcal A\) plus the trivial guessing probability \(1/|\mathcal{T}|\).  Formally, let \(\mathcal B\) be a PRF distinguisher that runs \(\mathcal A\) and answers its tag queries with the given oracle (either the real PRF or a random function).  Then
\[\Pr[\text{forge with fresh nonce}] \le \text{Adv}^{\text{PRF}}_{\mathcal B}(\lambda) + \frac{1}{|\mathcal{T}|} ,\]
which is negligible when \(F\) is a secure PRF and \(|\mathcal{T}|\) is large (e.g. \(2^{128}\)).

---

## Case (ii) – Re‑used nonce (\(N^* = N_j\) for some queried nonce)

Now the adversary knows the PRF contribution for that nonce because it received a tag
\[t_j = F(K_1,N_j) + H(K_2,M_j)\]
for some message \(M_j\).  It can compute the PRF term by subtracting the hash contribution **if** it knows \(H(K_2,M_j)\); however, \(H\) is keyed and the adversary does **not** know \(K_2\).  What the adversary can do is use the *difference* of two tags that share the same nonce:
\[t_j - t_{j'} = H(K_2,M_j) - H(K_2,M_{j'}) .\tag{2}\]
If it attempts to forge a new pair \((N_j,M^*,T^*)\) it must output a tag satisfying
\[T^* = F(K_1,N_j) + H(K_2,M^*) .\tag{3}\]
Subtracting the known tag \(t_j\) from (3) yields
\[T^* - t_j = H(K_2,M^*) - H(K_2,M_j) .\]
Thus forging reduces to producing a *specific* difference \(\delta = H(K_2,M^*) - H(K_2,M_j)\) that matches the left‑hand side, which the adversary can compute from its chosen \(T^*\).

The \(\epsilon\)-DUHF property guarantees that for any two distinct messages \(M^*\neq M_j\) and any target difference \(\delta\),
\[
    \Pr_{K_2}[ H(K_2,M^*) - H(K_2,M_j) = \delta ] \;\le\; \epsilon .
\]
Therefore, even given the PRF term, the probability that the adversary can correctly guess the required hash difference is at most \(\epsilon\).  The only other way to win would be to reuse the *exact* same message \(M_j\), which is prohibited by the *strong* unforgeability requirement (the pair \((N_j,M_j)\) was already queried).

Consequently, the success probability in the reused‑nonce case is bounded by \(\epsilon\).

---

## Overall security bound

Putting the two cases together, for any PPT adversary \(\mathcal A\) making at most \(q\) tag queries we obtain
\[
   \text{Adv}^{\text{SUF}}_{\mathcal A} \;\le\; \text{Adv}^{\text{PRF}}_{\mathcal B} + \epsilon + \frac{1}{|\mathcal{T}|},
\]
where \(\mathcal B\) is the PRF distinguisher constructed in case (i).  When \(F\) is a secure PRF, \(\epsilon\) is negligible (by definition of the DUHF), and \(|\mathcal{T}|\) is exponential in the security parameter, the right‑hand side is negligible.  Hence the Carter‑Wegman construction yields a strongly unforgeable nonce‑based MAC.

---

**Intuition recap**
* With a *fresh* nonce the tag contains an unknown PRF output, forcing the attacker to guess a random group element.
* With a *reused* nonce the PRF part cancels out, leaving the attacker to guess a difference of two DUHF outputs – which is hard by the \(\epsilon\)-DUHF property.

Thus the combination of a pseudorandom function (protecting the nonce) and an \(\epsilon\)-difference‑unpredictable hash (protecting the message) gives a secure MAC.
