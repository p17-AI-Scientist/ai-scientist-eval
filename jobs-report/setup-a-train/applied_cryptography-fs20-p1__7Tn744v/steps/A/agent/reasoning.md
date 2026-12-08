The user wants me to solve a problem from an "Applied Cryptography" exam.
The problem asks for a sketch proof of strong unforgeability of a MAC scheme constructed from a PRF $F: \{0, 1\}^k \times \mathcal{X} \rightarrow \mathcal{T}$, where $\text{Tag}(K, M) = F(K, M)$.
I need to state a concrete security bound on the advantage of a MAC adversary $A$ in terms of the PRF advantage of a related adversary $B$.
The security model assumes the MAC adversary does not have access to a verification oracle. This means we are looking at existential unforgeability under chosen message attack (EUF-CMA), but the question specifically asks for *strong* unforgeability. Wait, if there is no verification oracle, how does strong unforgeability differ from standard existential unforgeability?
In standard EUF-CMA, the adversary wins if it produces a valid tag for a *new* message.
In strong unforgeability (SUF-CMA), the adversary wins if it produces a valid tag for *any* message, even if the message was previously queried, as long as the tag is *new* (i.e., a new pair $(M, \text{Tag})$).
Since there is no verification oracle, the adversary only gets tag queries.
Let's formalize the games.
Game 1 (PRF game): $B$ gets access to an oracle $\mathcal{O}$ which is either $F_K(\cdot)$ for a random $K \leftarrow \{0,1\}^k$, or a truly random function $f: \mathcal{X} \rightarrow \mathcal{T}$. $B$ outputs a bit $b'$. $\text{Adv}_{PRF}^B = | \Pr[b' = 1 \mid \mathcal{O} = F_K] - \Pr[b' = 1 \mid \mathcal{O} = f] |$.

Game 2 (MAC SUF-CMA game for $A$): $A$ gets access to a tag oracle $\text{Tag}_K(\cdot)$. $A$ outputs $(M^*, T^*)$. $A$ wins if $\text{Verify}_K(M^*, T^*) = 1$ (i.e., $T^* = F_K(M^*)$) and $(M^*, T^*)$ was not queried by $A$ to the tag oracle.
Wait, if there is no verification oracle, $A$ just outputs $(M^*, T^*)$. The winning condition is $T^* = F_K(M^*)$ and $(M^*, T^*)$ was not output by the tag oracle during the game.

Let's construct $B$ that simulates the MAC game for $A$.
$B$ receives access to $\mathcal{O}$. $B$ runs $A$. When $A$ queries $M_i$ to the tag oracle, $B$ queries $\mathcal{O}(M_i)$ and returns the result.
When $A$ outputs $(M^*, T^*)$, $B$ sets $b' = 1$ if $T^* = \mathcal{O}(M^*)$ and $(M^*, T^*)$ was not queried before, and $b' = 0$ otherwise.
Wait, if $\mathcal{O} = F_K$, then $B$'s view is exactly the SUF-CMA game. The probability that $b'=1$ is $\Pr[\text{SUF-CMA}_A \text{ wins}]$.
If $\mathcal{O} = f$ (a truly random function), what is the probability that $T^* = f(M^*)$ and $(M^*, T^*)$ was not queried?
If $M^*$ was never queried to the tag oracle, then $f(M^*)$ is uniformly distributed in $\mathcal{T}$ and independent of $A$'s view (except that $M^*$ wasn't queried). So the probability that $T^*$ equals this random value is $1/|\mathcal{T}|$.
If $M^*$ was queried before, say to $M_i$, then $f(M^*) = f(M_i) = T_i$. The pair $(M^*, T^*)$ must be different from any previously output pair. If $A$ outputs $(M^*, T^*)$ where $M^* = M_i$ and $T^* = T_i$, it's not a new pair. If $T^* \neq T_i$, then $T^* \neq f(M^*)$ with probability 1 (since $f$ is a function, $f(M_i)$ is fixed to $T_i$).
So in the random function case, $A$ can only win if $M^*$ was never queried, and $T^*$ happens to equal $f(M^*)$, which has probability $1/|\mathcal{T}|$.
Wait, is it exactly $1/|\mathcal{T}|$? Yes, because $f(M^*)$ is uniform and independent of $T^*$.
Thus, $\Pr[\text{SUF-CMA}_A \text{ wins} \mid \mathcal{O} = f] = 1/|\mathcal{T}|$.
So $|\Pr[\text{SUF-CMA}_A \text{ wins}] - 1/|\mathcal{T}|| = \text{Adv}_{PRF}^B$.
Therefore, $\Pr[\text{SUF-CMA}_A \text{ wins}] \leq \text{Adv}_{PRF}^B + 1/|\mathcal{T}|$.

