### Question E (10 points)

A developer proposes to use the textbook RSA-based encryption scheme in a protocol to transport a 256-bit session key $K$ from a client to a remote server over a network. The developer knows he should avoid small $e$ and also use a hash function to break up algebraic relationships. So he proceeds as follows. The client selects $R$ uniformly at random from $\{0, 1\}^{1024}$, interprets $R$ as a 1024-bit integer, and then computes an RSA ciphertext $C$ via $C = R^e \bmod N$. Here $N$ is a 3072-bit RSA modulus and $e = 2^{16} + 1$. Ciphertext $C$ is then sent to the server over the network. The server uses textbook RSA decryption on $C$ to recover an integer $R'$, truncates $R'$ to its least significant 1024 bits, and sets the key $K$ to the 256-bit value SHA-256($R'$). The server then uses $K$ in an Authenticated Encryption (AE) scheme to encrypt a fixed message that is sent back to the client; this message is intended to confirm that the server has successfully obtained the session key. The key $K$ is also used to protect subsequent exchanges of data between the client and server.

The developer claims that his scheme is secure because it encrypts random values, hashes them to make the session keys using a collision-resistant hash function, avoids small $e$, and uses a large modulus.

Disprove this claim by describing a practical attack that recovers $K$ for any session. Your answer should include a discussion of the practicality and an analysis of the efficiency of your attack. (Hint: let $C^*$ denote the RSA ciphertext in a target session and consider the server's behaviour when receiving ciphertexts of the form $2^{et}C^* \bmod N$ for suitable values of $t$.)

### Answer

The proposed scheme is vulnerable to a practical attack that recovers the session key $K$. Here is a detailed description of the attack:

1. **Target Ciphertext**:
   - Let $C^*$ be the RSA ciphertext in the target session, i.e., $C^* = R^e \bmod N$, where $R$ is the random value selected by the client.

2. **Modified Ciphertexts**:
   - Consider the server's behaviour when receiving ciphertexts of the form $2^{et}C^* \bmod N$ for suitable values of $t$. Specifically, the attacker can compute a series of modified ciphertexts $C_t = 2^{et}C^* \bmod N$ for $t = 0, 1, 2, \ldots$.

3. **Decryption and Truncation**:
   - The server decrypts each modified ciphertext $C_t$ using textbook RSA decryption to recover an integer $R'_t$, i.e., $R'_t = (C_t)^d \bmod N = (2^{et}R^e)^d \bmod N = 2^{et}R \bmod N$.
   - The server then truncates $R'_t$ to its least significant 1024 bits and sets the key $K_t$ to the 256-bit value SHA-256($R'_t$).

4. **Authenticated Encryption**:
   - The server uses $K_t$ in an Authenticated Encryption (AE) scheme to encrypt a fixed message and sends it back to the client. This message is intended to confirm that the server has successfully obtained the session key.

5. **Key Recovery**:
   - The attacker can observe the encrypted messages sent back by the server for each modified ciphertext $C_t$. Since the server uses the same fixed message for confirmation, the attacker can compare the encrypted messages to identify the correct session key $K$.
   - Specifically, the attacker can compute the SHA-256 hash of the truncated $R'_t$ for each $t$ and check which hash matches the session key $K$ used in the authenticated encryption.

6. **Practicality and Efficiency**:
   - The attack is practical because it involves computing a series of modified ciphertexts and observing the server's response. The computational effort required is feasible, especially given the large modulus $N$ and the relatively small number of possible values for $t$.
   - The efficiency of the attack depends on the number of modified ciphertexts the attacker needs to send and the server's response time. However, since the attack leverages the algebraic structure of the RSA scheme and the server's behaviour, it can be performed efficiently.

In summary, the proposed scheme is not secure because it is vulnerable to a practical attack that recovers the session key $K$. The attack exploits the algebraic relationships in the RSA scheme and the server's behaviour when receiving modified ciphertexts. The practicality and efficiency of the attack make it a significant threat to the security of the proposed scheme.