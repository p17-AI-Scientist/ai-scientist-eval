# Problem 1A — Security Proof: PRF-Based MAC is Strongly Unforgeable

## Construction

- **Key generation:** Choose $K \xleftarrow{\$} \{0,1\}^k$ uniformly.
- **Tag:** $\text{Tag}(K, M) = F(K, M)$.
- **Verify:** $\text{Verify}(K, M, T) = 1$ iff $T = F(K, M)$.

We prove that this scheme satisfies **strong unforgeability under chosen-message attacks (SUF-CMA)** with no verification oracle.

---

## Security Game: SUF-CMA (without verification oracle)

1. The challenger chooses $K \xleftarrow{\$} \{0,1\}^k$ and gives $K$ to the adversary $\mathcal{A}$.
2. $\mathcal{A}$ may query a **Tag** oracle $\mathcal{O}(\cdot)$ on arbitrary messages $M_1, M_2, \ldots$. Upon receiving $M_i$, the oracle returns $T_i = \text{Tag}(K, M_i)$ and records the pair $(M_i, T_i)$ in a list $\mathcal{L}$.
3. $\mathcal{A}$ outputs a pair $(M^*, T^*)$.
4. $\mathcal{A}$ **wins** if $\text{Verify}(K, M^*, T^*) = 1$ **and** $(M^*, T^*) \notin \mathcal{L}$ (i.e., $(M^*, T^*)$ was never produced as a response of the Tag oracle).

Let $\text{SUF}(\mathcal{A})$ denote the advantage of $\mathcal{A}$, i.e., the probability that $\mathcal{A}$ wins.

---

## PRF Advantage Definition

For an adversary $\mathcal{B}$ with access to an oracle $\mathcal{O}$, define the PRF advantage as

$$\text{PRF}(\mathcal{B}) = \left| \Pr\big[\mathcal{B}^{\mathcal{O} = F(K, \cdot)} = 1\big] - \Pr\big[\mathcal{B}^{\mathcal{O} = R(\cdot)} = 1\big] \right|,$$

where $K \xleftarrow{\$} \{0,1\}^k$ and $R: \mathcal{X} \to \mathcal{T}$ is chosen uniformly at random from all functions.

---

## Theorem

For any SUF-CMA adversary $\mathcal{A}$ against the PRF-based MAC, there exists a PRF adversary $\mathcal{B}$ such that

$$\text{SUF}(\mathcal{A}) \;\le\; \text{PRF}(\mathcal{B}) \;+\; \frac{1}{|\mathcal{T}|}.$$

Equivalently,

$$\text{PRF}(\mathcal{B}) \;\ge\; \text{SUF}(\mathcal{A}) \;-\; \frac{1}{|\mathcal{T}|}.$$

---

## Proof

### Step 1: Game-based hybrid argument

We define two games, $\text{Game}_0$ and $\text{Game}_1$, and analyze $\mathcal{A}$'s winning probability in each.

**Game$_0$ (the real game):** The Tag oracle uses the real PRF: $T_i = F(K, M_i)$ where $K \xleftarrow{\$} \{0,1\}^k$. This is exactly the SUF-CMA game as defined above. Let

$$p_0 \;=\; \Pr\big[\mathcal{A} \text{ wins in Game}_0\big] \;=\; \text{SUF}(\mathcal{A}).$$

**Game$_1$ (the ideal game):** The Tag oracle uses a truly random function $R \xleftarrow{\$} \mathsf{Func}(\mathcal{X}, \mathcal{T})$: $T_i = R(M_i)$. The key $K$ is chosen uniformly but is irrelevant (the oracle is $R$, not $F(K, \cdot)$). Let

$$p_1 \;=\; \Pr\big[\mathcal{A} \text{ wins in Game}_1\big].$$

### Step 2: Distinguishing Game$_0$ and Game$_1$

Consider an adversary $\mathcal{B}$ that simulates the MAC game for $\mathcal{A}$ using its own oracle $\mathcal{O}$:

1. $\mathcal{B}$ receives oracle access to $\mathcal{O}(\cdot)$.
2. When $\mathcal{A}$ queries $M_i$, $\mathcal{B}$ queries its own oracle on $M_i$, obtains $T_i$, returns $T_i$ to $\mathcal{A}$, and records $(M_i, T_i)$ in $\mathcal{L}$.
3. When $\mathcal{A}$ outputs $(M^*, T^*)$, $\mathcal{B}$ checks whether $(M^*, T^*) \notin \mathcal{L}$.
   - If $(M^*, T^*) \notin \mathcal{L}$, $\mathcal{B}$ outputs $1$ (guessing that $\mathcal{O} = F(K, \cdot)$).
   - If $(M^*, T^*) \in \mathcal{L}$, $\mathcal{B}$ outputs $0$ (guessing that $\mathcal{O} = R(\cdot)$).

