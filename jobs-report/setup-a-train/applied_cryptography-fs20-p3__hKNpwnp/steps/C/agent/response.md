

## Problem 3, Question C

A Public Key Encryption (PKE) scheme where the encryption algorithm $\text{Enc}$ is deterministic cannot be IND-CCA secure because it fails to hide the relationship between the plaintext and the ciphertext, allowing an adversary to easily distinguish between messages in the security game.

### The Attack

In the IND-CCA security game, the adversary $\mathcal{A}$ is given access to the public key $pk$, which allows them to encrypt any message locally. The attack proceeds as follows:

1.  **Query Phase 1:** The adversary $\mathcal{A}$ may interact with the decryption oracle, though this is not strictly necessary for the attack.
2.  **Challenge Setup:** The adversary $\mathcal{A}$ selects two distinct messages of their choice, $m_0$ and $m_1$, and submits them to the challenger.
3.  **Local Encryption:** Using the public key $pk$, the adversary computes the encryption of one of the messages, say $m_1$, locally:
    $$c_{guess} \leftarrow \text{Enc}_{pk}(m_1)$$
    Because the scheme is deterministic, $\text{Enc}_{pk}(m_1)$ will always produce the exact same ciphertext for a given $pk$.
4.  **Challenge Receipt:** The challenger selects a random bit $b \xleftarrow{\$} \{0, 1\}$ and returns the challenge ciphertext $c^* = \text{Enc}_{pk}(m_b)$.
5.  **Verification and Guess:** The adversary compares the received ciphertext $c^*$ with their locally computed $c_{guess}$.
    *   If $c^* = c_{guess}$, the adversary knows that $m_b$ must be $m_1$, so they guess $b' = 1$.
    *   If $c^* \neq c_{guess}$, the adversary knows that $m_b$ must be $m_0$ (assuming the scheme is correct and maps distinct messages to distinct ciphertexts), so they guess $b' = 0$.

### Conclusion

Since the encryption is deterministic, the adversary can perfectly identify which message was encrypted. The adversary wins the game with probability $1$, resulting in an advantage of:
$$
\text{Adv}_{\Pi, \mathcal{A}}^{\text{ind-cca}}(\lambda) = \left| 1 - \frac{1}{2} \right| = \frac{1}{2}
$$
This is a non-negligible advantage. The restriction in the IND-CCA game that prevents querying the decryption oracle on the challenge ciphertext $c^*$ does not mitigate this attack, because the adversary relies on the public encryption algorithm rather than the secret decryption key. Therefore, deterministic PKE schemes are not IND-CCA secure.