Let's double check the strong unforgeability definition.
Strong unforgeability means that the adversary cannot produce *any* new valid tag-message pair. Even if the message was previously queried, the tag must be new.
If the adversary queries $M$ and gets $T = F_K(M)$, and then outputs $(M, T)$, it's not a win.
If it outputs $(M, T')$ with $T' \neq T$, it wins if $T' = F_K(M)$. But $F_K(M)$ is uniquely $T$, so $T' \neq T$ means $T' \neq F_K(M)$, so it doesn't win.
Thus, for a PRF, producing a new valid pair for a previously queried message is impossible (probability 0).
So the only way to win against a PRF is to output $(M^*, T^*)$ where $M^*$ was never queried.
Against a random function $f$, if $M^*$ was never queried, $f(M^*)$ is uniform, so probability of guessing it is $1/|\mathcal{T}|$.
If $M^*$ was queried, $f(M^*)$ is fixed to the previously returned value, so probability of producing a *new* valid pair is 0.
So in both cases (PRF and Random Function), the adversary can only win by guessing $f(M^*)$ for a fresh $M^*$.
Wait, this means $\Pr[\text{Win} \mid F_K] = \Pr[\text{Guess } F_K(M^*) \text{ for fresh } M^*]$.
And $\Pr[\text{Win} \mid f] = 1/|\mathcal{T}|$.
The difference is exactly bounded by the PRF advantage.
So $\text{Adv}_{MAC}^{SUF}(A) \leq \text{Adv}_{PRF}(B) + 1/|\mathcal{T}|$.

Let's structure the proof properly.
1. Define the PRF advantage of $B$: $\text{Adv}_{PRF}^B = | \Pr[B^{\mathcal{O}} = 1 \mid \mathcal{O} \leftarrow F_K] - \Pr[B^{\mathcal{O}} = 1 \mid \mathcal{O} \leftarrow \mathcal{R}] |$, where $\mathcal{R}$ is the set of all functions $\mathcal{X} \rightarrow \mathcal{T}$.
2. Define the SUF-CMA advantage of $A$: $\text{Adv}_{MAC}^{SUF}(A) = \Pr[A^{\text{Tag}_K} \text{ outputs } (M^*, T^*) \text{ s.t. } T^* = \text{Tag}_K(M^*) \text{ and } (M^*, T^*) \notin \text{Queries}]$.
3. Construct $B$ that simulates the MAC oracle for $A$ using its own oracle $\mathcal{O}$.
   - $B$ runs $A$.
   - On query $M_i$ from $A$, $B$ queries $\mathcal{O}(M_i)$, stores the pair $(M_i, \mathcal{O}(M_i))$, and returns $\mathcal{O}(M_i)$ to $A$.
   - When $A$ outputs $(M^*, T^*)$, $B$ outputs 1 if $T^* = \mathcal{O}(M^*)$ and $(M^*, T^*)$ was not returned by the oracle earlier, else 0.
4. Analyze $B$'s behavior in both worlds:
   - World $F_K$: $\mathcal{O}(\cdot) = F_K(\cdot)$. This is identical to the SUF-CMA game. So $\Pr[B^{F_K} = 1] = \Pr[A \text{ wins SUF-CMA}]$.
   - World $\mathcal{R}$: $\mathcal{O}(\cdot) = f$, where $f$ is a truly random function.
     If $A$ outputs a pair $(M^*, T^*)$ where $M^*$ was never queried, then $f(M^*)$ is uniformly distributed in $\mathcal{T}$ and independent of $A$'s view (since $M^*$ was not queried, $f(M^*)$ was never revealed). The probability that $T^* = f(M^*)$ is exactly $1/|\mathcal{T}|$.
     If $A$ outputs a pair $(M^*, T^*)$ where $M^*$ was previously queried to $M_i$, then $f(M^*) = f(M_i) = T_i$. For the pair to be valid and new, we need $T^* = T_i$ and $(M^*, T^*) \neq (M_i, T_i)$. But if $M^* = M_i$ and $T^* = T_i$, the pair is not new. If $T^* \neq T_i$, then $T^* \neq f(M^*)$, so it's not valid. Thus, $A$ can never win in this case.
     Therefore, $\Pr[B^{\mathcal{R}} = 1] = 1/|\mathcal{T}|$.
5. Combine to get the bound:
   $\text{Adv}_{MAC}^{SUF}(A) = \Pr[B^{F_K} = 1] = \Pr[B^{F_K} = 1] - \Pr[B^{\mathcal{R}} = 1] + 1/|\mathcal{T}| \leq \text{Adv}_{PRF}^B + 1/|\mathcal{T}|$.

Is there any nuance about "strongly unforgeable"?
Sometimes strong unforgeability is defined as: adversary wins if it produces $(M^*, T^*)$ such that $T^* = \text{Tag}_K(M^*)$ and $(M^*, T^*)$ was not output by the tag oracle.
This matches my definition.
What if the question implies a verification oracle? "You may use a security model in which the MAC adversary does not have access to a verification oracle." This simplifies things, as I assumed.
The proof is standard. I will write it out clearly.

Let's refine the notation.
$|\mathcal{T}|$ is the size of the tag space.
Adversary $A$ makes $q$ tag queries.
$B$ makes at most $q+1$ queries to its oracle.
$\text{Adv}_{PRF}^B$ is the advantage of distinguishing $F_K$ from random.
The bound is $\text{Adv}_{SUF-CMA}(A) \leq \text{Adv}_{PRF}(B) + \frac{1}{|\mathcal{T}|}$.

Wait, should I mention that $B$ runs in the same time as $A$ and makes the same number of queries? Yes, this is standard in such proofs.
Also, clarify the winning condition for $A$: outputs $(M^*, T^*)$ such that $\text{Verify}_K(M^*, T^*) = 1$ (i.e., $T^* = F_K(M^*)$) and $(M^*, T^*)$ was not previously output by the tag oracle.
Since there is no verification oracle, $A$ just outputs the pair.
The proof holds.

Let's write it out step-by-step.
- Define PRF advantage.
- Define SUF-CMA advantage.
- Describe the reduction $B$.
- Analyze Game 0 ($F_K$) and Game 1 ($f$).
- Conclude the bound.

One minor point: In the random function case, if $A$ queries $M^*$ and gets $T$, and then outputs $(M^*, T)$, it's not a win. If it outputs $(M^*, T')$ with $T' \neq T$, it's not a valid tag. So probability of winning is indeed 0 for previously queried messages.
For unqueried messages, probability is $1/|\mathcal{T}|$.
So the analysis is solid.

