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

## Earlier part 4

## Question D (4 points)

Define the syntax and correctness of a nonce-based MAC scheme in terms of its constituent algorithms (KGen, Tag, Vfy).

## How to submit

Write your complete answer to `/app/answers/D.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 4

# Nonce-Based MAC Scheme Definition

## Algorithms

### 1. Key Generation Algorithm (KGen)

**Syntax**:
```
KGen : {} → (K ∈ {0,1}^k)
```

**Correctness**:
- The output K must be a uniformly random string of length k
- The algorithm must be deterministic given a fixed seed (if used)

### 2. Tagging Algorithm (Tag)

**Syntax**:
```
Tag : {0,1}^k × {0,1}^n × N → T
  where:
  - K is the key from KGen
  - M is the message to be tagged
  - N is the nonce (unique for each message)
  - T is the tag output
```

**Correctness**:
- For any fixed key K and nonce N, Tag must be a function
- The output tag T must be of fixed length
- The algorithm must be efficient to compute

### 3. Verification Algorithm (Vfy)

**Syntax**:
```
Vfy : {0,1}^k × {0,1}^n × N × T → {0,1}
  where the inputs are the same as for Tag, plus T
```

**Correctness**:
- Vfy(K, M, N, Tag(K, M, N)) = 1 for all K, M, N
- For any K, M1 ≠ M2, N, if Tag(K, M1, N) = Tag(K, M2, N) then Vfy must output 0
- The algorithm must be efficient to compute

## Security Considerations

- The scheme must be strongly unforgeable: given access to Tag oracle, an adversary cannot produce a valid tag for a new message
- Nonces must be unique to prevent existential forgeries
- The security reduces to the underlying PRF security as shown in Question A

## Connection to Question A

The nonce-based MAC scheme defined above builds upon the PRF-based MAC concept from Question A by adding nonce handling:

1. The Tag algorithm now includes a nonce N as an additional input parameter
2. The Vfy algorithm must verify both the message and the nonce
3. The security reduction to the underlying PRF still holds, as the nonce ensures each message-tag pair is unique even for repeated messages

This addition of nonces provides additional security guarantees against certain types of attacks while maintaining the strong unforgeability property proven in Question A.

## Earlier part 5

## Question E (3 points)

Briefly define a suitable security notion for nonce-based MAC schemes.

## How to submit

Write your complete answer to `/app/answers/E.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 5

# Security Notion for Nonce-Based MAC Schemes

A suitable security notion for nonce-based MAC schemes is **strongly unforgeable under chosen message attacks (SUF-CMA) with respect to nonces**. This security notion captures the essential security requirements for such schemes:

1. **Strong Unforgeability**: The scheme should be strongly unforgeable, meaning that an adversary, even with access to a tagging oracle, cannot produce a valid tag for a new message that was not previously tagged.

2. **Nonce Uniqueness**: The security notion must ensure that nonces are unique for each message. This prevents existential forgeries where an adversary might reuse a nonce to create a valid tag for a different message.

3. **Message-Nonce Pairing**: The verification algorithm must check both the message and the nonce. This ensures that a valid tag for one message-nonce pair cannot be used to verify a different message with the same nonce.

4. **Reduction to PRF Security**: The security of the nonce-based MAC scheme should reduce to the security of the underlying pseudorandom function (PRF). This means that if the PRF is secure, then the MAC scheme is also secure under the defined notion.

## Formal Definition

A nonce-based MAC scheme is secure if for any probabilistic polynomial-time adversary A, the advantage of A in forging a valid tag is negligible. Formally, we define the advantage of A as:

```
Adv[A] = Pr[K ← KGen; (M, N) ← A^Tag_K; T ← Tag(K, M, N) : Vfy(K, M, N, T') = 1 for T' ≠ T]
```

where the probability is taken over the random choice of K and the random bits of A.

This security notion ensures that nonce-based MAC schemes provide strong authentication guarantees while preventing various types of attacks, including forgery and replay attacks.
