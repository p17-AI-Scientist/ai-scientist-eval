# Problem 1, Question A: Sketch Proof of Strong Unforgeability for PRF-based MAC

## Definitions

1. **Pseudorandom Function (PRF):**
   - A PRF $F$ looks random to any efficient adversary. Formally, no efficient adversary can distinguish $F$ from a truly random function with non-negligible advantage.

2. **Strongly Unforgeable MAC:**
   - A MAC is strongly unforgeable if an adversary, given access to the tagging oracle, cannot produce a valid tag for any message not previously tagged.

## Proof Sketch

We aim to prove that the MAC scheme constructed from a PRF $F$ is strongly unforgeable. The MAC scheme is defined as:
$$\text{Tag}(K, M) = F(K, M)$$  

### Steps

1. **Assume an Adversary $A$ for the MAC:**
   - Suppose there exists an adversary $A$ that can forge a MAC tag with probability $\epsilon$.

2. **Construct an Adversary $B$ for the PRF:**
   - Adversary $B$ uses $A$ as a subroutine to distinguish the PRF from a random function.
   - $B$ is given oracle access to a function $G$ which is either the PRF $F$ or a truly random function.

3. **Simulate the MAC Tagging Oracle for $A$:**
   - $B$ simulates the tagging oracle for $A$ using $G$. For any message $M$ queried by $A$, $B$ responds with $G(K, M)$.

4. **Analyze $A$'s Forgery:**
   - If $G$ is the PRF $F$, then $B$ perfectly simulates the tagging oracle, and $A$ forges a tag with probability $\epsilon$.
   - If $G$ is a truly random function, the tags are random and independent, making it unlikely for $A$ to forge a tag. The probability of forgery in this case is negligible.

5. **Distinguish $G$ from a Random Function:**
   - $B$ can use $A$'s forgery to distinguish $G$ from a random function. If $A$ forges a tag, $B$ concludes that $G$ is the PRF $F$; otherwise, $G$ is a random function.

6. **Security Bound:**
   - The advantage of $B$ in distinguishing $G$ from a random function is related to the advantage of $A$ in forging a MAC tag.
   - Specifically, if $A$ has advantage $\epsilon$ in forging a MAC tag, then $B$ has advantage roughly $\epsilon$ in distinguishing $G$ from a random function.

### Formal Security Bound

Let $\text{Adv}_{F}^{\text{prf}}(B)$ denote the advantage of adversary $B$ in distinguishing $F$ from a random function. Let $\text{Adv}_{\text{Tag}}^{\text{suff}}(A)$ denote the advantage of adversary $A$ in forging a MAC tag.

The security bound can be stated as:
$$\text{Adv}_{F}^{\text{prf}}(B) \leq \text{Adv}_{\text{Tag}}^{\text{suff}}(A)$$  

This means that the advantage of $B$ in breaking the PRF security is at most the advantage of $A$ in breaking the MAC security.

## Conclusion

By reducing the problem of forging a MAC tag to the problem of distinguishing a PRF from a random function, we have shown that the MAC scheme derived from a PRF is strongly unforgeable. The security of the MAC scheme is directly related to the security of the underlying PRF.
