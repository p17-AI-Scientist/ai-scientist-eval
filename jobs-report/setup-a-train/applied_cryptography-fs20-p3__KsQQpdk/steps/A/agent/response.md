

### Algorithms of a Public Key Encryption (PKE) Scheme

A Public Key Encryption (PKE) scheme $\Pi$ is defined by a triple of probabilistic polynomial-time algorithms $\Pi = (\text{KGen}, \text{Enc}, \text{Dec})$ that operate over a message space $\mathcal{M}$, a ciphertext space $\mathcal{C}$, and a key space $\mathcal{K}$. The function of each algorithm is as follows:

1. **Key Generation ($\text{KGen}$)**
   - **Input:** A security parameter $\lambda$ (usually denoted as $1^\lambda$).
   - **Output:** A public key $pk$ and a corresponding secret (private) key $sk$.
   - **Function:** This algorithm is executed by the intended recipient of messages. It generates a computationally hard-to-invert key pair. The public key $pk$ is meant to be publicly distributed, allowing anyone to encrypt messages for the recipient. The secret key $sk$ must be kept strictly confidential, as it is the only way to decrypt messages intended for the key's owner.

2. **Encryption ($\text{Enc}$)**
   - **Input:** The recipient's public key $pk$ and a plaintext message $m \in \mathcal{M}$.
   - **Output:** A ciphertext $c \in \mathcal{C}$.
   - **Function:** This algorithm is used by any sender who wishes to communicate securely with the key owner. It transforms the readable plaintext $m$ into an opaque ciphertext $c$. Modern encryption algorithms are typically randomized; therefore, encrypting the same message twice with the same public key yields different ciphertexts, which is essential for achieving semantic security.

3. **Decryption ($\text{Dec}$)**
   - **Input:** The recipient's secret key $sk$ and a ciphertext $c \in \mathcal{C}$.
   - **Output:** A plaintext message $m' \in \mathcal{M}$ (or a special failure symbol $\perp$ indicating an invalid ciphertext).
   - **Function:** This algorithm is used exclusively by the holder of the secret key to recover the original message from the ciphertext. It acts as the inverse of the encryption process, ensuring that only authorized parties with the correct private key can access the underlying data.

---

### Correctness of a PKE Scheme

The **correctness** of a PKE scheme guarantees that the encryption and decryption processes are inverses of one another. It ensures that if a message is legitimately encrypted using the public key and then decrypted using the corresponding secret key, the original message is recovered without error (or with at most a negligible probability of failure).

Formally, a PKE scheme $\Pi = (\text{KGen}, \text{Enc}, \text{Dec})$ is correct if, for every security parameter $\lambda$ and every message $m \in \mathcal{M}$, the probability of decryption failure is negligible. Let the internal randomness used by the algorithms be denoted by $r_{\text{KGen}}$ and $r_{\text{Enc}}$. The correctness condition is satisfied if:

$$
\Pr\left[ \text{Dec}_{sk}\left( \text{Enc}_{pk}(m) \right) = m \;\middle|\; (pk, sk) \leftarrow \text{KGen}(1^\lambda) \right] = 1 - \negl(\lambda)
$$

where $\negl(\lambda)$ is a negligible function in $\lambda$. 

Intuitively, correctness is a fundamental functional requirement of any cryptographic primitive. Without it, the scheme would be useless, as valid users would be unable to reliably retrieve the information they encrypted. While correctness focuses on the scheme working as intended for valid inputs, security definitions (like IND-CPA or IND-CCA) focus on ensuring that an adversary gains no meaningful information about the plaintext from the ciphertext.