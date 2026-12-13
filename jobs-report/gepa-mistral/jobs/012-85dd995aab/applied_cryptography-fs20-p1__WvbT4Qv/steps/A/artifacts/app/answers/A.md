# Problem 1, Question A: Sketch Proof of Strong Unforgeability for PRF-based MAC

## Construction of the MAC Scheme

Given a Pseudo-Random Function (PRF) $F : \{0, 1\}^k \times \mathcal{X} \rightarrow \mathcal{T}$, we define the Tag algorithm as follows:
$$\text{Tag}(K, M) = F(K, M)$$\nwhere $K$ is the key and $M$ is the message.

## Sketch Proof of Strong Unforgeability

To prove that the resulting MAC scheme is strongly unforgeable, we need to show that an adversary cannot forge a valid tag for a new message with non-negligible probability.

### Assumptions and Definitions

1. **PRF Security:** The PRF $F$ is secure, meaning that an adversary cannot distinguish $F$ from a truly random function with non-negligible probability.
2. **Adversary Model:** We consider an adversary $A$ that has access to the tagging oracle but not the verification oracle. The adversary's goal is to produce a valid tag for a new message.

### Reduction to PRF Security

We reduce the security of the MAC scheme to the security of the PRF. Specifically, we construct an adversary $B$ that uses $A$ to break the PRF security.

1. **PRF Advantage:** Let $\\text{Adv}_{F, B}^{\\text{prf}}$ denote the advantage of adversary $B$ in distinguishing $F$ from a random function. This advantage is defined as:
$$\\text{Adv}_{F, B}^{\\text{prf}} = |\\Pr[B^{F(K, \\cdot)}=1] - \\Pr[B^{R(\\cdot)}=1] |$$
where $K$ is a random key, $F(K, \\cdot)$ is the PRF, and $R(\\cdot)$ is a truly random function.

2. **MAC Advantage:** Let $\\text{Adv}_{\\text{Tag}, A}^{\\text{mac}}$ denote the advantage of adversary $A$ in forging a valid tag. This advantage is defined as the probability that $A$ outputs a valid tag for a new message.

3. **Reduction:** Adversary $B$ simulates the tagging oracle for $A$ using its own PRF or random function oracle.
   - If $B$ is given access to $F(K, \\cdot)$, it uses this to respond to $A$'s tagging queries.
   - If $B$ is given access to $R(\\cdot)$, it uses this to respond to $A$'s tagging queries.

4. **Advantage Bound:** The advantage of $A$ in forging a valid tag is bounded by the advantage of $B$ in distinguishing $F$ from a random function. Specifically, we have:
$$\\text{Adv}_{\\text{Tag}, A}^{\\text{mac}} \\leq \\text{Adv}_{F, B}^{\\text{prf}}$$  

### Conclusion

The resulting MAC scheme is strongly unforgeable because the advantage of an adversary in forging a valid tag is bounded by the advantage of a related adversary in distinguishing the PRF from a random function. This concrete security bound ensures that the MAC scheme inherits the security properties of the underlying PRF.
