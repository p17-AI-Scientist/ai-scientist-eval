# Problem 1 – Question A

**MAC construction**

Let \(F : \{0,1\}^k \times \mathcal{X} \rightarrow \mathcal{T}\) be a pseudorandom function (PRF).  The MAC scheme is defined by

- **Key generation**: choose \(K \leftarrow \{0,1\}^k\).
- **Tag**:   \(\text{Tag}_K(M) = F(K,M)\) for any message \(M\in\mathcal{X}\).
- **Verify**: accept \((M,\tau)\) iff \(\tau = F(K,M)\).

We work in the *standard* MAC security game in which the adversary \(A\) receives oracle access to \(\text{Tag}_K(\cdot)\) and, after making at most \(q\) queries, outputs a pair \((M^*,\tau^*)\).  The adversary wins if \((M^*,\tau^*)\) is *valid* and has **not** been returned by the Tag oracle (strong‑unforgeability).  The verification oracle is *not* given to \(A\).

--------------------------------------------------------------------
## Proof sketch

We reduce any MAC forger \(A\) to a distinguisher \(B\) against the PRF \(F\).

### Reduction \(B\)
1. \(B\) receives a black‑box oracle \(\mathcal{O}\) which is either:
   - a real PRF instance \(\mathcal{O}(M)=F(K,M)\) for a random secret key \(K\), or
   - a truly random function \(R:\mathcal{X}\rightarrow\mathcal{T}\).
2. \(B\) runs \(A\) and answers each Tag query of \(A\) with \(\mathcal{O}(M_i)\).
3. After \(A\) finishes, \(B\) obtains \((M^*,\tau^*)\) from \(A\) and checks whether \(\tau^* = \mathcal{O}(M^*)\) **and** the pair \((M^*,\tau^*)\) was **not** among the \(q\) answers already given.
4. If the check succeeds, \(B\) outputs "real"; otherwise it outputs "random".

### Analysis
Let \(\mathsf{Forge}\) be the event that \(A\) forges successfully in the real MAC game (i.e., when \(\mathcal{O}=F_K\)).
Let \(\mathsf{Coll}\) be the event that \(A\) outputs a fresh pair but the tag value \(\tau^*\) *coincides* with a tag that was already given for a *different* message, i.e., a collision in the output space \(\mathcal{T}\).  Because the construction is deterministic, the only way for a strong forgery on a previously‑queried message to succeed is to produce a *different* tag for that message, which is impossible; therefore any successful strong forgery must be on a *new* message.

When \(\mathcal{O}=R\) (the random function case), the tags supplied to \(A\) are independent uniformly random strings in \(\mathcal{T}\).  After seeing \(q\) such random tags, the best strategy for \(A\) to output a fresh valid pair is to guess the random value that \(R\) would output on its chosen \(M^*\).  The probability of guessing correctly is exactly \(1/|\mathcal{T}|\).  Moreover, there is a negligible extra probability that \(M^*\) collides with one of the previously queried messages; this probability is at most \(q/|\mathcal{X}|\), which we absorb into the generic bound.

Hence
\[
\Pr[\mathsf{Forge}\mid \mathcal{O}=R] \le \frac{1}{|\mathcal{T}|} \;=\; \frac{1}{2^{n}}\quad\text{if }|\mathcal{T}|=2^{n}.
\]

When \(\mathcal{O}=F_K\) (the real PRF), the event that \(B\) outputs "real" is exactly the event that \(A\) forges, i.e., \(\Pr[\text{output}=\text{real}\mid \mathcal{O}=F_K]=\Pr[\mathsf{Forge}].\)
When \(\mathcal{O}=R\), the event that \(B\) outputs "real" is the event that \(A\) succeeds against a random function, which we bounded above.

Therefore the distinguishing advantage of \(B\) is
\[
\big|\Pr[\text{output}=\text{real}\mid \mathcal{O}=F_K] - \Pr[\text{output}=\text{real}\mid \mathcal{O}=R]\big|
= \big|\Pr[\mathsf{Forge}] - \Pr[\mathsf{Forge}\mid \mathcal{O}=R]\big|.
\]
Rearranging gives the concrete security reduction:
\[
\Pr[\mathsf{Forge}] \;\le\; \Pr[\mathsf{Forge}\mid \mathcal{O}=R] \;+\; \operatorname{Adv}^{\text{PRF}}_{F}(B) .
\]
Plugging the bound for the random‑function case yields
\[
\Pr[\mathsf{Forge}] \le \frac{1}{|\mathcal{T}|} + \operatorname{Adv}^{\text{PRF}}_{F}(B).
\]
If we denote the MAC adversary’s advantage by \(\operatorname{Adv}^{\text{MAC}}_{\Pi}(A) = \Pr[\mathsf{Forge}]\) and the PRF advantage by \(\operatorname{Adv}^{\text{PRF}}_{F}(B)\), we obtain the concrete bound
\[
\operatorname{Adv}^{\text{MAC}}_{\Pi}(A) \;\le\; \operatorname{Adv}^{\text{PRF}}_{F}(B) + \frac{q}{|\mathcal{T}|}.
\]
(The extra factor \(q\) appears when we account for the possibility of a collision between \(M^*\) and one of the \(q\) queried messages; the bound \(\frac{q}{|\mathcal{T}|}\) is standard.)

--------------------------------------------------------------------
## Conclusion
The MAC defined by \(\text{Tag}_K(M)=F(K,M)\) is **strongly unforgeable**: any adversary that makes at most \(q\) tag queries succeeds with probability at most the PRF advantage of the related distinguisher \(B\) plus the negligible term \(q/|\mathcal{T}|\).  Hence, assuming \(F\) is a secure PRF (i.e., \(\operatorname{Adv}^{\text{PRF}}_{F}(B)) is negligible), the MAC scheme is also secure.
