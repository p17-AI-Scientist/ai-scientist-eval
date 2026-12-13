# Solution to Problem 1A: Strong Unforgeability of PRF-based MAC

We aim to prove that the MAC scheme constructed from a PRF $F : \{0, 1\}^k \times \mathcal{X} \rightarrow \mathcal{T}$ is strongly unforgeable. The Tag algorithm is defined as $\\text{Tag}(K, M) = F(K, M)$, where $K \in \{0, 1\}^k$ is the key and $M \in \mathcal{X}$ is the message.

## Definitions and Setup

1. **PRF Advantage**: For a PRF $F$ and an adversary $B$, the PRF advantage is defined as:
   $$\\n    \\text{Adv}_{F,B}^{prf} = \\left| P[F \leftarrow \mathcal{F}_{k,t} : B^F() = 1] - P[F \leftarrow \mathcal{R}_{k,t} : B^F() = 1] \\right|,\
    \\n    where $\\mathcal{F}_{k,t}$ is the set of all functions from $\\mathcal{X}$ to $\\mathcal{T}$, and $\\mathcal{R}_{k,t}$ is the set of all random functions from $\\mathcal{X}$ to $\\mathcal{T}$.

2. **MAC Advantage**: For a MAC scheme and an adversary $A$, the MAC advantage is defined as the probability that $A$ can produce a valid forgery after seeing $q$ valid message-tag pairs:
   $$\\n    \\text{Adv}_{\\text{Tag},A}^{mac} = P[K \leftarrow \{0, 1\}^k : A^{F(K, \cdot)}(1^t) = 1].

## Proof Sketch

We will show that if there exists an adversary $A$ that can forge the MAC scheme with non-negligible probability, then there exists a related adversary $B$ that can distinguish the PRF from a random function with a related non-negligible advantage.

Consider an adversary $A$ that makes at most $q$ tagging queries. We construct an adversary $B$ that uses $A$ as a subroutine to distinguish $F$ from a random function.

### Construction of Adversary $B$

1. $B$ receives oracle access to a function $F : \{0, 1\}^k \times \mathcal{X} \rightarrow \mathcal{T}$.
2. $B$ samples a random key $K \in \{0, 1\}^k$ and gives it to $A$.
3. When $A$ makes a tagging query on message $M_i$, $B$ queries its oracle on $(K, M_i)$ and forwards the result to $A$.
4. $A$ outputs a forgery $(M^*, T^*)$.
5. $B$ checks if $T^* = F(K, M^*)$ and outputs 1 if and only if $T^* \neq F(K, M_i)$ for all $i = 1, \\dots, q$.

### Analysis

- If $F$ is a truly random function, then the tags $T_i = F(K, M_i)$ are uniformly random and independent. The probability that $A$ outputs a valid forgery is at most $1/|\mathcal{T}|$.
- If $F$ is the PRF, then the tags $T_i = F(K, M_i)$ are pseudorandom. The probability that $A$ outputs a valid forgery is at least $\\text{Adv}_{\\text{Tag},A}^{mac}$.

The advantage of $B$ in distinguishing $F$ from a random function is:

$$\\n    \\text{Adv}_{F,B}^{prf} \\geq \\left| P[F \leftarrow \mathcal{F}_{k,t} : A^{F(K, \cdot)}(1^t) = 1] - \\frac{1}{|\mathcal{T}|} \\right| \\geq \\text{Adv}_{\\text{Tag},A}^{mac} - \\frac{1}{|\mathcal{T}|}.

## Conclusion

We have shown that the advantage of the MAC adversary $A$ is related to the advantage of the PRF adversary $B$. Specifically, if $A$ has a non-negligible advantage in forging the MAC, then $B$ has a related non-negligible advantage in distinguishing the PRF from a random function. This proves that the MAC scheme constructed from the PRF is strongly unforgeable, with a concrete security bound on the advantage of the MAC adversary in terms of the PRF advantage of the related adversary $B$.

The security bound is given by:

$$\\n    \\text{Adv}_{\\text{Tag},A}^{mac} \\leq \\text{Adv}_{F,B}^{prf} + \\frac{1}{|\mathcal{T}|}.

This completes the proof.