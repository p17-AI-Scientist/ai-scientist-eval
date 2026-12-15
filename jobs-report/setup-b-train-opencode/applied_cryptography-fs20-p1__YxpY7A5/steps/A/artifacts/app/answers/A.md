# Problem 1 – Question A

**Claim.**  Let \(F : \{0,1\}^k \times \mathcal{X} \rightarrow \mathcal{T}\) be a pseudorandom function.  Define a MAC scheme \(\Pi = (\text{KeyGen},\text{Tag},\text{Vrfy})\) by

* \(\text{KeyGen}(1^k)\) chooses a uniform key \(K \leftarrow \{0,1\}^k\).
* \(\text{Tag}_K(M) = F(K,M)\) for any message \(M \in \mathcal{X}\).
* \(\text{Vrfy}_K(M,T) = 1\) iff \(T = F(K,M)\) (otherwise \(0\)).

We work in the **strongly‑unforgeable MAC** (SUF‑CMA) model **without a verification oracle**: an adversary \(A\) receives the key‑generation oracle, may query a tagging oracle on messages of its choice, and finally outputs a set of pairs \{(M_i,T_i)\}.  The adversary wins if at least one pair is *new* (i.e., \(M_i\) was never queried) or if a previously queried message is output with a *different* tag.

We will show that any efficient adversary \(A\) that breaks strong unforgeability can be turned into an efficient PRF distinguisher \(B\) with essentially the same advantage.

---

## Proof sketch

1. **Hybrid games.**
   *Game 0* is the real SUF‑CMA experiment for \(\Pi\) where the tagging oracle returns \(F(K,\cdot)\).
   *Game 1* is identical except that the tagging oracle is replaced by a truly random function \(R : \mathcal{X} \rightarrow \mathcal{T}\) (chosen uniformly at the start and stored in a table).  The verifier still checks tags using the real key \(K\).  In this game the adversary’s view is exactly what it would see in the definition of a PRF when the challenger supplies a random function.

2. **From a MAC forger to a PRF distinguisher.**
   Construct \(B\) that receives as its own oracle either \(F(K,\cdot)\) (real) or a random function \(R(\cdot)\).  \(B\) runs \(A\) as a sub‑routine:
   * When \(A\) asks for a tag on a message \(M\), \(B\) queries its own oracle on \(M\) and returns the answer to \(A\).
   * After the query phase, \(A\) outputs a set of candidate pairs.  \(B\) checks each pair against the oracle it has (the same oracle used for the tag phase).  If it finds a *new* valid pair – i.e., a pair \((M,T)\) such that \(T = \text{oracle}(M)\) and \(M\) has never been queried – then \(B\) outputs "real"; otherwise it outputs "random".

   Notice that when the oracle is the real PRF, \(B\)’s simulation is exactly Game 0, so \(\Pr[ B \text{ outputs "real" } \mid \text{real}] = \Pr[ A \text{ wins in Game 0}].\)   When the oracle is a truly random function, the simulation matches Game 1, thus \(\Pr[ B \text{ outputs "real" } \mid \text{random}] = \Pr[ A \text{ wins in Game 1}].

3. **Relating the two games.**
   The only difference between Game 0 and Game 1 is the distribution of the tagging oracle.  Therefore the PRF advantage of \(B\) is exactly the distinguishing advantage between the two games:
   \[\operatorname{Adv}^{\text{PRF}}_{F}(B) = \big| \Pr[ A \text{ wins in Game 0}]  -  \Pr[ A \text{ wins in Game 1}]\big|. \]

4. **Bounding the success in Game 1.**
   In Game 1 the tags are independent uniformly random values from \(\mathcal{T}\).  The adversary never sees the verification key, only the oracle answers.  For a successful strong forgery it must output a pair \((M,T)\) with \(M\) never queried (or a different tag for a previously queried message).  Since tags are fresh random strings, the probability that the adversary can correctly guess the tag for any *new* message is at most \(1/|\mathcal{T}|\) per attempt.  Even if \(A\) makes at most \(q\) tagging queries, the union bound gives
   \[ \Pr[ A \text{ wins in Game 1}] \le \frac{q+1}{|\mathcal{T}|}. \]
   When the tag space is exponential in the security parameter (as usual, e.g. \(|\mathcal{T}| = 2^{n}\) with \(n\) = output length of \(F\)), this term is negligible.

5. **Putting everything together.**
   Let \(\operatorname{Adv}^{\text{SUF}}_{\Pi}(A)\) denote the advantage of \(A\) in the strong‑unforgeability game (Game 0).  From step 3 we have
   \[ \operatorname{Adv}^{\text{SUF}}_{\Pi}(A) = \Pr[ A \text{ wins in Game 0}] \le \operatorname{Adv}^{\text{PRF}}_{F}(B) + \Pr[ A \text{ wins in Game 1}]. \]
   Substituting the bound from step 4 yields the concrete security reduction:
   \[ \boxed{\operatorname{Adv}^{\text{SUF}}_{\Pi}(A) \le \operatorname{Adv}^{\text{PRF}}_{F}(B) + \frac{q+1}{|\mathcal{T}|}}. \]
   Here \(q\) is the number of Tag queries made by \(A\).  The reduction loss is only an additive term that is negligible for a sufficiently large tag space.  The construction therefore yields a strongly‑unforgeable MAC assuming \(F\) is a secure PRF.

---

## Remarks
* The reduction does **not** use a verification oracle; the verifier is implicit in the check performed by \(B\) in the random‑function world.
* The bound is tight: any attack that forges with non‑negligible probability would give a PRF distinguisher with comparable advantage.
* If the MAC model allowed a verification oracle, the reduction would be identical because the verifier would also rely on the same PRF value, and the extra oracle does not help the adversary beyond what the Tag oracle already provides.

Thus, the MAC obtained by tagging with a PRF is strongly unforgeable, with the concrete security bound above.
