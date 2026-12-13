# Problem 3 (25 points)

## Problem context

The textbook RSA encryption scheme has ciphertexts $C$ in which $C = M^e \\bmod N$. Here $M$ is a message interpreted as a number between 0 and $N-1$, $(N, e)$ is the public encryption key, $d$ is the private decryption key, and $N = pq$ is a product of two primes $p$ and $q$.

## Question E (10 points)

A developer proposes to use the textbook RSA-based encryption scheme in a protocol to transport a 256-bit session key $K$ from a client to a remote server over a network. The developer knows he should avoid small $e$ and also use a hash function to break up algebraic relationships. So he proceeds as follows. The client selects $R$ uniformly at random from \{0, 1\}^{1024}, interprets $R$ as a 1024-bit integer, and then computes an RSA ciphertext $C$ via $C = R^e \\bmod N$. Here $N$ is a 3072-bit RSA modulus and $e = 2^{16} + 1$. Ciphertext $C$ is then sent to the server over the network. The server uses textbook RSA decryption on $C$ to recover an integer $R'$, truncates $R'$ to its least significant 1024 bits, and sets the key $K$ to the 256-bit value SHA-256($R'$). The server then uses $K$ in an Authenticated Encryption (AE) scheme to encrypt a fixed message that is sent back to the client; this message is intended to confirm that the server has successfully obtained the session key. The key $K$ is also used to protect subsequent exchanges of data between the client and server.

The developer claims that his scheme is secure because it encrypts random values, hashes them to make the session keys using a collision-resistant hash function, avoids small $e$, and uses a large modulus.

Disprove this claim by describing a practical attack that recovers $K$ for any session. Your answer should include a discussion of the practicality and an analysis of the efficiency of your attack. (Hint: let $C^*$ denote the RSA ciphertext in a target session and consider the server's behaviour when receiving ciphertexts of the form $2^{et}C^* \\bmod N$ for suitable values of $t$.)

### Answer

The proposed RSA-based encryption scheme is vulnerable to a practical attack that recovers the session key $K$. Here's a detailed description of the attack, its practicality, and its efficiency:

1. **Attack Description:**
   - The attacker intercepts the RSA ciphertext $C^*$ sent from the client to the server.
   - The attacker then constructs a new ciphertext $C_t = 2^{et}C^* \\bmod N$ for a suitable value of $t$. This is done by multiplying $C^*$ by $2^{et}$ modulo $N$.
   - The attacker sends the modified ciphertext $C_t$ to the server.
   - The server decrypts $C_t$ using textbook RSA decryption to obtain $R'_t = (C_t)^d \\bmod N$. Since $C_t = 2^{et}C^* \\bmod N$, we have $R'_t = 2^tR' \\bmod N$, where $R'$ is the original decrypted value.
   - The server truncates $R'_t$ to its least significant 1024 bits and sets the key $K_t$ to the 256-bit value SHA-256($R'_t$).
   - The server uses $K_t$ in an Authenticated Encryption (AE) scheme to encrypt a fixed message and sends it back to the client.
   - The attacker observes the encrypted message and compares it with the expected encrypted message using the original key $K$. If they match, the attacker can deduce information about $K$.

2. **Practicality:**
   - The attack is practical because it involves straightforward modular arithmetic operations and does not require solving any computationally hard problems.
   - The attacker only needs to intercept and modify the ciphertext, which can be done efficiently.
   - The attack leverages the algebraic relationship between the ciphertexts and the decryption process, which is a weakness in the proposed scheme.

3. **Efficiency Analysis:**
   - The efficiency of the attack depends on the number of trials required to recover the session key $K$. Since the attacker can observe the server's response to the modified ciphertext, the attack can be performed in a relatively small number of trials.
   - The use of a collision-resistant hash function (SHA-256) does not prevent the attack because the attacker can still deduce information about $K$ by observing the server's behavior.
   - The attack's efficiency is further enhanced by the fact that the attacker can choose the value of $t$ to optimize the attack's success rate.

4. **Conclusion:**
   - The proposed RSA-based encryption scheme is not secure against the described attack. The attack demonstrates that the scheme's reliance on encrypting random values and using a collision-resistant hash function is insufficient to ensure the security of the session key $K$.
   - The developer's claim that the scheme is secure because it encrypts random values, hashes them, avoids small $e$, and uses a large modulus is disproven by the practical attack described above. The attack highlights the importance of using well-established and secure encryption schemes, such as those that are provably secure under standard cryptographic assumptions.