Structure of the answer:
**Proof Sketch:**

1. **Definitions:**
   Let $\text{Adv}_{PRF}^B = | \Pr[B^{F_K(\cdot)} = 1] - \Pr[B^{f(\cdot)} = 1] |$, where $K \leftarrow \{0,1\}^k$ and $f \leftarrow \mathcal{R}$ is a truly random function.
   Let $\text{Adv}_{MAC}^{\text{SUF}}(A) = \Pr[A^{\text{Tag}_K(\cdot)} \text{ outputs } (M^*, T^*) \text{ s.t. } T^* = F_K(M^*) \text{ and } (M^*, T^*) \notin \mathcal{Q}]$, where $\mathcal{Q}$ is the set of tag-message pairs returned to $A$.

2. **Reduction:**
   We construct a PRF adversary $B$ that interacts with an oracle $\mathcal{O}$. $B$ runs $A$ internally.
   - When $A$ queries a message $M_i$, $B$ queries $\mathcal{O}(M_i)$, stores $(M_i, \mathcal{O}(M_i))$, and returns $\mathcal{O}(M_i)$ to $A$.
   - When $A$ outputs a forgery $(M^*, T^*)$, $B$ outputs $1$ if $T^* = \mathcal{O}(M^*)$ and $(M^*, T^*)$ was not in the previously returned pairs; otherwise $B$ outputs $0$.
   Clearly, $B$ runs in time roughly equal to $A$ and makes at most one more query to its oracle than $A$ makes to its tag oracle.

3. **Analysis:**
   - **Case 1:** $\mathcal{O} = F_K$. The simulation is perfect. $B$ outputs 1 if and only if $A$ wins the SUF-CMA game. Thus, $\Pr[B^{F_K} = 1] = \text{Adv}_{MAC}^{\text{SUF}}(A)$.
   - **Case 2:** $\mathcal{O} = f$, a truly random function. We calculate $\Pr[B^f = 1]$.
     - If $A$ outputs $(M^*, T^*)$ where $M^*$ was previously queried to $M_i$, then $f(M^*) = f(M_i) = T_i$. For $B$ to output 1, we need $T^* = T_i$ and $(M^*, T^*) \neq (M_i, T_i)$. But if $M^* = M_i$ and $T^* = T_i$, the pair is not new. Thus, $A$ can never succeed with a previously queried message.
     - If $M^*$ was never queried, then $f(M^*)$ is uniformly distributed in $\mathcal{T}$ and independent of $A$'s view (since $M^*$ was not queried, $f(M^*)$ was never revealed). The probability that $T^*$ happens to equal this random value is exactly $1/|\mathcal{T}|$.
     Therefore, $\Pr[B^f = 1] = \frac{1}{|\mathcal{T}|}$.

