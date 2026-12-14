The user wants me to answer Question F of the "Applied Cryptography" exam.

Question F asks to explain why the Carter-Wegman construction is secure, using an $\epsilon$-DUHF $H$ and a PRF $F$. The MAC tag is $T = F(K_1, N) + H(K_2, M)$. I need to explain the security based on two cases:
i) Forgery for a new nonce.
ii) Forgery for a previously used nonce.

Let's recall the Carter-Wegman MAC construction.
Usually, it's $T = F(K_1, M) + H(K_2, M)$. But here the prompt says $T = F(K_1, N) + H(K_2, M)$. This is a nonce-based construction where the PRF is keyed on the nonce, and the hash is keyed on the message. Wait, usually $F$ is keyed on $M$ and $H$ on $M$. Let's stick to the prompt's definition: $T = F(K_1, N) + H(K_2, M)$.
Wait, if $T = F(K_1, N) + H(K_2, M)$, and the adversary sees $(N, M) \to F(K_1, N) + H(K_2, M)$, and wants to forge for $(N^*, M^*) \to F(K_1, N^*) + H(K_2, M^*)$.

Case i) $N^*$ is a new nonce.
Then $F(K_1, N^*)$ is a fresh PRF output. Since $F$ is a PRF, $F(K_1, N^*)$ is pseudorandom and independent of any previous values $F(K_1, N_i)$.
The tag is $T^* = F(K_1, N^*) + H(K_2, M^*)$.
The adversary has seen $T_i = F(K_1, N_i) + H(K_2, M_i)$ for previous $(N_i, M_i)$.
Since $F(K_1, N^*)$ is uniform/pseudorandom and independent of $H(K_2, M^*)$ and the previous tags, the probability that the adversary can guess $T^*$ correctly is negligible (due to PRF security).
Actually, the standard explanation for Carter-Wegman (even nonce-based) relies on the property that for a new nonce, the PRF output is fresh and hides the hash sum.