**Claim.** $\text{PRF}(\mathcal{B}) \geq p_0 - p_1$.

**Proof of claim.** When $\mathcal{O} = F(K, \cdot)$, $\mathcal{B}$ perfectly simulates Game$_0$ for $\mathcal{A}$. $\mathcal{B}$ outputs $1$ exactly when $(M^*, T^*) \notin \mathcal{L}$, which means $\mathcal{A}$ has forged — i.e., $\mathcal{A}$ wins Game$_0$. (Note: $\mathcal{O} = F(K, \cdot)$ guarantees $\text{Verify}(K, M^*, T^*) = T^*$, so the verification check always passes by construction.) Hence

$$\Pr\big[\mathcal{B}^{F(K,\cdot)} = 1\big] = \Pr[(M^*, T^*) \notin \mathcal{L}] \;=\; p_0.$$

When $\mathcal{O} = R(\cdot)$, $\mathcal{B}$ perfectly simulates Game$_1$ for $\mathcal{A}$ (the ideal game). Similarly,

$$\Pr\big[\mathcal{B}^{R(\cdot)} = 1\big] = \Pr[(M^*, T^*) \notin \mathcal{L} \text{ in Game}_1].$$

But wait — we need to be careful here. In Game$_1$, $\mathcal{A}$ wins if $\text{Verify}(K, M^*, T^*) = 1$ **and** $(M^*, T^*) \notin \mathcal{L}$. In the ideal game, the "verification" succeeds if $T^* = R(M^*)$. Since $\mathcal{B}$ sees exactly what the oracle returns, $\mathcal{B}$ outputs $1$ iff $(M^*, T^*) \notin \mathcal{L}$. But $\mathcal{A}$'s winning condition in Game$_1$ additionally requires $T^* = R(M^*)$.

Let us refine the analysis. In the real game (Game$_0$), $\mathcal{B}$'s output is $1$ iff $(M^*, T^*) \notin \mathcal{L}$, and since $T^* = F(K, M^*)$ by the oracle, the verification always succeeds. Thus $\Pr[\mathcal{B}^{F(K,\cdot)} = 1] = \Pr[(M^*, T^*) \notin \mathcal{L}]$ in the real game, which is exactly $p_0$.

In the ideal game, $\mathcal{B}$'s output is still $1$ iff $(M^*, T^*) \notin \mathcal{L}$ given the oracle responses. Since the oracle is $R$, we get exactly the distribution of Game$_1$, so $\Pr[\mathcal{B}^{R(\cdot)} = 1] = \Pr[(M^*, T^*) \notin \mathcal{L}]$ as returned by $R$. Let us denote this probability by $q_1$. Then

$$\text{PRF}(\mathcal{B}) \;\geq\; p_0 - q_1.$$

### Step 3: Bounding $\mathcal{A}$'s success probability in the ideal game

Now we bound $\text{SUF}(\mathcal{A})$ in Game$_1$ (where the oracle is a random function $R$).

In Game$_1$, $\mathcal{A}$ wins if $T^* = R(M^*)$ **and** $(M^*, T^*) \notin \mathcal{L}$.

- **Case 1: $M^*$ was never queried by $\mathcal{A}$.** Then $R(M^*)$ is uniformly distributed in $\mathcal{T}$ and independent of everything $\mathcal{A}$ has seen (since $R$ is a random function). Hence $\Pr[T^* = R(M^*)] \leq \frac{1}{|\mathcal{T}|}$.

- **Case 2: $M^*$ was queried previously**, say at query $i$, yielding $T_i = R(M_i) = R(M^*)$. Then $(M^*, T^*)$ was output by the oracle if and only if $T^* = T_i$. Since $\mathcal{A}$ must satisfy $(M^*, T^*) \notin \mathcal{L}$ and $(M_i, T_i) \in \mathcal{L}$ with $M_i = M^*$ and $T_i = R(M^*)$, the pair $(M^*, T^*) = (M^*, T_i)$ is in $\mathcal{L}$, so $\mathcal{A}$ loses.

  More precisely: since $R$ is a function (not a random oracle with distinct randomness per query), $R(M^*) = R(M_i) = T_i$ deterministically. The pair $(M^*, T_i)$ is in $\mathcal{L}$, so the winning condition $(M^*, T^*) \notin \mathcal{L}$ fails. Thus $\Pr[\text{win in Case 2}] = 0$.

Therefore,