4. **Conclusion:**
   By the definition of PRF advantage,
   $$ |\text{Adv}_{MAC}^{\text{SUF}}(A) - \frac{1}{|\mathcal{T}|}| = |\Pr[B^{F_K} = 1] - \Pr[B^f = 1]| \leq \text{Adv}_{PRF}^B $$
   Rearranging gives the concrete security bound:
   $$ \text{Adv}_{MAC}^{\text{SUF}}(A) \leq \text{Adv}_{PRF}^B + \frac{1}{|\mathcal{T}|} $$
   This completes the proof.

Check for any missing details.
- "You may use a security model in which the MAC adversary does not have access to a verification oracle." -> Handled.
- "stating a concrete security bound on the advantage of a MAC adversary A in terms of the PRF advantage of a related adversary B." -> Handled.
- "Give rigorous reasoning for each claim" -> Handled.
- Format: Markdown at `/app/answers/A.md`.

One detail: The problem says "strongly unforgeable". In some contexts, SUF allows producing a new tag for a previously queried message. But as I reasoned, for a deterministic function like a PRF, you cannot produce a new valid tag for a previously queried message because the tag is unique. So the probability of winning via a reused message is 0 for the PRF, and also 0 for the random function (as shown). So the bound holds.
Actually, wait. If $A$ queries $M$, gets $T$, and outputs $(M, T)$, it's not a win. If it outputs $(M, T')$ with $T' \neq T$, it's not valid. So yes, probability is 0.
What if the MAC was randomized? The problem says $\text{Tag}(K, M) = F(K, M)$, which is deterministic. So my reasoning holds perfectly.

I will formulate the response carefully.
I'll use standard LaTeX formatting for math.
The file path is `/app/answers/A.md`.
I will just output the content of the file.

Let's double check the exact wording of the bound.
$\text{Adv}_{SUF-CMA}^{MAC}(A) \leq \text{Adv}_{PRF}^{F}(B) + \frac{1}{|\mathcal{T}|}$.
This is standard and correct.

One minor thing: Is it possible that $A$ queries $M^*$, gets $T$, and then outputs $(M^*, T)$? The condition for SUF is that the output pair $(M^*, T^*)$ was not previously output by the tag oracle. Since $(M^*, T)$ was output by the tag oracle, outputting it again is not a win. So my condition `(M^*, T^*) not in Queries` covers this correctly.

