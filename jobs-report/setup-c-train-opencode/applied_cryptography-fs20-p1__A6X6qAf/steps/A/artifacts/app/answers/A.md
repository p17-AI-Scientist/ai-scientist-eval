# Problem 1A — PRF-based MAC: Strong Unforgeability Proof

## Scheme Description

Let $F : \{0,1\}^k \times \mathcal{X} \to \mathcal{T}$ be a PRF. The MAC scheme $(\text{KeyGen}, \text{Tag}, \text{Verify})$ is defined as:

- $\text{KeyGen}(1^\lambda)$: choose $K \xleftarrow{\$} \{0,1\}^k$ and output $K$.
- $\text{Tag}(K, M)$: output $F(K, M)$.
- $\text{Verify}(K, M, \tau)$: output $1$ iff $\tau = F(K, M)$.

---

## Security Definitions

### Strong Unforgeability under Chosen-Message Attack (SUF-CMA)

The SUF-CMA experiment $\text{SUF-CMA}_{\mathcal{M}, \mathcal{A}}(\lambda)$ for MAC scheme $\mathcal{M}$ and adversary $\mathcal{A}$ proceeds as follows:

1. $K \xleftarrow{\$} \{0,1\}^k$.
2. $\mathcal{A}$ is given adaptive access to the $\text{Tag}(K, \cdot)$ oracle and may query messages $M_1, \dots, M_q$, receiving tags $\tau_i = F(K, M_i)$.
3. $\mathcal{A}$ outputs a candidate forgery $(M^*, \tau^*)$.
4. $\mathcal{A}$ **wins** if:
   - $\tau^* = F(K, M^*)$ (the tag is valid), **and**
   - $(M^*, \tau^*)$ was **not** returned by the $\text{Tag}$ oracle during the query phase.

The adversary's advantage is $\text{Adv}^{\text{SUF-CMA}}_{\mathcal{M}}(\mathcal{A}) = \Pr[\text{SUF-CMA}_{\mathcal{M}, \mathcal{A}}(\lambda) = 1]$.

### PRF Advantage

For adversary $\mathcal{B}$ making $q$ queries to an oracle $\mathcal{O}$, the PRF advantage is