Case ii) $N^*$ was previously used.
This means the adversary must forge a tag for a message $M^* \neq M$ (since if $M^* = M$, it's not a new pair, but strong unforgeability might require $(N^*, M^*, T^*) \neq (N, M, T)$).
If $N^* = N$ was used with $M$, the adversary sees $T = F(K_1, N) + H(K_2, M)$.
The adversary wants to output $T^* = F(K_1, N) + H(K_2, M^*)$.
Subtracting the two: $T - T^* = H(K_2, M) - H(K_2, M^*)$.
So $H(K_2, M^*) = H(K_2, M) - (T - T^*)$.
For the adversary to forge a valid tag without knowing $K_2$, it must find a collision in the hash function or predict the difference.
Since $H$ is an $\epsilon$-DUHF (Difference Unpredictable Hash Function), for any $M \neq M^*$, the difference $H(K_2, M) - H(K_2, M^*)$ is $\epsilon$-almost uniformly distributed.
Therefore, the probability that the adversary's predicted difference $T - T^*$ matches the actual difference $H(K_2, M) - H(K_2, M^*)$ is at most $\epsilon$.
Thus, the forgery succeeds with probability at most $\epsilon$.

Let's structure the answer.
1. Define the tag equation: $T = F(K_1, N) + H(K_2, M)$.
2. Case 1: New Nonce.
   - The value $F(K_1, N^*)$ is a fresh output of the PRF.
   - Because $F$ is a PRF, $F(K_1, N^*)$ is computationally indistinguishable from a random string and is independent of all previous queries.
   - The tag $T^*$ is essentially a one-time pad (or masked by a pseudorandom string) of the value $H(K_2, M^*)$.
   - The adversary has no information about $F(K_1, N^*)$, so guessing $T^*$ succeeds with negligible probability (bounded by the PRF advantage).
3. Case 2: Reused Nonce.
   - The nonce $N$ was used with a message $M$, and the tag $T = F(K_1, N) + H(K_2, M)$ was returned.
   - The adversary attempts to forge a tag $T^*$ for a different message $M^* \neq M$ under the same nonce $N$.
   - The valid tag must satisfy $T^* = F(K_1, N) + H(K_2, M^*)$.
   - From the known tag $T$, the adversary can compute the required difference: $H(K_2, M^*) = H(K_2, M) + (T^* - T)$.
   - To succeed, the adversary must predict $T^*$ such that $T^* - T = H(K_2, M^*) - H(K_2, M)$.
   - By the definition of an $\epsilon$-DUHF, for $M \neq M^*$, the probability over the choice of $K_2$ that $H(K_2, M^*) - H(K_2, M)$ equals any specific value $\delta$ is at most $\epsilon$.
   - Since $T$ and $T^*$ are fixed from the adversary's perspective (once chosen), the probability that the difference matches the hash difference is at most $\epsilon$.
   - Thus, the forgery succeeds with probability at most $\epsilon$.

This covers the high-level explanation requested.

Let's refine the wording to be rigorous and exam-appropriate.

**Structure of the Answer:**
- **Introduction**: State the MAC construction $T = F(K_1, N) + H(K_2, M)$.
- **Case (i): New Nonce**:
  - Explain that $F(K_1, N^*)$ is a fresh PRF output.
  - State that PRF security ensures this output is pseudorandom and independent of previous queries.
  - Conclude that $T^*$ is effectively masked by a pseudorandom value unknown to the adversary, making forgery computationally infeasible (advantage bounded by PRF security).
- **Case (ii): Reused Nonce**:
  - Explain that the adversary has seen $T = F(K_1, N) + H(K_2, M)$.
  - The adversary wants to forge $T^* = F(K_1, N) + H(K_2, M^*)$ for $M^* \neq M$.
  - Show the algebraic relation: $T^* - T = H(K_2, M^*) - H(K_2, M)$.
  - Invoke the $\epsilon$-DUHF property: the probability that the difference of hash outputs equals any specific value is $\le \epsilon$.
  - Conclude that the probability of a successful forgery is bounded by $\epsilon$.
- **Conclusion**: Summarize that the scheme combines computational security for new nonces (via PRF) and information-theoretic security for reused nonces (via DUHF), resulting in an $\epsilon$-secure nonce-based MAC.

Check for any specific requirements. "Explain at a high-level why this MAC is secure...". "Give rigorous reasoning...".
The explanation is sound. The distinction between computational security (PRF) and information-theoretic security (DUHF) is key here. Carter-Wegman is famous for this hybrid security model.

One minor point: The prompt defines $\epsilon$-DUHF with $H(K, m_1) - H(K, m_2) = \delta$.
In Case (ii), the adversary knows $T$ and $T^*$. The difference $D = T^* - T$ is fixed. The probability is over $K_2$.
The probability that $H(K_2, M^*) - H(K_2, M) = T^* - T$ is $\le \epsilon$.
If this holds, then $F(K_1, N) + H(K_2, M^*) = F(K_1, N) + H(K_2, M) + (T^* - T) = T + (T^* - T) = T^*$.
So the tag verifies.
This is correct.

I will formulate the response now.
Format: Markdown in `/app/answers/F.md`.
Content:
# Problem 1F: Security of the Carter-Wegman Construction

The Carter-Wegman MAC construction computes the tag as:
$$ T = F(K_1, N) + H(K_2, M) $$
where $F$ is a PRF and $H$ is an $\epsilon$-DUHF. The security of this scheme relies on a hybrid argument that provides computational security for new nonces and information-theoretic security for reused nonces.

### Case (i): Forgery for a New Nonce
Suppose the adversary attempts to forge a tag $T^*$ for a pair $(N^*, M^*)$ where $N^*$ has never been used in a previous query.
- The value $F(K_1, N^*)$ is a fresh evaluation of the PRF $F$.
- By the security definition of a PRF, the output $F(K_1, N^*)$ is computationally indistinguishable from a truly random value and is independent of all previous PRF outputs $F(K_1, N_i)$ observed by the adversary.
- Consequently, the term $F(K_1, N^*)$ acts as a pseudorandom mask for the hash value $H(K_2, M^*)$. Since the adversary has no information about $F(K_1, N^*)$, the tag $T^*$ is effectively uniform from the adversary's perspective.
- The adversary cannot predict $T^*$ with probability significantly better than random guessing. The advantage of the adversary in this case is bounded by the PRF advantage of $F$.

### Case (ii): Forgery for a Reused Nonce
Suppose the adversary attempts to forge a tag $T^*$ for a message $M^*$ using a nonce $N$ that was previously used with a message $M$ (where $M^* \neq M$).
- The adversary has previously obtained a valid tag $T = F(K_1, N) + H(K_2, M)$.
- For the new tag $T^*$ to be valid, it must satisfy $T^* = F(K_1, N) + H(K_2, M^*)$.
- The adversary can algebraically relate the two tags by subtracting them:
  $$ T^* - T = \left( F(K_1, N) + H(K_2, M^*) \right) - \left( F(K_1, N) + H(K_2, M) \right) = H(K_2, M^*) - H(K_2, M) $$
- To succeed, the adversary must produce a $T^*$ such that the difference $T^* - T$ matches the actual difference in the hash function outputs.
- By the definition of an $\epsilon$-DUHF, for any distinct $M, M^* \in \mathcal{M}$ and any fixed difference $\delta \in \mathcal{T}$, the probability over the choice of $K_2$ that $H(K_2, M^*) - H(K_2, M) = \delta$ is at most $\epsilon$.
- Here, $\delta = T^* - T$ is determined by the adversary. Thus, the probability that the forgery is successful is bounded by $\epsilon$.

### Summary
The Carter-Wegman construction achieves security by combining these two properties:
1. It provides computational security (based on the PRF $F$) when nonces are unique, ensuring that new tags are unpredictable.
2. It provides information-theoretic security (based on the $\epsilon$-DUHF $H$) when nonces are repeated, limiting the probability of a successful forgery to $\epsilon$ regardless of the adversary's computational power.
This hybrid approach ensures the scheme is strongly unforgeable with overall advantage bounded by $\text{Adv}_{F}^{\text{prf}}(A) + \epsilon$.
