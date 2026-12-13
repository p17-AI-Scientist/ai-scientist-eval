# Problem 1 – Question A

**Claim.**  The MAC defined by \(\text{Tag}(K,M)=F(K,M)\) is *strongly unforgeable* (SUF‑CMA) in the model where the adversary receives tags for chosen messages but has **no verification oracle**.  Moreover, for any MAC‑forger \(\mathcal A\) that makes at most \(q\) tag queries, there exists a PRF distinguisher \(\mathcal B\) such that

\[
    \text{Adv}^{\text{SUF}}_{\mathcal A}(\lambda)
    \;\le\; \text{Adv}^{\text{PRF}}_{\mathcal B}(\lambda)
    \;+\; \frac{q}{|\mathcal T|}
\]

where \(\mathcal T\) is the tag space of \(F\) (i.e. the output range of the PRF).  The term \(\frac{q}{|\mathcal T|}\) captures the probability of a *pure guessing* forgery when the PRF is replaced by a truly random function.

---

## Proof sketch

We work in the standard **SUF‑CMA** experiment for a MAC \(\mathsf{MAC}= (\mathsf{KeyGen},\mathsf{Tag},\mathsf{Vfy})\) without a verification oracle:

1. A challenger runs \(K \gets \mathsf{KeyGen}(1^\lambda)\) and gives \(K\) to the adversary \(\mathcal A\).
2. \(\mathcal A\) may adaptively request tags for messages of its choice; the challenger returns \(t_i = \text{Tag}(K,M_i)\).
3. Finally \(\mathcal A\) outputs a pair \((M^*,t^*)\).
4. \(\mathcal A\) *wins* if \(t^* = \text{Tag}(K,M^*)\) **and** \((M^*,t^*)\) was *not* among the query‑response pairs (strong unforgeability).  The adversary’s advantage is the probability of winning.

### Hybrid games

We define three games.

*Game 0 (real).*  The challenger uses the real PRF \(F\) with a random key \(K\).  This is exactly the SUF‑CMA experiment for the MAC.

*Game 1 (random‑function).*  The challenger samples a random function \(R: \mathcal X \to \mathcal T\) (i.e. each new input gets a uniformly random tag, independent of previous ones) and answers the tag queries with \(R(M)\).  The forgery condition is unchanged.

*Game 2 (final).*
n
*   The challenger still uses the same random function \(R\) for the query phase, but **additionally** checks whether the adversary’s output \((M^*,t^*)\) is a *new* input (i.e. \(M^*\) not queried before).  If it is new, the challenger *rejects* the forgery regardless of the tag value.  In other words, a win is only possible when the adversary re‑uses a previously queried message with a *different* tag – this cannot happen because the MAC is deterministic.  Hence the adversary’s advantage in Game 2 is **zero**.

### Relating the games

1. **Game 0 → Game 1.**  Replacing the PRF with a truly random function is exactly the PRF distinguishing experiment.  Define a distinguisher \(\mathcal B\) that runs \(\mathcal A\) and forwards all tag queries to its own oracle (which is either \(F_K\) or a random function).  \(\mathcal B\) outputs *1* (i.e. guesses “real PRF”) iff \(\mathcal A\) succeeds in forging.  Therefore
   
   \[
   \big| \Pr[\text{Game 0 wins}] - \Pr[\text{Game 1 wins}] \big|
   \;\le\; \text{Adv}^{\text{PRF}}_{\mathcal B}(\lambda).
   \]

2. **Game 1 → Game 2.**  The only difference is that Game 2 rejects forgeries on *new* messages.  When the challenger uses a truly random function, the only way for \(\mathcal A\) to succeed in Game 1 is to output a tag that matches the random value chosen for the *same* message (if the message was queried) **or** to guess the random tag of a *new* message.
   * If \(M^*\) was queried earlier, then the tag returned during the query is the *only* value that will make \(t^* = R(M^*)\).  Since the MAC is deterministic, the adversary cannot output a *different* tag for the same message, so the win probability in this case is zero.
   * If \(M^*\) was **not** queried, the tag \(R(M^*)\) is an independent uniform element of \(\mathcal T\).  The adversary’s best strategy is to guess it, which succeeds with probability \(1/|\mathcal T|\).

   The adversary makes at most \(q\) tag queries, so there are at most \(q\) distinct messages whose tags it has seen.  Hence the total probability of a successful *guess‑only* forgery is at most \(q/|\mathcal T|\).
   Consequently
   
   \[
   \Pr[\text{Game 1 wins}] \le \Pr[\text{Game 2 wins}] + \frac{q}{|\mathcal T|} = \frac{q}{|\mathcal T|}
   \]
   because \(\Pr[\text{Game 2 wins}] = 0\).

### Putting it together

Combining the two hybrid steps we obtain

\[
\text{Adv}^{\text{SUF}}_{\mathcal A}(\lambda)
= \Pr[\text{Game 0 wins}]
\le \Pr[\text{Game 1 wins}] + \text{Adv}^{\text{PRF}}_{\mathcal B}(\lambda)
\le \frac{q}{|\mathcal T|} + \text{Adv}^{\text{PRF}}_{\mathcal B}(\lambda).
\]

Thus any MAC forger \(\mathcal A\) can be turned into a PRF distinguisher \(\mathcal B\) with exactly the same runtime and at most the same number of oracle queries, and the MAC advantage is bounded by the PRF advantage plus a negligible guessing term \(q/|\mathcal T|\).

---

## Remarks

* The bound is *tight*: if the PRF is a perfect random function, a forger can only succeed by guessing a tag for a fresh message, which occurs with probability \(q/|\mathcal T|\).
* The result holds even though the adversary does not receive a verification oracle; the verification step is trivial because the MAC is deterministic – a forged pair either matches the tag already seen (which is prevented by the strong‑unforgeability requirement) or must be guessed.
* In practice \(|\mathcal T| = 2^n\) for an \(n\)-bit tag, so the guessing term is negligible for reasonable tag lengths (e.g., \(n=128\)).

---

**Conclusion.**  The MAC obtained by directly using a PRF as a tag function is strongly unforgeable, and any adversary’s success probability is bounded by the PRF distinguishing advantage plus a negligible term proportional to the number of tag queries divided by the size of the tag space.