Everything seems solid. I will generate the markdown response now.
I'll make sure to explicitly define the games and the reduction clearly.
The structure:
- Introduction/Setup
- Definitions of Advantages
- The Reduction (Adversary B)
- Game Analysis (Real vs Random)
- Security Bound Derivation
This matches a rigorous exam answer.
No extra fluff.
Proceeding. 
Self-Correction/Refinement during thought: 
Should I mention that $B$ doesn't know $K$? Yes, standard in PRF reductions. $B$ just uses the oracle.
Should I specify the query complexity? "B makes at most $q+1$ queries if A makes $q$ queries." Good to include for completeness.
The tag space size is $|\mathcal{T}|$.
All good.
Output matches the requested format.
I will produce the markdown content now. 
Final check of the question: "Give a sketch proof that the resulting scheme is strongly unforgeable, stating a concrete security bound on the advantage of a MAC adversary A in terms of the PRF advantage of a related adversary B."
Yes.
Done. 
Output Generation. 
[Content matches the drafted response]
```markdown
**Proof Sketch:**

1. **Definitions and Setup:**
   Let $\text{Adv}_{\text{PRF}}^B(\mathcal{O}) = | \Pr[B^{\mathcal{O}} = 1 \mid \mathcal{O} \leftarrow F_K] - \Pr[B^{\mathcal{O}} = 1 \mid \mathcal{O} \leftarrow \mathcal{R}] |$, where $K \leftarrow \{0,1\}^k$ and $\mathcal{R}$ is the set of all truly random functions $f: \mathcal{X} \rightarrow \mathcal{T}$.
   Let $\text{Adv}_{\text{MAC}}^{\text{SUF}}(A) = \Pr[A^{\text{Tag}_K(\cdot)} \text{ outputs } (M^*, T^*) \text{ s.t. } T^* = F_K(M^*) \text{ and } (M^*, T^*) \notin \mathcal{Q}]$, where $\mathcal{Q}$ is the set of tag-message pairs returned by $A$'s tag oracle during execution.

2. **Reduction Construction:**
   We construct a PRF adversary $B$ that uses $A$ as a subroutine. $B$ has access to an oracle $\mathcal{O}$.
   - $B$ runs $A$ internally.
   - When $A$ queries a message $M_i$ to its tag oracle, $B$ queries $\mathcal{O}(M_i)$, stores the pair $(M_i, \mathcal{O}(M_i))$ in a list $\mathcal{L}$, and returns $\mathcal{O}(M_i)$ to $A$.
   - When $A$ outputs a forgery candidate $(M^*, T^*)$, $B$ outputs $1$ if $T^* = \mathcal{O}(M^*)$ and $(M^*, T^*) \notin \mathcal{L}$; otherwise, $B$ outputs $0$.
   Clearly, $B$ runs in time roughly equal to $A$ and makes at most $q+1$ queries to its oracle if $A$ makes $q$ tag queries.

3. **Game Analysis:**
   We analyze $B$'s behavior in the two worlds defined by the PRF advantage:
   - **World 1 ($\mathcal{O} = F_K$):** The simulation provided to $A$ is identical to the real SUF-CMA security game for the MAC scheme. Therefore, $B$ outputs 1 if and only if $A$ successfully forges a tag. Thus, $\Pr[B^{F_K} = 1] = \text{Adv}_{\text{MAC}}^{\text{SUF}}(A)$.
   - **World 2 ($\mathcal{O} = f$, a random function):** We calculate $\Pr[B^f = 1]$.
     - If $A$ outputs a pair $(M^*, T^*)$ where $M^*$ was previously queried to some $M_i$, then $f(M^*) = f(M_i) = T_i$ (where $T_i$ is the value $A$ received). For $B$ to output 1, we need $T^* = T_i$ and $(M^*, T^*) \neq (M_i, T_i)$. However, if $M^* = M_i$ and $T^* = T_i$, the pair is not new. Thus, it is impossible for $A$ to win with a previously queried message.
     - If $M^*$ was never queried, then $f(M^*)$ is uniformly distributed in $\mathcal{T}$ and is information-theoretically independent of $A$'s view (since $M^*$ was not queried, $f(M^*)$ was never revealed to $A$). The probability that $T^*$ happens to equal this random value is exactly $1/|\mathcal{T}|$.
     Therefore, $\Pr[B^f = 1] = \frac{1}{|\mathcal{T}|}$.

4. **Concrete Security Bound:**
   Combining the two cases with the definition of PRF advantage:
   $$ \left| \text{Adv}_{\text{MAC}}^{\text{SUF}}(A) - \frac{1}{|\mathcal{T}|} \right| = \left| \Pr[B^{F_K} = 1] - \Pr[B^f = 1] \right| \leq \text{Adv}_{\text{PRF}}^B $$
   Rearranging the inequality yields the desired security bound:
   $$ \text{Adv}_{\text{MAC}}^{\text{SUF}}(A) \leq \text{Adv}_{\text{PRF}}^B + \frac{1}{|\mathcal{T}|} $$
   This shows that any efficient adversary capable of breaking the strong unforgeability of the MAC can be converted into an efficient adversary capable of distinguishing the PRF from a random function, with at most an additional advantage of $1/|\mathcal{T}|$. This completes the proof.
```
All steps are rigorous and follow standard cryptographic reduction proofs. The formatting matches the request. I will output this exactly. 
One detail: `|\mathcal{T}|` should be written as `|\mathcal{T}|`. LaTeX handles it.
The prompt asks to write the answer to `/app/answers/A.md`. I will just provide the markdown content as requested.
Final check of the question text: "Give a sketch proof... stating a concrete security bound... You may use a security model in which the MAC adversary does not have access to a verification oracle."
Everything aligns.
Proceeds. 
Output Generation. 
(Self-Correction/Note during drafting: I should ensure the markdown is raw text without extra wrappers if possible, but the prompt says "Reply only with the exact content of the answer file". I will just output the markdown content.)
Done. 
[Output Generation] -> *Proceeds*
