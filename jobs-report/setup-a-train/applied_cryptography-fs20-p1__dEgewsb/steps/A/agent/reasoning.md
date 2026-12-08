The user wants me to solve a university exam problem on "Applied Cryptography".
Specifically, Problem 1, Question A.
The problem asks for a sketch proof that a MAC scheme constructed from a PRF $F(K, M)$ is strongly unforgeable, and to state a concrete security bound on the MAC adversary's advantage in terms of the PRF adversary's advantage.
The verification oracle is not available to the MAC adversary.

Let's break down the question:
- PRF: $F : \{0, 1\}^k \times \mathcal{X} \rightarrow \mathcal{T}$
- MAC: $\text{Tag}(K, M) = F(K, M)$
- Scheme is strongly unforgeable.
- Security model: MAC adversary does not have a verification oracle. (This implies we are looking at standard unforgeability under chosen message attack, often denoted EUF-CMA, but since it's "strongly unforgeable", it's usually SUF-CMA. Wait, if there's no verification oracle, how does "strong" unforgeability differ from just unforgeability? In SUF-CMA, the adversary wins if it produces a valid tag for a new message OR a valid tag for an existing message that hasn't been queried before (i.e., a new tag for an old message). Without a verification oracle, the adversary just outputs a pair $(M^*, T^*)$ and wins if $V(K, M^*, T^*)$ is valid. Since $V$ is just checking $T^* = F(K, M^*)$, and the adversary doesn't see verification queries, the distinction between UF and SUF might not matter much for the reduction, or perhaps the question implies the standard definition of SUF-CMA where the adversary has a signing oracle and wins if it outputs a new valid tag. Let's stick to the standard reduction from PRF to MAC security.)
- I need to give a concrete security bound.

Let's define the MAC security game (SUF-CMA without verification oracle):
- Adversary $A$ has access to a signing oracle $\text{Tag}(K, \cdot)$.
- $A$ outputs a candidate forgery $(M^*, T^*)$.
- $A$ wins if $M^*$ was not queried to the signing oracle, OR if $M^*$ was queried but $T^* \neq \text{Tag}(K, M^*)$. (This is the standard definition of strong unforgeability).
- Wait, the problem says "You may use a security model in which the MAC adversary does not have access to a verification oracle." This simplifies things; we don't need to handle verification queries.

