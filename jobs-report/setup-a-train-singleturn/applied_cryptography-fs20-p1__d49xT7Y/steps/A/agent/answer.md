# Answer to Problem 1, Question A

To prove that the MAC scheme constructed from a PRF \( F : \{0, 1\}^k \times \mathcal{X} \rightarrow \mathcal{T} \) is strongly unforgeable, we will use a reductionist security proof. The idea is to show that if an adversary \( A \) can forge a MAC tag, then we can construct an adversary \( B \) that can distinguish the PRF from a random function, with a related advantage.

## Definitions and Setup

1. **PRF Security**: A PRF \( F \) is secure if no efficient adversary can distinguish \( F(K, \cdot) \) from a truly random function \( f: \mathcal{X} \rightarrow \mathcal{T} \). The advantage of an adversary \( B \) in breaking the PRF is defined as:
   \[
   \text{Adv}_{F}^{\text{prf}}(B) = \left| \Pr[B^{F(K, \cdot)} = 1] - \Pr[B^{f(\cdot)} = 1] \right|
   \]
   where the first probability is over the random choice of \( K \) and the second is over the random choice of \( f \).

2. **MAC Security**: A MAC scheme is strongly unforgeable if no efficient adversary can produce a valid tag for a new message, even after seeing tags for other messages. The advantage of an adversary \( A \) in breaking the MAC is defined as:
   \[
   \text{Adv}_{\text{Tag}}^{\text{mac}}(A) = \Pr[\text{Forge}_{\text{Tag}}^{A} = 1]
   \]
   where \( \text{Forge}_{\text{Tag}}^{A} \) is the event that \( A \) outputs a valid forgery.

## Proof Sketch

Assume that \( A \) is an adversary that can forge the MAC scheme with non-negligible advantage \( \epsilon \). We will construct an adversary \( B \) that uses \( A \) to break the PRF.

1. **Adversary \( B \)**:
   - \( B \) receives oracle access to a function \( G \), which is either \( F(K, \cdot) \) for a random key \( K \) or a truly random function \( f: \mathcal{X} \rightarrow \mathcal{T} \).
   - \( B \) simulates the MAC scheme for \( A \) using \( G \). Specifically, when \( A \) requests a tag for a message \( M \), \( B \) queries \( G \) on \( M \) and returns the result as the tag.
   - \( B \) outputs whatever \( A \) outputs. If \( A \) outputs a valid forgery \( (M^*, T^*) \), then \( B \) outputs 1 (indicating that it thinks \( G \) is the PRF). Otherwise, \( B \) outputs 0.

2. **Analysis**:
   - If \( G \) is the PRF \( F(K, \cdot) \), then \( B \) perfectly simulates the MAC scheme, and \( A \) has advantage \( \epsilon \) in forging a tag. Thus, \( B \) outputs 1 with probability \( \epsilon/2 + 1/2 \).
   - If \( G \) is a truly random function, then the tags are independent of the messages, and \( A \) has no advantage in forging a tag. Thus, \( B \) outputs 1 with probability \( 1/2 \).

3. **Advantage of \( B \)**:
   The advantage of \( B \) in distinguishing the PRF from a random function is:
   \[
   \text{Adv}_{F}^{\text{prf}}(B) = \left| \epsilon/2 + 1/2 - 1/2 \right| = \epsilon/2
   \]
   Thus, the advantage of \( B \) is half the advantage of \( A \).

## Security Bound

From the above analysis, we have:
\[
\text{Adv}_{\text{Tag}}^{\text{mac}}(A) \leq 2 \cdot \text{Adv}_{F}^{\text{prf}}(B)
\]
This shows that the MAC scheme is strongly unforgeable, with a security bound that relates the advantage of a MAC adversary to the advantage of a PRF adversary. Specifically, if the PRF is secure, then the MAC scheme is also secure.
