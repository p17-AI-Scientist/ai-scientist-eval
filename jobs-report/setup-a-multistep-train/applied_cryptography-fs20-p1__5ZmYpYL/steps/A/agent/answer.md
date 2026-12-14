# Answer to Problem 1, Question A

To prove that the MAC scheme constructed from a PRF \( F : \{0, 1\}^k \times \mathcal{X} \rightarrow \mathcal{T} \) is strongly unforgeable, we will use a reductionist security proof. The idea is to show that if an adversary \( A \) can forge a MAC tag, then we can construct an adversary \( B \) that can distinguish the PRF from a random function, with a related advantage.

## Definitions and Setup

1. **PRF Advantage**: The advantage of a PRF adversary \( B \) is defined as:
   \[
   \text{Adv}_{F}^{\text{prf}}(B) = \left| \Pr[B^{F(K, \cdot)} = 1] - \Pr[B^{\rho(\cdot)} = 1] \right|,
   \]
   where \( K \) is a uniformly random key, and \( \rho \) is a truly random function.

2. **MAC Forgery Advantage**: The advantage of a MAC adversary \( A \) is defined as the probability that \( A \) outputs a valid forgery \((M, T)\) after seeing \( q \) MAC tags:
   \[
   \text{Adv}_{\text{Tag}}^{\text{mac}}(A) = \Pr\left[ K \xleftarrow{\$} \{0, 1\}^k; (M, T) \xleftarrow{A^{\text{Tag}(K, \cdot)}}: T = F(K, M) \land M \notin \mathcal{Q} \right],
   \]
   where \( \mathcal{Q} \) is the set of queries made by \( A \).

## Proof Sketch

We will show that if \( A \) can forge a MAC tag with non-negligible probability, then \( B \) can distinguish the PRF from a random function with a related advantage.

1. **Adversary \( B \)**:
   - \( B \) receives oracle access to a function \( \phi \) which is either \( F(K, \cdot) \) for a random key \( K \) or a truly random function \( \rho \).
   - \( B \) runs \( A \) and simulates the Tag oracle using \( \phi \).
   - When \( A \) outputs a forgery \((M, T)\), \( B \) checks if \( T = \phi(M) \) and if \( M \) was not queried before. If so, \( B \) outputs 1 (indicating it thinks \( \phi \) is the PRF); otherwise, it outputs 0.

2. **Case Analysis**:
   - **Case 1**: \( \phi = F(K, \cdot) \). In this case, \( A \)'s forgery advantage is \( \text{Adv}_{\text{Tag}}^{\text{mac}}(A) \).
   - **Case 2**: \( \phi = \rho \). In this case, \( A \) has no advantage in forging a tag since \( \rho \) is a truly random function. The probability of forging a tag is at most \( \frac{1}{|\mathcal{T}|} \), where \( |\mathcal{T}| \) is the size of the tag space.

3. **Advantage Relation**:
   - The advantage of \( B \) is related to the advantage of \( A \) as follows:
     \[
     \text{Adv}_{F}^{\text{prf}}(B) \geq \text{Adv}_{\text{Tag}}^{\text{mac}}(A) - \frac{q}{|\mathcal{T}|},
     \]
     where \( q \) is the number of queries made by \( A \).

## Conclusion

The resulting MAC scheme is strongly unforgeable because the probability of forging a MAC tag is bounded by the PRF advantage plus a negligible term. Specifically, the security bound is:
\[
\text{Adv}_{\text{Tag}}^{\text{mac}}(A) \leq \text{Adv}_{F}^{\text{prf}}(B) + \frac{q}{|\mathcal{T}|}.
\]

This shows that if the PRF is secure, then the MAC scheme is also secure.