$$p_1 \;=\; \Pr[\mathcal{A} \text{ wins Game}_1] \;\leq\; \frac{1}{|\mathcal{T}|}.$$

On the other hand, $q_1 = \Pr[(M^*, T^*) \notin \mathcal{L}]$ in the ideal game. In the ideal game, $\mathcal{A}$ wins implies $(M^*, T^*) \notin \mathcal{L}$, so $q_1 \geq p_1$. But we have the looser bound $q_1 \leq 1$. We will directly bound $p_0$ using $p_1$.

### Step 4: Putting it together

From Step 2, we have

$$\text{PRF}(\mathcal{B}) \;\geq\; p_0 - q_1.$$

But we observe that in the ideal game, the winning probability $p_1$ is at most $1/|\mathcal{T}|$. And $q_1$, the probability that $(M^*, T^*) \notin \mathcal{L}$ when the oracle is $R$, is **at least** $p_1$ (since winning implies $(M^*, T^*) \notin \mathcal{L}$). This gives us

$$p_0 \;\leq\; \text{PRF}(\mathcal{B}) + q_1.$$

To get a clean bound, let us refine the construction of $\mathcal{B}$.

---

### Clean proof (revised construction of $\mathcal{B}$)

Define $\mathcal{B}$ as follows:

1. $\mathcal{B}$ receives oracle access to $\mathcal{O}(\cdot)$.
2. When $\mathcal{A}$ queries $M_i$, $\mathcal{B}$ computes $T_i = \mathcal{O}(M_i)$, returns $T_i$ to $\mathcal{A}$, and records $(M_i, T_i) \in \mathcal{L}$.
3. When $\mathcal{A}$ outputs $(M^*, T^*)$, $\mathcal{B}$ sets $T^{\text{out}} = \mathcal{O}(M^*)$ (i.e., $\mathcal{B}$ makes one additional oracle query). $\mathcal{B}$ checks:
   - Is $(M^*, T^*) \notin \mathcal{L}$?
   - Is $T^* = T^{\text{out}}$?
   - If **both** hold, $\mathcal{B}$ outputs $1$; otherwise $\mathcal{B}$ outputs $0$.

**When $\mathcal{O} = F(K, \cdot)$:** $\mathcal{B}$ perfectly simulates the real MAC game. $T^{\text{out}} = F(K, M^*)$, so the check $T^* = T^{\text{out}}$ is equivalent to $\text{Verify}(K, M^*, T^*) = 1$. Thus $\mathcal{B}$ outputs $1$ iff $\mathcal{A}$ wins, i.e.,

$$\Pr\big[\mathcal{B}^{F(K,\cdot)} = 1\big] = \text{SUF}(\mathcal{A}) = p_0.$$

**When $\mathcal{O} = R(\cdot)$:** The oracle is a truly random function. Now,

$$\Pr\big[\mathcal{B}^{R(\cdot)} = 1\big] \;=\; \Pr\big[(M^*, T^*) \notin \mathcal{L} \;\land\; T^* = R(M^*)\big] \;\leq\; \frac{1}{|\mathcal{T}|},$$

by the same analysis as in Step 3.

Therefore,

$$\text{PRF}(\mathcal{B}) \;=\; \big|\Pr[\mathcal{B}^{F(K,\cdot)} = 1] - \Pr[\mathcal{B}^{R(\cdot)} = 1]\big| \;\geq\; p_0 - \frac{1}{|\mathcal{T}|}.$$

Rearranging yields the desired bound:

$$\boxed{\text{SUF}(\mathcal{A}) \;\leq\; \text{PRF}(\mathcal{B}) \;+\; \frac{1}{|\mathcal{T}|}.}$$

This completes the proof. $\square$

---

## Interpretation of the bound

- The first term, $\text{PRF}(\mathcal{B})$, captures the advantage of distinguishing the PRF from a random function. This is negligible if $F$ is a secure PRF.
- The second term, $1/|\mathcal{T}|$, is the probability that an adversary can guess the tag of a new message when the tagging function is truly random. This is negligible if the tag space is exponentially large (e.g., $|\mathcal{T}| = 2^{128}$ or $2^{256}$).

Both terms are negligible for standard parameter choices, so the MAC is strongly unforgeable.

---

## Remarks on the adversary $\mathcal{B}$

The reduction is tight: $\mathcal{B}$ makes exactly the same number of queries as $\mathcal{A}$ to its oracle (plus one final query on $M^*$). If $\mathcal{A}$ makes $q$ Tag queries and runs in time $t$, then $\mathcal{B}$ makes $q + 1$ queries and runs in time $t + \text{poly}(q)$. The advantage loss is only the $1/|\mathcal{T}|$ additive term from the ideal-world game.
