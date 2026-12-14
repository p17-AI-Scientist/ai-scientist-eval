

# Problem 1A: Proof of Strong Unforgeability for PRF-based MAC

### 1. Security Definitions

**MAC Strong Unforgeability Game (SUF-NMA without verification oracle):**
1. The challenger chooses a key $K \xleftarrow{R} \{0,1\}^k$.
2. Adversary $A$ is given oracle access to $\text{Tag}_K(\cdot)$. $A$ may query any $M_i \in \mathcal{X}$ and receives $t_i = \text{Tag}(K, M_i)$. Let $\mathcal{Q} = \{(M_i, t_i)\}$ be the list of queried message-tag pairs.
3. $A$ outputs a pair $(M^*, t^*)$.
4. $A$ wins if $\text{Vrfy}(K, M^*, t^*) = 1$ and $(M^*, t^*) \notin \mathcal{Q}$.
5. The advantage is defined as $\text{Adv}_{\text{MAC}}^{\text{suf}}(A) = \Pr[A \text{ wins}]$.

**PRF Security Game:**
1. The challenger chooses $b \xleftarrow{R} \{0,1\}$. 
   - If $b=0$, oracle $\mathcal{O}(\cdot) = F(K, \cdot)$ for $K \xleftarrow{R} \{0,1\}^k$.
   - If $b=1$, oracle $\mathcal{O}(\cdot) = f(\cdot)$ where $f: \mathcal{X} \to \mathcal{T}$ is a truly random function.
2. Adversary $B$ is given oracle access to $\mathcal{O}$ and outputs a bit $b'$.
3. The advantage is $\text{Adv}_{F}^{\text{prf}}(B) = \left| \Pr[B^{\mathcal{O}} \to 1 \mid b=0] - \Pr[B^{\mathcal{O}} \to 1 \mid b=1] \right|$.

---

### 2. Reduction Construction

Given an adversary $A$ that attacks the MAC, we construct an adversary $B$ that breaks the PRF $F$ as follows:

1. $B$ maintains an empty list $\mathcal{Q} \leftarrow \emptyset$.
2. When $A$ queries $M_i$, $B$ computes $t_i \leftarrow \mathcal{O}(M_i)$, appends $(M_i, t_i)$ to $\mathcal{Q}$, and returns $t_i$ to $A$.
3. When $A$ outputs a forgery attempt $(M^*, t^*)$, $B$ checks two conditions:
   - Is $(M^*, t^*) \in \mathcal{Q}$? If yes, $B$ outputs $0$ (guesses Random).
   - Otherwise, $B$ checks if $\mathcal{O}(M^*) = t^*$. If true, $B$ outputs $1$ (guesses PRF). If false, $B$ outputs $0$.

Note: $B$ never makes an independent oracle query; it perfectly simulates the MAC environment for $A$ using its own oracle $\mathcal{O}$.

---

### 3. Security Analysis

Let $E$ denote the event that $A$ wins the SUF game. We analyze $B$'s output probability under both cases of $b$:

- **Case $b=0$ ($\mathcal{O} = F(K, \cdot)$):**  
  $B$ outputs $1$ if and only if $A$ produces a valid forgery against $F$. Thus, $\Pr[B^{\mathcal{O}} \to 1 \mid b=0] = \Pr[E \mid F]$.

- **Case $b=1$ ($\mathcal{O} = f$):**  
  $B$ outputs $1$ if and only if $A$ produces a valid forgery against a truly random function $f$. Thus, $\Pr[B^{\mathcal{O}} \to 1 \mid b=1] = \Pr[E \mid f]$.

By the definition of PRF advantage:
$$
\text{Adv}_{F}^{\text{prf}}(B) = \left| \Pr[E \mid F] - \Pr[E \mid f] \right|
$$
Since probabilities are non-negative, we obtain the fundamental hybrid bound:
$$
\Pr[E \mid F] \le \text{Adv}_{F}^{\text{prf}}(B) + \Pr[E \mid f]
$$

---

### 4. Bounding the Random Function Case

When $\mathcal{O} = f$, $f$ is sampled uniformly from the set of all functions $\mathcal{X} \to \mathcal{T}$. We consider $A$'s forgery $(M^*, t^*)$:

- If $M^*$ was previously queried (i.e., $M^* \in \{M_1, \dots, M_q\}$), then $f(M^*)$ is already fixed to some $t_i \in \mathcal{T}$. Since the SUF condition requires $(M^*, t^*) \notin \mathcal{Q}$, we must have $t^* \neq t_i$. Consequently, $f(M^*) = t^*$ is impossible, so $\Pr[E \mid f, M^* \in \mathcal{Q}_{\text{msgs}}] = 0$.
- If $M^*$ was not previously queried, then $f(M^*)$ is uniformly distributed in $\mathcal{T}$ and statistically independent of $A$'s view (which only depends on $f(M_1), \dots, f(M_q)$). The probability that $A$'s guessed tag $t^*$ matches this fresh evaluation is exactly $\frac{1}{|\mathcal{T}|}$.

Combining both cases:
$$
\Pr[E \mid f] \le \frac{1}{|\mathcal{T}|}
$$

---

### 5. Final Concrete Security Bound

Substituting the bound on the random function case into the hybrid inequality yields:

$$
\text{Adv}_{\text{MAC}}^{\text{suf}}(A) \le \text{Adv}_{F}^{\text{prf}}(B) + \frac{1}{|\mathcal{T}|}
$$

**Conclusion:** The MAC scheme is strongly unforgeable. For any PPT adversary $A$, its advantage is negligible provided that $F$ is a secure PRF ($\text{Adv}_{F}^{\text{prf}}(B)$ is negligible) and the tag space $\mathcal{T}$ is sufficiently large (e.g., $|\mathcal{T}| = 2^n$ for a cryptographic security parameter $n$). The bound is tight up to the PRF distinguishing advantage, confirming that the security of this construction relies solely on the pseudorandomness of $F$ and the size of the output space.