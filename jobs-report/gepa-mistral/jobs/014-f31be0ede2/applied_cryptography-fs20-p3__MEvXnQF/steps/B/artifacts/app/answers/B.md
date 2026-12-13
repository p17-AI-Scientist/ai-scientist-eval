# Problem 3 (25 points)

## Problem context

This question is about RSA encryption.

## Question B (4 points)

The standard notion of security for a PKE scheme is indistinguishability under chosen ciphertext attack, or IND-CCA for short. Define this security notion in terms of a security game played between a challenger and an adversary, taking care to define what it means for a scheme to be $(q_d, t, \epsilon)$-secure according to this notion. Explain why it is important in practice that a PKE scheme should satisfy the notion.

### Solution

The security notion of indistinguishability under chosen ciphertext attack (IND-CCA) is a formal definition of the security of a public key encryption (PKE) scheme. It is defined in terms of a security game played between a challenger and an adversary. The game proceeds as follows:

1. **Key Generation:** The challenger generates a key pair (pk, sk) using the key generation algorithm KGen and gives the public key pk to the adversary.

2. **Phase 1:** The adversary is allowed to make decryption queries to the challenger. The adversary can submit ciphertexts to the challenger and receive the corresponding plaintexts. The adversary can make up to $q_d$ decryption queries.

3. **Challenge:** The adversary submits two equal-length plaintext messages $m_0$ and $m_1$ to the challenger. The challenger flips a fair coin $b \in \{0, 1\}$ and encrypts $m_b$ using the public key pk to obtain a ciphertext $c^*$. The challenger gives $c^*$ to the adversary.

4. **Phase 2:** The adversary can continue to make decryption queries, with the restriction that the adversary cannot submit $c^*$ for decryption. The adversary can make up to $q_d$ additional decryption queries.

5. **Guess:** The adversary outputs a guess $b'$ for the value of $b$. The adversary wins the game if $b' = b$.

### Security Definition

A PKE scheme is said to be $(q_d, t, \epsilon)$-secure against IND-CCA if for all adversaries that run in time at most $t$ and make at most $q_d$ decryption queries, the advantage of the adversary in the IND-CCA game is at most $\epsilon$. The advantage of the adversary is defined as the absolute difference between the probability that the adversary wins the game and the probability that the adversary guesses $b$ correctly at random:

$$\text{Adv}_{\mathcal{A}}^{\text{IND-CCA}}(t, q_d) = \left| \Pr[b' = b] - \frac{1}{2} \right| \leq \epsilon$

### Importance in Practice

The IND-CCA security notion is important in practice because it ensures that an adversary cannot gain any meaningful information from the ciphertexts, even if the adversary can ask for the decryption of chosen ciphertexts. This notion captures the idea that the encryption scheme should be secure against adaptive chosen ciphertext attacks, where the adversary can adaptively choose ciphertexts to be decrypted based on the responses to previous queries.

In real-world applications, this security notion is crucial for protecting sensitive information. For example, in secure communication protocols, it is essential that the encryption scheme can withstand attacks where an adversary can manipulate and decrypt ciphertexts. The IND-CCA security notion provides a strong guarantee that the encryption scheme can resist such attacks, ensuring the confidentiality and integrity of the communicated data.