

# Problem 1, Question A: Proof of Strong Unforgeability

## 1. Scheme and Security Definition
Let $\text{MAC} = (\text{Gen}, \text{Tag}, \text{Verify})$ be the construction where $\text{Tag}(K, M) = F(K, M)$ and $\text{Verify}(K, M, T) = (T == F(K, M))$. 
An adversary $A$ playing the Strong Unforgeability under Chosen Message Attack (SUF-CMA) game receives $q$ pairs $(M_i, T_i = F(K, M_i))$ from a challenger. $A$ then outputs a pair $(M^*, T^*)$. $A$ wins if:
1. $\text{Verify}(K, M^*, T^*) = 1$
2. Either $M^* \notin \{M_1, \dots, M_q\}$ (new message) or ($M^* \in \{M_1, \dots, M_q\}$ and $T^* \neq T_{M^*}$).

## 2. Reduction from Determinism
Since $F$ is a deterministic function, for any previously queried message $M_i$, the only valid tag is uniquely $F(K, M_i)$. If $A$ outputs $(M^*, T^*)$ with $M^* \in \{M_1, \dots, M_q\}$ and $T^* \neq T_{M^*}$, verification will necessarily fail. Therefore, $A$ can only win by successfully forging a valid tag for a **new** message $M^*$. This shows that SUF-CMA security for this deterministic scheme reduces to standard EUF-CMA security.

## 3. Reduction Adversary $B$
We construct an adversary $B$ that uses $A$ to distinguish the PRF $F$ from a random function $R: \mathcal{X} \rightarrow \mathcal{T}$. $B$ has oracle access to $O(\cdot)$:
1. $B$ runs $A$ on the security parameter.
2. Whenever $A$ makes a query $M_i$, $B$ queries its oracle $O(M_i)$ and returns the response $T_i$ to $A$. $B$ maintains a list of queried messages to keep track of $\{M_1, \dots, M_q\}$.
3. When $A$ outputs a forgery $(M^*, T^*)$, $B$ checks if $M^*$ is a new message (not in the query list). If it is new, $B$ checks if $T^* = O(M^*)$. 
   - If $T^* = O(M^*)$, $B$ outputs $1$ (guessing $O$ is the PRF).
   - Otherwise, $B$ outputs $0$.

## 4. Game Analysis
We define two games for $B$:
- **Game 0:** $O = F(K, \cdot)$. In this case, the simulation of the MAC game is perfect. $B$ outputs $1$ exactly when $A$ wins the SUF-CMA game. Thus, $\Pr[B^{F} = 1] = \text{Adv}_{A}^{\text{mac}}$.
- **Game 1:** $O = R$, a truly random function. The tags $T_1, \dots, T_q$ are uniformly distributed in $\mathcal{T}$. Since $M^*$ is guaranteed to be a new message, $R(M^*)$ is independent of $A$'s view and uniformly distributed over $\mathcal{T}$. The probability that $A$ guesses the correct tag is exactly $1/|\mathcal{T}|$. Thus, $\Pr[B^{R} = 1] = \frac{1}{|\mathcal{T}|}$.

## 5. Concrete Security Bound
By definition, the PRF advantage of $B$ is:
$$ \text{Adv}_{B}^{\text{prf}} = \left| \Pr[B^{F} = 1] - \Pr[B^{R} = 1] \right| = \left| \text{Adv}_{A}^{\text{mac}} - \frac{1}{|\mathcal{T}|} \right| $$
Rearranging the absolute value inequality yields the concrete security bound for the MAC scheme:
$$ \text{Adv}_{A}^{\text{mac}} \le \text{Adv}_{B}^{\text{prf}} + \frac{1}{|\mathcal{T}|} $$
Adversary $B$ runs $A$ and makes exactly $q$ queries to its oracle, so the computational overhead is negligible. This completes the proof.