### Problem 3: RSA Encryption

#### Question C: Deterministic Encryption and IND-CCA Security

A public key encryption (PKE) scheme in which the encryption algorithm (Enc) is deterministic cannot be secure under the indistinguishability under chosen ciphertext attack (IND-CCA) notion. Below is a detailed explanation of why this is the case:

#### Deterministic Encryption

A deterministic encryption scheme is one in which the encryption of a plaintext message always yields the same ciphertext. In other words, for a given plaintext message $m$ and public key $pk$, the encryption algorithm Enc always outputs the same ciphertext $c$:

$$\text{Enc}(pk, m) = c$$

#### IND-CCA Security

IND-CCA security is a strong notion of security for PKE schemes. It requires that an adversary cannot distinguish the encryptions of two plaintext messages of its choice, even if the adversary is allowed to make decryption queries on other ciphertexts. This notion ensures that the encryption scheme is secure against powerful adversaries who can adaptively choose ciphertexts to be decrypted.

#### Why Deterministic Encryption Cannot Be IND-CCA Secure

To see why a deterministic PKE scheme cannot be IND-CCA secure, consider the following attack by an adversary $\mathcal{A}$:

1. **Setup**: The challenger generates a public key $pk$ and a private key $sk$ and gives the public key to the adversary.

2. **Phase 1**: The adversary makes decryption queries on various ciphertexts of its choice, but it does not submit the challenge ciphertext.

3. **Challenge**: The adversary submits two equal-length plaintext messages $m_0$ and $m_1$ to the challenger. The challenger flips a fair coin $b \in \{0, 1\}$ and encrypts $m_b$ using the public key $pk$ to obtain the challenge ciphertext $c^*$. The challenger gives $c^*$ to the adversary.

4. **Phase 2**: The adversary makes more decryption queries, again not submitting the challenge ciphertext.

5. **Guess**: The adversary outputs a guess $b'$ for the value of $b$. The adversary wins the game if $b' = b$.

#### The Attack

The adversary $\mathcal{A}$ can win the IND-CCA game with probability 1 as follows:

1. The adversary submits two equal-length plaintext messages $m_0$ and $m_1$ to the challenger.

2. The challenger encrypts $m_b$ using the public key $pk$ to obtain the challenge ciphertext $c^*$ and gives $c^*$ to the adversary.

3. The adversary submits $c^*$ as a decryption query to the challenger. Since the encryption scheme is deterministic, the challenger must return $m_b$ as the decryption of $c^*$.

4. The adversary outputs $b'$ equal to the decryption of $c^*$. Since the decryption of $c^*$ is $m_b$, the adversary's guess $b'$ is always correct.

#### Conclusion

The above attack shows that an adversary can always win the IND-CCA game when the encryption scheme is deterministic. Therefore, a PKE scheme in which Enc is deterministic cannot be IND-CCA secure. This highlights the importance of using probabilistic encryption schemes, such as those based on the RSA-OAEP or RSA-PKCS#1 v1.5 padding schemes, to achieve IND-CCA security.