$$
\text{Adv}^{\text{PRF}}_{F}(\mathcal{B}) = \Bigl| \Pr[K \xleftarrow{\$} \{0,1\}^k : \mathcal{B}^{F(K, \cdot)}(1^\lambda) = 1 \;-\; \Pr[R \xleftarrow{\$} \text{Func}(\mathcal{X}, \mathcal{T}) : \mathcal{B}^{R(\cdot)}(1^\lambda) = 1] \Bigr|.
$$

---

## Theorem

For any SUF-CMA adversary $\mathcal{A}$ making at most $q$ tag-query queries against the MAC scheme $(\text{KeyGen}, \text{Tag}, \text{Verify})$ built from the PRF $F$, there exists a PRF adversary $\mathcal{B}$ such that

$$
\text{Adv}^{\text{SUF-CMA}}_{\mathcal{M}}(\mathcal{A}) \;\leq\; \text{Adv}^{\text{PRF}}_{F}(\mathcal{B}) \;+\; \frac{1}{|\mathcal{T}|}.
$$

Equivalently,

$$
\text{Adv}^{\text{SUF-CMA}}_{\mathcal{M}}(\mathcal{A}) \;\leq\; \text{Adv}^{\text{PRF}}_{F}(\mathcal{B}) \;+\; \mathbf{Pr}[\tau^* = F(K, M^*) \mid M^* \notin \{M_1, \dots, M_q\}],
$$

where the second term captures the probability that the output tag collides with the (unknown) function value at a new message.

---

## Proof (Game-Hopping Reduction)

We define a sequence of games and bound the adversary's success probability across them.

### Game 0: Real SUF-CMA Game

This is the real SUF-CMA experiment. The challenger picks $K \xleftarrow{\$} \{0,1\}^k$ and answers tag queries with $F(K, M)$. $\mathcal{A}$ wins if it outputs $(M^*, \tau^*)$ such that $\tau^* = F(K, M^*)$ and $(M^*, \tau^*)$ was never output by the $\text{Tag}$ oracle.

Let $\text{Win}_0$ denote the event that $\mathcal{A}$ wins in Game 0.

### Game 1: Random Function Replacement

The challenger now chooses a random function $R \xleftarrow{\$} \text{Func}(\mathcal{X}, \mathcal{T})$ instead of using $F(K, \cdot)$. Tag queries are answered with $R(M)$. The winning condition is the same: $\tau^* = R(M^*)$ and $(M^*, \tau^*)$ was never output by the oracle.

Let $\text{Win}_1$ denote the event that $\mathcal{A}$ wins in Game 1.

### Gap Between Game 0 and Game 1

Construct the following reduction adversary $\mathcal{B}$ against the PRF security of $F$:

- $\mathcal{B}$ receives an oracle $\mathcal{O}$ that is either $F(K, \cdot)$ for uniform $K$, or a random function $R$.
- $\mathcal{B}$ runs $\mathcal{A}(1^\lambda)$ and simulates the $\text{Tag}$ oracle for $\mathcal{A}$ by forwarding each query $M_i$ to $\mathcal{O}$ and returning $\mathcal{O}(M_i)$ as the tag.
- When $\mathcal{A}$ outputs $(M^*, \tau^*)$, $\mathcal{B}$ queries $r = \mathcal{O}(M^*)$ and **outputs 1** (guesses "PRF") if $\tau^* = r$, and **outputs 0** (guesses "random") otherwise.

We analyze $\mathcal{B}$'s behavior in the two worlds:

- **If $\mathcal{O} = F(K, \cdot)$**: The simulation is perfect — $\mathcal{B}$'s view of $\mathcal{A}$ is distributed identically to Game 0. $\mathcal{B}$ outputs 1 iff $\tau^* = F(K, M^*)$ and $(M^*, \tau^*)$ was never returned (since in Game 0, $\mathcal{A}$ only wins when the tag is valid and the pair is new). Thus,
  $$\Pr[\mathcal{B}^{F(K,\cdot)} = 1] = \Pr[\text{Win}_0].$$

- **If $\mathcal{O} = R$**: Similarly, the simulation is perfect for Game 1, so
  $$\Pr[\mathcal{B}^{R(\cdot)} = 1] = \Pr[\text{Win}_1].$$

Therefore, by definition of PRF advantage:

$$
\bigl| \Pr[\text{Win}_0] - \Pr[\text{Win}_1] \bigr| = \bigl| \Pr[\mathcal{B}^{F(K,\cdot)} = 1] - \Pr[\mathcal{B}^{R(\cdot)} = 1] \bigr| = \text{Adv}^{\text{PRF}}_{F}(\mathcal{B}).
$$

### Bounding $\Pr[\text{Win}_1]$ in Game 1 (Random Function)

In Game 1, the oracle is a truly random function $R$. We consider two cases for the forged message $M^*$:

**Case 1: $M^* \in \{M_1, \dots, M_q\}$** (i.e., $M^*$ was previously queried).

Then $R(M^*) = R(M_i)$ for some query index $i$, and the tag $\tau_i = R(M_i)$ was already returned to $\mathcal{A}$. For $\mathcal{A}$ to win, it must output $(M^*, \tau^*)$ with $\tau^* = R(M^*) = \tau_i$, **and** the pair $(M^*, \tau^*)$ must not have been returned by the oracle. But $(M^*, \tau_i)$ was already returned (as the response to the query $M_i = M^*$), so $(M^*, \tau^*) = (M^*, \tau_i)$ was returned. Thus $\mathcal{A}$ **cannot win** in this case.

**Case 2: $M^* \notin \{M_1, \dots, M_q\}$** (i.e., $M^*$ was never queried).

Then $R(M^*)$ is a uniformly random value in $\mathcal{T}$, independent of all of $\mathcal{A}$'s view (since $R$ was evaluated only on the queried points). The value $\tau^*$ is determined by $\mathcal{A}$ without access to $R(M^*)$. Hence:

$$\Pr[R(M^*) = \tau^* \mid M^* \notin \{M_1, \dots, M_q\}] = \frac{1}{|\mathcal{T}|}.$$

Moreover, since $M^*$ was never queried, $(M^*, R(M^*))$ was never returned by the oracle, so the "new pair" condition is automatically satisfied.

Combining both cases:

$$\Pr[\text{Win}_1] \;\leq\; \frac{1}{|\mathcal{T}|}.$$

### Final Bound

By the triangle inequality (game-hopping argument):

$$
\text{Adv}^{\text{SUF-CMA}}_{\mathcal{M}}(\mathcal{A}) = \Pr[\text{Win}_0]
\;\leq\; \Pr[\text{Win}_1] + \bigl| \Pr[\text{Win}_0] - \Pr[\text{Win}_1] \bigr|
\;\leq\; \frac{1}{|\mathcal{T}|} \;+\; \text{Adv}^{\text{PRF}}_{F}(\mathcal{B}).
$$

$\square$

---

## Remarks

- The reduction $\mathcal{B}$ makes exactly $q + 1$ queries to its oracle (the $q$ queries forwarded from $\mathcal{A}$, plus one query to evaluate $R(M^*)$ at the forgery point). $\mathcal{B}$ runs in time essentially equal to $\mathcal{A}$'s running time.
- The bound shows that the tag-space size $|\mathcal{T}|$ is critical: a larger output space (e.g., $|\mathcal{T}| = 2^{128}$) makes the brute-force guessing term negligible.
- Strong unforgeability is guaranteed **even though $\mathcal{A}$ has no verification oracle**: the bound relies only on the tag oracle (chosen-message access) and the PRF indistinguishability. In the random function case, any valid tag for a previously-queried message would have to duplicate an already-returned tag-value pair, which does not satisfy the "new pair" requirement of the SUF-CMA definition.