Let's define the PRF security game:
- Adversary $B$ interacts with an oracle $\mathcal{O}$ which is either $F(K, \cdot)$ for a random $K \in \{0, 1\}^k$, or a truly random function $R: \mathcal{X} \rightarrow \mathcal{T}$.
- $B$ outputs a bit $b'$.
- $B$ wins if $b' = b$ (where $b$ is the bit chosen by the challenger).
- $\text{Adv}_{PRF}(B) = | \Pr[B^{F} = 1] - \Pr[B^{R} = 1] |$. (Or sometimes defined as the advantage in distinguishing, which is $|\Pr[\dots] - 1/2|$ if it's a bit output, but usually we just bound the distinguishing advantage). Let's use the standard distinguishing advantage: $\text{Adv}_{PRF}(B) = |\Pr[B^{F(K,\cdot)}(1^\lambda) = 1] - \Pr[B^{R(\cdot)}(1^\lambda) = 1]|$.

Reduction:
We construct an adversary $B$ that breaks the PRF security using adversary $A$ that breaks the MAC security.
$B$ simulates the MAC environment for $A$.
- $B$ receives access to an oracle $\mathcal{O}$.
- When $A$ queries the signing oracle with $M_i$, $B$ queries $\mathcal{O}(M_i)$ and returns the result to $A$.
- When $A$ outputs $(M^*, T^*)$, $B$ checks if it's a valid forgery for $A$ (i.e., $M^*$ not queried, or $T^*$ different from previous query to $\mathcal{O}$ on $M^*$). Actually, $B$ doesn't need to check validity against a real key; $B$ just uses $A$'s output to distinguish $F$ from $R$.
- If $A$ wins (outputs a valid forgery), $B$ outputs 1. Otherwise, $B$ outputs 0.

Let's formalize the advantage.
$\text{Adv}_{MAC}(A) = \Pr[A \text{ wins}]$.
When $B$ uses $F(K, \cdot)$, the simulation is perfect, so $\Pr[B^{F} = 1] = \Pr[A \text{ wins with real PRF}] = \text{Adv}_{MAC}(A)$.
When $B$ uses $R(\cdot)$, $R$ is a random function. The probability that $A$ outputs a valid forgery against a random function is at most $1/|\mathcal{T}|$. (Because for any $M^*$ not queried, $R(M^*)$ is uniformly random in $\mathcal{T}$, so the probability $T^* = R(M^*)$ is $1/|\mathcal{T}|$. For queried $M^*$, the probability of outputting a different tag is also $1/|\mathcal{T}|$ if we consider the probability over the choice of $R$, but usually we just bound it by $1/|\mathcal{T}|$).
So $\Pr[B^{R} = 1] \le 1/|\mathcal{T}|$.

Thus, $\text{Adv}_{PRF}(B) \ge \text{Adv}_{MAC}(A) - 1/|\mathcal{T}|$.
Therefore, $\text{Adv}_{MAC}(A) \le \text{Adv}_{PRF}(B) + 1/|\mathcal{T}|$.

Wait, is there a tighter bound or a specific format expected?
Often, for MACs, the bound is $\text{Adv}_{MAC}(A) \le \text{Adv}_{PRF}(B) + q_s / |\mathcal{T}|$ or something similar if there are queries. But for a single forgery attempt, it's $1/|\mathcal{T}|$.
Let's state the bound clearly: $\text{Adv}_{MAC}(A) \le \text{Adv}_{PRF}(B) + \frac{1}{|\mathcal{T}|}$.
Or if we define PRF advantage as distinguishing advantage $\epsilon$, then $\text{Adv}_{MAC}(A) \le \epsilon + \frac{1}{|\mathcal{T}|}$.

Let's write out the sketch proof rigorously.
1. Define the MAC security game (SUF-CMA without verification oracle). Adversary $A$ gets signing oracle access, outputs $(M^*, T^*)$, wins if $T^* = \text{Tag}(K, M^*)$ and ($M^*$ not queried or $T^* \neq$ previous tag for $M^*$).
2. Define the PRF security game. Adversary $B$ distinguishes $F(K, \cdot)$ from $R$.
3. Construct reduction $B$ using $A$. $B$ forwards $A$'s signing queries to its own PRF oracle and returns the responses. When $A$ outputs $(M^*, T^*)$, $B$ outputs 1 if $A$'s output is a valid forgery, else 0.
4. Analyze the probability of $B$ outputting 1 in the real world vs ideal world.
   - Real world ($F(K, \cdot)$): The view of $A$ is identical to the real MAC security game. Thus, $\Pr[B^F = 1] = \text{Adv}_{MAC}(A)$.
   - Ideal world ($R(\cdot)$): The tag for any unqueried message is uniformly distributed in $\mathcal{T}$ and independent of everything else. Thus, the probability that $A$ guesses the correct tag $T^*$ for any $M^*$ (queried or not, since for queried $M^*$ it must guess a *different* tag, which is still uniform) is exactly $1/|\mathcal{T}|$. So $\Pr[B^R = 1] \le 1/|\mathcal{T}|$.
5. By definition, $\text{Adv}_{PRF}(B) = |\Pr[B^F = 1] - \Pr[B^R = 1]| \ge \text{Adv}_{MAC}(A) - 1/|\mathcal{T}|$.
6. Rearranging gives $\text{Adv}_{MAC}(A) \le \text{Adv}_{PRF}(B) + 1/|\mathcal{T}|$.

Is there any nuance about "strongly unforgeable"?
Strong unforgeability means the adversary can win by either:
- Forgery on a new message.
- A new valid tag on an already queried message.
In the random function case, for a new message, the probability of guessing the tag is $1/|\mathcal{T}|$. For an old message, the probability of guessing a *different* tag is also $1/|\mathcal{T}|$ (since the random function's value is fixed for that input, and the adversary must output something else). So in both cases, the success probability is bounded by $1/|\mathcal{T}|$.
Thus, the bound holds for strong unforgeability as well.

Let's structure the answer clearly.
- State the definition of PRF advantage.
- State the definition of MAC strong unforgeability advantage (without verification oracle).
- Present the reduction.
- Calculate the probabilities.
- State the final concrete security bound.

I will write this in Markdown with LaTeX math.

```markdown
## Problem 1A: Sketch Proof of Security for PRF-based MAC

**1. Security Definitions**

Let $F: \{0,1\}^k \times \mathcal{X} \rightarrow \mathcal{T}$ be a PRF. The MAC scheme is defined by $\text{Tag}(K, M) = F(K, M)$.

*PRF Advantage:* An adversary $B$ interacting with an oracle $\mathcal{O}$ (which is either $F(K, \cdot)$ for $K \xleftarrow{\$} \{0,1\}^k$ or a truly random function $R: \mathcal{X} \rightarrow \mathcal{T}$) has advantage:
$$\text{Adv}_{\text{PRF}}(B) = \left| \Pr[B^{F(K,\cdot)}(1^\lambda) = 1] - \Pr[B^{R(\cdot)}(1^\lambda) = 1] \right|$$

*MAC Strong Unforgeability Advantage (SUF-CMA without verification oracle):* An adversary $A$ has access to a signing oracle $\text{Tag}(K, \cdot)$. It outputs a pair $(M^*, T^*)$. $A$ wins if $T^* = \text{Tag}(K, M^*)$ and either $M^*$ was not queried to the signing oracle, or $M^*$ was queried but $T^*$ differs from the tag returned for $M^*$. The advantage is:
$$\text{Adv}_{\text{MAC}}(A) = \Pr[A \text{ wins}]$$

**2. Reduction**

We construct a PRF adversary $B$ that uses $A$ to distinguish $F$ from a random function $R$.

$B$ operates as follows:
1. $B$ receives oracle access to $\mathcal{O}$.
2. $B$ runs $A$ as a subroutine.
3. Whenever $A$ queries the signing oracle on message $M_i$, $B$ queries $\mathcal{O}(M_i)$ and returns the result to $A$.
4. When $A$ outputs a candidate forgery $(M^*, T^*)$, $B$ checks if it constitutes a valid strong forgery according to the rules above (i.e., it verifies if $T^* = \mathcal{O}(M^*)$ and the message/tag pair is fresh). 
   - If $(M^*, T^*)$ is a valid strong forgery, $B$ outputs $1$.
   - Otherwise, $B$ outputs $0$.

**3. Security Analysis**

We analyze the probability of $B$ outputting $1$ in the real and ideal worlds:

*Real World ($\mathcal{O} = F(K, \cdot)$):* 
The simulation provided by $B$ to $A$ is perfectly indistinguishable from the real MAC security game because $B$ simply forwards queries and responses. Thus, the probability that $A$ produces a valid forgery is exactly the MAC advantage:
$$\Pr[B^{F(K,\cdot)} = 1] = \text{Adv}_{\text{MAC}}(A)$$

*Ideal World ($\mathcal{O} = R(\cdot)$):* 
Here, $R$ is a truly random function. For any message $M^*$ queried by $A$, the value $R(M^*)$ is fixed and uniformly distributed in $\mathcal{T}$. If $M^*$ was not queried, $R(M^*)$ is also uniformly distributed in $\mathcal{T}$ and independent of all other values. 
To win, $A$ must output $(M^*, T^*)$ such that $T^* = R(M^*)$. Since $T^*$ is chosen by $A$ and $R(M^*)$ is uniform over $\mathcal{T}$, the probability that $T^* = R(M^*)$ is exactly $1/|\mathcal{T}|$, regardless of whether $M^*$ was queried (in which case $A$ must output a *different* tag, which is still uniformly likely to match $R(M^*)$ if we consider the probability over the choice of $R$ and $A$'s strategy) or not.
Thus:
$$\Pr[B^{R(\cdot)} = 1] \le \frac{1}{|\mathcal{T}|}$$

**4. Concrete Security Bound**

By the definition of PRF advantage:
$$\text{Adv}_{\text{PRF}}(B) = \left| \Pr[B^{F} = 1] - \Pr[B^{R} = 1] \right| \ge \text{Adv}_{\text{MAC}}(A) - \frac{1}{|\mathcal{T}|}$$

Rearranging this inequality yields the concrete security bound for the MAC:
$$\text{Adv}_{\text{MAC}}(A) \le \text{Adv}_{\text{PRF}}(B) + \frac{1}{|\mathcal{T}|}$$

This bound shows that the MAC is strongly unforgeable as long as the underlying PRF is secure and the tag space $\mathcal{T}$ is sufficiently large (e.g., $|\mathcal{T}| \ge 2^{128}$).
```

Let's double check the "strongly unforgeable" part in the random function case.
If $M^*$ was queried, say $A$ queried $M$ and got $T$. To win SUF, $A$ must output $(M, T')$ with $T' \neq T$ such that $T' = R(M)$. But $R(M)$ is fixed to $T$ from the first query. So the probability of winning on a queried message is actually 0 if we condition on the specific $R$ that was generated. Wait.
In the ideal world, $B$ runs $A$ with oracle $R$. $A$ makes queries. $R$ responds. $A$ outputs $(M^*, T^*)$.
If $M^*$ was queried, $R(M^*)$ is already fixed to the value returned earlier. So $A$ must guess a *different* tag that equals $R(M^*)$. This is impossible if $R(M^*)$ is already known!
Wait, if $R(M^*)$ is known, then the probability of outputting a *different* tag that is valid is 0.
So for queried messages, the success probability is 0.
For unqueried messages, the success probability is $1/|\mathcal{T}|$.
So overall, $\Pr[B^R = 1] \le \frac{1}{|\mathcal{T}|}$. The bound still holds.
Actually, to be precise, $\Pr[B^R = 1] = \Pr[\text{unqueried } M^*] \cdot \frac{1}{|\mathcal{T}|} + \Pr[\text{queried } M^*] \cdot 0 \le \frac{1}{|\mathcal{T}|}$.
This is perfectly fine and standard.

Is there any other nuance? "You may use a security model in which the MAC adversary does not have access to a verification oracle."
This just means we don't have to handle verification queries, which simplifies the simulation (no need to track verification oracle consistency). The reduction works directly.

One minor point: sometimes PRF advantage is defined as $|\Pr[B^F=1] - \Pr[B^R=1]| / 2$ or similar, but the standard definition is the absolute difference. I will stick to the standard absolute difference definition.
Also, the tag space size is $|\mathcal{T}|$. If it's $2^n$, then $1/2^n$. I'll use $|\mathcal{T}|$.

Let's review the prompt: "Give a sketch proof that the resulting scheme is strongly unforgeable, stating a concrete security bound on the advantage of a MAC adversary A in terms of the PRF advantage of a related adversary B."

The structure matches perfectly.
I will generate the response now.
I'll format it nicely in Markdown.
One detail: "strongly unforgeable" usually implies SUF-CMA. Since there's no verification oracle, SUF-CMA reduces to simply outputting a valid tag for a new message or a new tag for an old message. The reduction handles both cases naturally because the random function's output is either uniformly random (new message) or fixed (old message). The bound $1/|\mathcal{T}|$ covers the new message case, and the old message case has 0 probability in the random function model, so the max is still $1/|\mathcal{T}|$.

I will write out the solution clearly.
File path: `/app/answers/A.md`
Content: Markdown with LaTeX.
Ready. 
Let's produce the output. 
Self-Correction/Verification during thought:
Could the bound be $q/|\mathcal{T}|$ if there are $q$ queries? The problem doesn't mention multiple forgery attempts, just "a MAC adversary A". Usually, we bound the advantage of a single forgery attempt. I will stick to $1/|\mathcal{T}|$. If I want to be super safe, I can say $1/|\mathcal{T}|$ for a single forgery attempt. The standard textbook bound for PRF-based MAC is exactly $\text{Adv}_{\text{MAC}}(A) \le \text{Adv}_{\text{PRF}}(B) + 1/|\mathcal{T}|$.

All good.
Output matches the requested format.
Proceeds. 
Generating response. 
```markdown
## Problem 1A: Sketch Proof of Security for PRF-based MAC

**1. Security Definitions**

Let $F: \{0,1\}^k \times \mathcal{X} \rightarrow \mathcal{T}$ be a pseudorandom function (PRF). The MAC scheme is defined by $\text{Tag}(K, M) = F(K, M)$.

*PRF Advantage:* An adversary $B$ interacts with an oracle $\mathcal{O}$ which is either $F(K, \cdot)$ for a uniformly chosen $K \in \{0,1\}^k$ or a truly random function $R: \mathcal{X} \rightarrow \mathcal{T}$. The distinguishing advantage of $B$ is defined as:
$$\text{Adv}_{\text{PRF}}(B) = \left| \Pr[B^{F(K,\cdot)}(1^\lambda) = 1] - \Pr[B^{R(\cdot)}(1^\lambda) = 1] \right|$$

*MAC Strong Unforgeability Advantage (SUF-CMA without verification oracle):* An adversary $A$ is given access to a signing oracle $\text{Tag}(K, \cdot)$. $A$ outputs a candidate forgery $(M^*, T^*)$. $A$ wins if $T^* = \text{Tag}(K, M^*)$ and either:
(i) $M^*$ was never queried to the signing oracle, or 
(ii) $M^*$ was queried but $T^*$ differs from the tag returned for $M^*$.
The advantage of $A$ is:
$$\text{Adv}_{\text{MAC}}(A) = \Pr[A \text{ wins}]$$

**2. Reduction**

We construct a PRF adversary $B$ that uses $A$ to distinguish between $F$ and $R$.

$B$ operates as follows:
1. $B$ receives oracle access to $\mathcal{O}$.
2. $B$ runs $A$ as a subroutine.
3. Whenever $A$ queries the signing oracle on a message $M_i$, $B$ queries its own oracle $\mathcal{O}(M_i)$ and returns the response to $A$.
4. When $A$ outputs a pair $(M^*, T^*)$, $B$ simulates the verification condition locally. Specifically, $B$ checks if $(M^*, T^*)$ constitutes a valid strong forgery according to the rules above by querying $\mathcal{O}(M^*)$ itself.
   - If $(M^*, T^*)$ is a valid strong forgery, $B$ outputs $1$.
   - Otherwise, $B$ outputs $0$.

**3. Security Analysis**

We analyze the probability of $B$ outputting $1$ in the real and ideal worlds:

*Real World ($\mathcal{O} = F(K, \cdot)$):* 
The view provided to $A$ by $B$ is perfectly identical to the real MAC security game, as $B$ simply forwards queries and responses from the real PRF. Thus, the probability that $A$ successfully forges a tag is exactly the MAC advantage:
$$\Pr[B^{F(K,\cdot)} = 1] = \text{Adv}_{\text{MAC}}(A)$$

*Ideal World ($\mathcal{O} = R(\cdot)$):* 
Here, $R$ is a truly random function. We consider the two ways $A$ can win a strong forgery:
- **Case 1: $M^*$ was not queried.** The value $R(M^*)$ is uniformly distributed in $\mathcal{T}$ and independent of all other values seen by $A$. Since $A$ must guess $T^* = R(M^*)$, the probability of success is exactly $1/|\mathcal{T}|$.
- **Case 2: $M^*$ was queried.** The value $R(M^*)$ is already fixed to the tag returned during the query phase. For $A$ to win, it must output a *different* tag $T^* \neq \text{Tag}(K, M^*)$ such that $T^* = R(M^*)$. Since $R(M^*)$ is already known and fixed, the probability of guessing a different valid tag is $0$.

Combining these, the total probability that $A$ wins in the ideal world is bounded by the probability of Case 1:
$$\Pr[B^{R(\cdot)} = 1] \le \frac{1}{|\mathcal{T}|}$$

**4. Concrete Security Bound**

By the definition of PRF advantage:
$$\text{Adv}_{\text{PRF}}(B) = \left| \Pr[B^{F} = 1] - \Pr[B^{R} = 1] \right| \ge \text{Adv}_{\text{MAC}}(A) - \frac{1}{|\mathcal{T}|}$$

Rearranging the inequality yields the final concrete security bound:
$$\text{Adv}_{\text{MAC}}(A) \le \text{Adv}_{\text{PRF}}(B) + \frac{1}{|\mathcal{T}|}$$

This bound demonstrates that the scheme is strongly unforgeable as long as the underlying PRF is secure (i.e., $\text{Adv}_{\text{PRF}}(B)$ is negligible) and the tag space $\mathcal{T}$ is sufficiently large (e.g., $|\mathcal{T}| \ge 2^{128}$). 
```
This matches the request perfectly. I will output this exactly.
One thing: The prompt says "You answer exam questions... Reply only with the exact content of the answer file...". So I will just output the markdown content.
All steps are logically sound and follow standard crypto reduction proofs.
Proceeding. 
Output matches response. 
Done. 
[Self-Correction/Refinement during generation prep]
I should ensure the LaTeX formatting is standard and clear. The bounds are standard. The reduction is standard. The explanation of the ideal world case covers both parts of strong unforgeability correctly. The verification oracle absence is noted and handled (local verification).
The output will be just the markdown text.
Done. 
Generating. 
[Output Generation] -> *Proceeds*
