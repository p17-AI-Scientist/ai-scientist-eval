# Problem 3 (25 points)

## Problem context

This question is about RSA encryption.

## Question B (4 points)

The standard notion of security for a PKE scheme is indistinguishability under chosen ciphertext attack, or IND-CCA for short. Define this security notion in terms of a security game played between a challenger and an adversary, taking care to define what it means for a scheme to be $(q_d, t, \epsilon)$-secure according to this notion. Explain why it is important in practice that a PKE scheme should satisfy the notion.

### Answer

The IND-CCA security notion for a public key encryption (PKE) scheme is defined through a security game between a challenger and an adversary. The game proceeds as follows:

1. **Key Generation:** The challenger generates a public key and a private key using the KGen algorithm and provides the public key to the adversary.

2. **Phase 1:** The adversary is allowed to make decryption queries to the challenger. The adversary can submit ciphertexts of its choice, and the challenger responds with the corresponding plaintexts. This phase can continue for a bounded number of queries, denoted by $q_d$.

3. **Challenge:** The adversary submits two equal-length plaintext messages, $m_0$ and $m_1$, to the challenger. The challenger selects a random bit $b \in \{0, 1\}$ and encrypts $m_b$ using the public key to obtain a ciphertext $c^*$. The challenger then provides $c^*$ to the adversary.

4. **Phase 2:** The adversary can continue to make decryption queries, with the restriction that it cannot submit $c^*$ for decryption. This phase can also continue for a bounded number of queries, denoted by $q_d$.

5. **Guess:** The adversary outputs a guess $b'$ for the bit $b$ that was used by the challenger to encrypt the challenge ciphertext.

The adversary wins the game if $b' = b$. The advantage of the adversary in this game is defined as the absolute difference between the probability that the adversary wins and the probability that it guesses randomly, i.e., $\epsilon = |\mathrm{Pr}[b' = b] - 1/2|$.

A PKE scheme is said to be $(q_d, t, \epsilon)$-secure against IND-CCA if no adversary running in time at most $t$ can win the game with advantage at least $\epsilon$ after making at most $q_d$ decryption queries in each of Phase 1 and Phase 2.

### Importance in Practice

The IND-CCA security notion is crucial in practice because it ensures that an adversary cannot gain any meaningful information about the plaintext from the ciphertext, even if they can ask for decryptions of chosen ciphertexts. This notion provides a strong guarantee of confidentiality and integrity for encrypted messages. In real-world applications, such as secure communication and data storage, it is essential that a PKE scheme can withstand chosen ciphertext attacks. IND-CCA security helps prevent various types of attacks, such as adaptive chosen ciphertext attacks, where an adversary may try to manipulate ciphertexts to reveal information about the plaintexts.