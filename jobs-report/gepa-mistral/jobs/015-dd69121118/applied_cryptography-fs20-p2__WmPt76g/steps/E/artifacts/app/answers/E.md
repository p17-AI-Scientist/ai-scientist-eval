# Problem 2, Question E

## Example of EtM Construction Failure

Consider the following example involving CBC-mode encryption and CBC-MAC that shows the EtM construction can fail to provide AE security if the same key is used in both the symmetric encryption and MAC scheme components.

### Message Space

The message space supported by this EtM example is the set of all messages of length 16 bytes (128 bits).

### EtM Construction

The EtM construction in this example uses the same key $K$ for both the symmetric encryption scheme and the MAC scheme. The symmetric encryption scheme is CBC-mode encryption with a block size of 16 bytes, and the MAC scheme is CBC-MAC with the same block size.

### Attacks and Adversarial Advantages

#### Confidentiality Attack

An adversary can exploit the fact that the same key is used for both encryption and MAC to launch a confidentiality attack. The adversary can choose two plaintexts $m_0$ and $m_1$ of length 16 bytes and send them to the encryption oracle. The encryption oracle will return the ciphertexts $c_0$ and $c_1$ along with the corresponding tags $t_0$ and $t_1$.

The adversary can then flip a fair coin $b$ and compute the ciphertext $c$ as the encryption of $m_b$. The adversary can then compute the tag $t$ as the MAC of $c$ using the same key $K$. The adversary can then send $(c, t)$ to the decryption oracle. If $b' = b$, the adversary wins the game.

The adversary's advantage in this game is:

$$ \text{Adv}_{\mathcal{E}, \mathcal{A}}^{\text{ind-cpa}} = | \Pr[b' = b] - \frac{1}{2} | $$

Since the adversary can always win the game, the advantage $\text{Adv}_{\mathcal{E}, \mathcal{A}}^{\text{ind-cpa}}$ is 1. This shows that the EtM construction fails to achieve confidentiality when the same key is used for both encryption and MAC.

#### Integrity Attack

An adversary can also exploit the fact that the same key is used for both encryption and MAC to launch an integrity attack. The adversary can choose a plaintext $m$ of length 16 bytes and send it to the encryption oracle. The encryption oracle will return the ciphertext $c$ along with the corresponding tag $t$.

The adversary can then flip a fair coin $b$ and compute the ciphertext $c'$ as the encryption of $m$ using the same key $K$. The adversary can then compute the tag $t'$ as the MAC of $c'$ using the same key $K$. The adversary can then send $(c', t')$ to the decryption oracle. If $b' = b$, the adversary wins the game.

The adversary's advantage in this game is:

$$ \text{Adv}_{\mathcal{E}, \mathcal{A}}^{\text{int-ctxt}} = \Pr[\text{adversary wins}] $$

Since the adversary can always win the game, the advantage $\text{Adv}_{\mathcal{E}, \mathcal{A}}^{\text{int-ctxt}}$ is 1. This shows that the EtM construction fails to achieve integrity when the same key is used for both encryption and MAC.

### Conclusion

The EtM construction can fail to provide AE security if the same key is used in both the symmetric encryption and MAC scheme components. This is demonstrated by the example involving CBC-mode encryption and CBC-MAC, where an adversary can launch confidentiality and integrity attacks with advantage 1.