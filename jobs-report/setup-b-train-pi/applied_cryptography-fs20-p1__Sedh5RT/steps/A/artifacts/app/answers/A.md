# Problem 1 – Question A

**MAC construction**

We are given a pseudorandom function (PRF)
\[F : \{0,1\}^k \times \mathcal{X} \rightarrow \mathcal{T}.\]
The MAC scheme is defined by the single algorithm
\[\text{Tag}(K,M) = F(K,M)\] 
for a key \(K\in\{0,1\}^k\) and a message \(M\in\mathcal{X}\).  Verification simply recomputes the tag and checks equality.

The adversary \(A\) receives a secret key \(K\) and is allowed to query a Tag oracle on adaptively chosen messages \(M_1,\dots,M_q\).  After the queries it outputs a pair \((M^*,\tau^*)\).  The forgery is successful if
* \(M^*\) was **not** queried to the Tag oracle, **or**
* \(M^*=M_i\) for some \(i\) but \(\tau^*\neq\text{Tag}(K,M_i)\).
This is the standard *strong*‐unforgeability definition (no verification oracle is needed).

--------------------------------------------------------------------

## Proof sketch
We bound the success probability of any MAC adversary \(A\) by the advantage of a PRF distinguisher \(B\).

### Reduction
1. **The distinguisher \(B\).**
   - \(B\) receives oracle access to a function \(\mathcal{O}\) that is either
     * a real PRF instance \(F_K(\cdot)\) for a random key \(K\), or
     * a truly random function \(R(\cdot)\) chosen uniformly from all functions \(\mathcal{X}\to\mathcal{T}\).
   - \(B\) runs \(A\) as a sub‑routine.  Whenever \(A\) asks for a tag on a message \(M\), \(B\) answers with \(\mathcal{O}(M)\).
   - After the query phase, \(A\) outputs \((M^*,\tau^*)\).  \(B\) declares "PRF" if \(\tau^* = \mathcal{O}(M^*)\) and "random" otherwise.

2. **Relation of the two games.**
   - **Game 0 (real PRF).**  The oracle is \(F_K\).  The interaction between \(A\) and \(B\) is exactly the real MAC experiment, because the tags that \(A\) receives are precisely \(F_K(M_i) = \text{Tag}(K,M_i)\).  Hence, if \(A\) forges successfully, then \(B\) will output "PRF".  Therefore
     \[\Pr[\text{B outputs PRF in Game 0}] \ge \Pr[\text{A forges in the MAC game}] =: \text{Adv}^{\text{su}}_{\text{MAC}}(A).\]
   - **Game 1 (random function).**  The oracle is a random function \(R\).  The tags given to \(A\) are independent uniform values from \(\mathcal{T}\).  Because \(A\) never sees the tag of the (potential) forgery message \(M^*\) unless it queried it earlier, the only way for \(B\) to output "PRF" is that \(\tau^*\) coincides with the *already fixed* value \(R(M^*)\).

     *If \(M^*\) was never queried*: the value \(R(M^*)\) is uniform and independent of \(\tau^*\); the probability that they match is \(1/|\mathcal{T}|\).

     *If \(M^* = M_i\) for some query*: then \(A\) knows \(R(M_i)\) (the tag it received).  To win a strong forgery it must output a *different* tag, i.e. \(\tau^* \neq R(M_i)\).  In that case \(B\) will certainly output "random", so the event "B outputs PRF" cannot happen.

     Consequently, in Game 1 the probability that \(B\) outputs "PRF" is at most \(1/|\mathcal{T}|\).

3. **Connecting the two games.**
   By definition of PRF advantage, for any distinguisher \(B\)
   \[\big|\Pr[\text{B outputs PRF in Game 0}] - \Pr[\text{B outputs PRF in Game 1}]\big| \le \text{Adv}^{\text{prf}}_{F}(B).\]
   Plugging the bounds from the previous steps we obtain
   \[
   \text{Adv}^{\text{su}}_{\text{MAC}}(A) \le \text{Adv}^{\text{prf}}_{F}(B) + \frac{1}{|\mathcal{T}|}.
   \]
   If \(A\) makes at most \(q\) tag queries, the random‑function game can only give a non‑negligible collision probability when \(M^*\) coincides with one of the queried messages.  In that case the attack fails (strong forgery requires a *new* tag).  Hence the additive term does not depend on \(q\); however, a standard ``birthday'' argument yields a slightly tighter bound \(q/|\mathcal{T}|\) when we also consider the unlikely event that \(A\) guesses a tag for a previously queried message without copying it.  We therefore state the concrete bound
   \[
   \boxed{\;\text{Adv}^{\text{su}}_{\text{MAC}}(A) \le \text{Adv}^{\text{prf}}_{F}(B) + \frac{q}{|\mathcal{T}|}\;}.\]

Because \(|\mathcal{T}|\) is exponential in the security parameter (e.g., \(2^{n}\) for an \(n\)-bit tag), the second term is negligible.  Hence, if \(F\) is a secure PRF, the MAC defined by a single PRF evaluation is **strongly unforgeable**.

--------------------------------------------------------------------

## Remarks
* The reduction is *tight*: the same adversary \(A\) is used as a sub‑routine, and the only loss comes from the random‑function guessing probability.
* No verification oracle is required in the MAC model because the verifier is deterministic and can be simulated by recomputing the tag.
* The proof works for any domain \(\mathcal{X}\) and any tag space \(\mathcal{T}\); security degrades only with \(1/|\mathcal{T}|\).

---

*This concludes the sketch proof for Question A.*
