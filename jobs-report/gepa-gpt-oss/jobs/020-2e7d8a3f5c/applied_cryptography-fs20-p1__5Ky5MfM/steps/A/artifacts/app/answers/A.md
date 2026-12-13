# Problem 1 – Question A

**Claim.**  Let \(F : \{0,1\}^k \times \mathcal{X} \to \mathcal{T}\) be a pseudorandom function (PRF).  Define a MAC scheme \(\Sigma = (\text{KeyGen},\text{Tag},\text{Verify})\) by

* \(\text{KeyGen}(1^k)\) picks a uniform key \(K \gets \{0,1\}^k\).
* \(\text{Tag}_K(M) \;=\; F(K,M)\) for any message \(M \in \mathcal{X}\).
* \(\text{Verify}_K(M,\tau)\) outputs **accept** iff \(\tau = F(K,M)\).

We show that \(\Sigma\) is *strongly unforgeable* (SUF‑CMA) in the model where the adversary does **not** receive a verification oracle.  The reduction yields the concrete bound

\[
\mathsf{Adv}^{\text{SUF}}_{\Sigma}(A) \;\le\; \mathsf{Adv}^{\text{PRF}}_{F}(B)
\]

for a PRF adversary \(B\) that runs in the same time as \(A\) and makes the same number of oracle queries.

---

## Proof sketch

1. **Games.**  We consider two games.
   * *Game 0* – the real SUF‑CMA game for \(\Sigma\).  The challenger chooses a random key \(K\) and answers the adversary \(A\) with tags \(\tau_i = F(K,M_i)\) for each of its (at most \(q\)) tag queries.  Finally \(A\) outputs a pair \((M^*,\tau^*)\).  \(A\) wins if \((M^*,\tau^*)\) is a *new* valid tag, i.e. either \(M^*\) was never queried before **or** the pair \((M^*,\tau^*)\) was never returned by the Tag oracle.
   * *Game 1* – identical to Game 0 except that the Tag oracle now uses a truly random function \(R\!:\!\mathcal{X}\to\mathcal{T}\) instead of \(F(K,\cdot)\).  The challenger samples a fresh random value \(R(M)\) on the first query for each distinct \(M\) and returns that value for all subsequent queries on the same \(M\).

2. **From Game 0 to Game 1.**  Define a PRF distinguisher \(B\) that uses \(A\) as a sub‑routine:
   * \(B\) receives oracle access to either \(F(K,\cdot)\) (the PRF case) or to a random function \(R\) (the random‑function case).
   * It forwards all Tag queries of \(A\) to its own oracle and returns the answers unchanged.
   * When \(A\) outputs \((M^*,\tau^*)\), \(B\) checks whether the pair is *fresh* (i.e. not previously returned).  If it is fresh, \(B\) outputs **1**, otherwise **0**.

   In the PRF world the view of \(A\) is exactly Game 0; in the random‑function world it is Game 1.  Therefore
   \[
   \big|\Pr[\text{Game 0}\;\text{wins}] - \Pr[\text{Game 1}\;\text{wins}]\big| \,=\, \mathsf{Adv}^{\text{PRF}}_{F}(B).
   \]

3. **Game 1 analysis.**  In Game 1 the Tag oracle is a perfect random function.  The adversary sees at most \(q\) independent random tags, each uniformly drawn from \(\mathcal{T}\).  To forge a *new* valid tag it must output a pair \((M^*,\tau^*)\) that satisfies \(\tau^* = R(M^*)\) and was not previously returned.

   *If \(M^*\) was never queried* the value \(R(M^*)\) is fresh and uniformly random and independent of the adversary’s view.  The probability that \(A\) guesses it is \(1/|\mathcal{T}|\).

   *If \(M^*\) was queried before* then the exact tag \(R(M^*)\) has already been given to \(A\).  Because the scheme is required to be *strongly* unforgeable, the adversary must output a *different* tag for the same message.  The only other value that would make the verification succeed is again the unique value \(R(M^*)\); any different \(\tau\) is rejected.  Hence the success probability in this case is 0.

   Consequently the overall success probability in Game 1 is at most
   \[
   \Pr[\text{Game 1 wins}] \le \frac{1}{|\mathcal{T}|}.
   \]
   (If the adversary makes at most \(q\) queries, the bound does not increase because each query reveals a distinct tag.)

4. **Putting the pieces together.**  Combining the PRF reduction and the random‑function bound we obtain
   \[
   \mathsf{Adv}^{\text{SUF}}_{\Sigma}(A)
   \;=\; \Pr[\text{Game 0 wins}]
   \;\le\; \Pr[\text{Game 1 wins}] + \mathsf{Adv}^{\text{PRF}}_{F}(B)
   \;\le\; \frac{1}{|\mathcal{T}|} + \mathsf{Adv}^{\text{PRF}}_{F}(B).
   \]
   Since \(|\mathcal{T}|\) is typically exponential in the security parameter (e.g. \(2^{n}\) for an \(n\)-bit tag), the term \(1/|\mathcal{T}|\) is negligible.  Therefore the MAC advantage is bounded essentially by the PRF advantage.

---

## Concrete security statement

Let \(A\) be any (computationally bounded) adversary that makes at most \(q\) tag queries and outputs a single forgery.  Construct \(B\) exactly as in Step 2.  Then

\[
\mathsf{Adv}^{\text{SUF}}_{\Sigma}(A) \;\le\; \mathsf{Adv}^{\text{PRF}}_{F}(B) + \frac{1}{|\mathcal{T}|}.
\]

The running time of \(B\) is the running time of \(A\) plus the overhead of forwarding queries, which is negligible.  Hence, **if \(F\) is a secure PRF, the derived MAC is strongly unforgeable**.

---

*The argument follows the standard PRF‑to‑MAC reduction and assumes the usual MAC security model without a verification oracle.*
