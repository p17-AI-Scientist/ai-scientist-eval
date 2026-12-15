# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 1

You are taking a written university "Applied Cryptography" exam.

# Problem 1 (25 points)

## Problem context

This question is about PRFs and nonce-based MAC algorithms.

## Question A (6 points)

One can construct a MAC scheme from a PRF $F : \{0, 1\}^k \times \mathcal{X} \rightarrow \mathcal{T}$ by defining the Tag algorithm as follows: for $K \in \{0, 1\}^k$ and $M \in \mathcal{X}$, define $\text{Tag}(K, M) = F(K, M)$. Give a sketch proof that the resulting scheme is strongly unforgeable, stating a concrete security bound on the advantage of a MAC adversary $A$ in terms of the PRF advantage of a related adversary $B$. (You may use a security model in which the MAC adversary does not have access to a verification oracle.)

## How to submit

Write your complete answer to `/app/answers/A.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 1

### Sketch Proof of Strong Unforgeability

1. **Security Model**:
   - We consider a security model where the MAC adversary $A$ does not have access to a verification oracle. The adversary's goal is to produce a valid tag for a message it has not queried before.

2. **PRF Advantage**:
   - Let $B$ be a PRF adversary. The PRF advantage of $B$ is defined as the difference between its success probability in distinguishing the PRF from a truly random function and the probability of a random guess.

3. **Reduction**:
   - Suppose there exists a MAC adversary $A$ that can forge a tag for a new message with non-negligible probability $\epsilon$. We can construct a PRF adversary $B$ that uses $A$ to distinguish the PRF from a random function.
   - The PRF adversary $B$ simulates the MAC adversary $A$. It provides $A$ with a key $K$ and answers its tag queries using the PRF $F(K, M)$.
   - If $F$ is a truly random function, $A$ would have no better success than guessing a random tag. If $F$ is the PRF, $A$ might be able to exploit the structure of the PRF to forge a tag.

4. **Security Bound**:
   - The advantage of the MAC adversary $A$ in forging a tag is bounded by the advantage of the PRF adversary $B$ in distinguishing the PRF from a random function.
   - Specifically, if $B$ has advantage $\epsilon'$ in distinguishing the PRF, then the advantage of $A$ in forging a tag is at most $\epsilon' + \text{negl}(k)$, where $\text{negl}(k)$ is a negligible function in the security parameter $k$.

### Conclusion

The resulting MAC scheme is strongly unforgeable, and the advantage of a MAC adversary $A$ is bounded by the PRF advantage of a related adversary $B$. This reduction shows that the security of the MAC scheme relies on the security of the underlying PRF.

## Earlier part 6

## Question F (4 points)

Recall that an $\epsilon$-Difference Unpredictable Hash Function ($\epsilon$-DUHF) is a keyed hash function $H : \mathcal{K} \times \mathcal{M} \rightarrow \mathcal{T}$ such that, for all $\delta \in \mathcal{T}$, and all $m_1, m_2 \in \mathcal{M}$ with $m_1 \neq m_2$:
$$\Pr_K[H(K, m_1) - H(K, m_2) = \delta] \leq \epsilon.$$
Here “$-$” denotes the inverse of some group operation “$+$” on the set $\mathcal{T}$ and the probability is taken over a uniform distribution on $K \in \mathcal{K}$.
The Carter-Wegman construction builds a nonce-based MAC scheme by combining a PRF $F$ with outputs in $\mathcal{T}$ and an $\epsilon$-DUHF $H$. The MAC tags are of the form $F(K_1, N) + H(K_2, M)$, where $N$ is the nonce, $M$ is the message and $K_1$, $K_2$ are keys.
Explain at a high-level why this MAC is secure, by considering the two cases where i) the adversary outputs a forgery for a nonce not used in any of its tag oracle queries, and ii) the adversary outputs a forgery for a nonce that was previously used in one of its tag oracle queries.

## How to submit

Write your complete answer to `/app/answers/F.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 6

# Answer to Question F

The Carter-Wegman construction combines a pseudorandom function (PRF) $F$ with an $\\epsilon$-Difference Unpredictable Hash Function ($\\epsilon$-DUHF) $H$ to create a nonce-based MAC scheme. The security of this MAC can be understood by examining two cases:

### i) Forgery for a Nonce Not Used in Any Tag Oracle Queries

1. **Structure of the MAC**: The MAC tag is of the form $F(K_1, N) + H(K_2, M)$, where $N$ is the nonce, $M$ is the message, and $K_1$, $K_2$ are keys.

2. **Security of the PRF**: The PRF $F$ ensures that $F(K_1, N)$ is pseudorandom. This means that without knowledge of $K_1$, an adversary cannot predict $F(K_1, N)$ for a new nonce $N$.

3. **Security of the $\\epsilon$-DUHF**: The $\\epsilon$-DUHF $H$ ensures that the difference $H(K_2, M_1) - H(K_2, M_2)$ is unpredictable for any two distinct messages $M_1$ and $M_2$. This property is crucial for the security of the MAC.

4. **Combined Security**: To forge a valid tag for a new nonce $N$, the adversary would need to guess both $F(K_1, N)$ and $H(K_2, M)$ correctly. Since $F$ is a PRF and $H$ is an $\\epsilon$-DUHF, the probability of successfully guessing these values is negligible. Specifically, the probability is bounded by the sum of the advantages of breaking the PRF and the $\\epsilon$-DUHF.

### ii) Forgery for a Nonce That Was Previously Used in One of Its Tag Oracle Queries

1. **Nonce Reuse**: If the adversary tries to forge a tag for a nonce $N$ that was previously used, it must produce a different message $M'$ such that $F(K_1, N) + H(K_2, M')$ is a valid tag.

2. **Difference Unpredictability**: The $\\epsilon$-DUHF $H$ ensures that $H(K_2, M) - H(K_2, M')$ is unpredictable. This means that even if the adversary knows $H(K_2, M)$ for some message $M$, it cannot compute $H(K_2, M')$ for a different message $M'$ without knowledge of $K_2$.

3. **Security Reduction**: The security of the MAC in this case reduces to the security of the $\\epsilon$-DUHF. The adversary's advantage in forging a tag is bounded by $\\epsilon$, the difference unpredictability parameter of $H$.

### Conclusion

The Carter-Wegman MAC is secure because it combines the pseudorandomness of the PRF $F$ with the difference unpredictability of the $\\epsilon$-DUHF $H$. This combination ensures that an adversary cannot forge valid tags, whether for new nonces or previously used nonces, without knowledge of the secret keys $K_1$ and $K_2$. The security is formally captured by the sum of the advantages of breaking the PRF and the $\\epsilon$-DUHF.
