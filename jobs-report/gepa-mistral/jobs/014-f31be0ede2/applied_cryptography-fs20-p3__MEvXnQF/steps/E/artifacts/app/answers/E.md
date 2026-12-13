# Problem 3 (25 points)

## Problem context

The textbook RSA encryption scheme has ciphertexts $C$ in which $C = M^e \bmod N$. Here $M$ is a message interpreted as a number between 0 and $N-1$, $(N, e)$ is the public encryption key, $d$ is the private decryption key, and $N = pq$ is a product of two primes $p$ and $q$.

## Question E (10 points)

A developer proposes to use the textbook RSA-based encryption scheme in a protocol to transport a 256-bit session key $K$ from a client to a remote server over a network. The developer knows he should avoid small $e$ and also use a hash function to break up algebraic relationships. So he proceeds as follows. The client selects $R$ uniformly at random from \{0, 1\}^{1024}, interprets $R$ as a 1024-bit integer, and then computes an RSA ciphertext $C$ via $C = R^e \bmod N$. Here $N$ is a 3072-bit RSA modulus and $e = 2^{16} + 1$. Ciphertext $C$ is then sent to the server over the network. The server uses textbook RSA decryption on $C$ to recover an integer $R'$, truncates $R'$ to its least significant 1024 bits, and sets the key $K$ to the 256-bit value SHA-256($R'$). The server then uses $K$ in an Authenticated Encryption (AE) scheme to encrypt a fixed message that is sent back to the client; this message is intended to confirm that the server has successfully obtained the session key. The key $K$ is also used to protect subsequent exchanges of data between the client and server.

The developer claims that his scheme is secure because it encrypts random values, hashes them to make the session keys using a collision-resistant hash function, avoids small $e$, and uses a large modulus.

Disprove this claim by describing a practical attack that recovers $K$ for any session. Your answer should include a discussion of the practicality and an analysis of the efficiency of your attack. (Hint: let $C^*$ denote the RSA ciphertext in a target session and consider the server's behaviour when receiving ciphertexts of the form $2^{et}C^* \bmod N$ for suitable values of $t$.)

### Solution

The proposed scheme is vulnerable to a practical attack that recovers the session key $K$. Here is a detailed description of the attack, its practicality, and its efficiency:

1. **Attack Description:**
   - The attacker intercepts the RSA ciphertext $C^*$ sent from the client to the server.
   - The attacker then constructs a new ciphertext $C_t = 2^{et}C^* \bmod N$ for a suitable value of $t$. This is done by multiplying $C^*$ by $2^{et}$ modulo $N$.
   - The attacker sends $C_t$ to the server instead of the original ciphertext $C^*$.
   - The server decrypts $C_t$ using textbook RSA decryption to obtain $R_t = (C_t)^d \bmod N$. Since $C_t = 2^{et}C^* \bmod N$, we have $R_t = 2^{e t d} R^* \bmod N$, where $R^*$ is the original plaintext corresponding to $C^*$.
   - The server truncates $R_t$ to its least significant 1024 bits and computes $K_t = \text{SHA-256}(R_t)$. The server then uses $K_t$ in an Authenticated Encryption (AE) scheme to encrypt a fixed message and sends it back to the client.
   - The attacker observes the encrypted message sent by the server. Since the attacker knows the fixed message and the encryption scheme, they can deduce the key $K_t$ used by the server.
   - The attacker repeats this process for different values of $t$ until they recover the original session key $K$.

2. **Practicality of the Attack:**
   - The attack is practical because it leverages the mathematical properties of the RSA scheme and the server's behavior. The attacker does not need to factorise the RSA modulus $N$ or invert the RSA function directly.
   - The attack relies on the server's use of textbook RSA decryption, which is vulnerable to such manipulations. The attacker can efficiently compute the new ciphertexts $C_t$ and observe the server's responses.
   - The attack is feasible with current computational resources and does not require advanced cryptographic techniques.

3. **Efficiency of the Attack:**
   - The efficiency of the attack depends on the number of iterations required to recover the original session key $K$. The attacker needs to find a suitable value of $t$ such that $K_t = K$.
   - The efficiency can be improved by choosing values of $t$ that maximise the likelihood of recovering $K$. For example, the attacker can choose $t$ such that $2^{et} \bmod \phi(N)$ is a small integer, where $\phi(N)$ is Euler's totient function.
   - The attack can be further optimised by using parallel computations to test multiple values of $t$ simultaneously. This reduces the time required to recover the session key.

### Conclusion

The proposed scheme is not secure as claimed. The attack described above demonstrates that an adversary can recover the session key $K$ by manipulating the ciphertext and observing the server's responses. The attack is practical and efficient, making the scheme vulnerable to real-world attacks. Therefore, the developer's claim that the scheme is secure is disproven.