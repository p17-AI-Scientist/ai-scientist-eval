# Problem 3 (25 points)

## Problem context

The textbook RSA encryption scheme has ciphertexts $C$ in which $C = M^e \bmod N$. Here $M$ is a message interpreted as a number between 0 and $N-1$, $(N, e)$ is the public encryption key, $d$ is the private decryption key, and $N = pq$ is a product of two primes $p$ and $q$.

## Question F (2 points)

The developer asks for your help to modify his protocol to make it secure. Explain how to do this in a minimally invasive way.

### Solution

To make the developer's protocol secure in a minimally invasive way, we can leverage the Optimal Asymmetric Encryption Padding (OAEP) scheme. OAEP is a padding scheme designed to make RSA encryption secure against chosen ciphertext attacks (CCA). Here is a step-by-step explanation of how to modify the protocol to incorporate OAEP:

1. **Understanding OAEP:**
   - OAEP is a padding scheme that transforms the plaintext before encryption to ensure that the resulting ciphertext is random and does not reveal any information about the plaintext. OAEP uses a combination of random padding and a hash function to achieve this.
   - The OAEP padding scheme consists of two main steps: encoding and decoding. The encoding step transforms the plaintext into a padded message, which is then encrypted using RSA. The decoding step reverses this process to recover the plaintext from the ciphertext.

2. **Modifying the Protocol:**
   - **Client-Side Modification:**
     - The client selects a random value $R$ uniformly from \{0, 1\}^{1024} and interprets it as a 1024-bit integer.
     - Instead of directly computing the RSA ciphertext $C = R^e \bmod N$, the client first applies the OAEP encoding scheme to $R$ to obtain a padded message $P$. This involves using a hash function and a random value to create a padded message that is statistically independent of the original plaintext.
     - The client then computes the RSA ciphertext $C = P^e \bmod N$ and sends it to the server.
   - **Server-Side Modification:**
     - The server receives the ciphertext $C$ and decrypts it using textbook RSA decryption to obtain the padded message $P' = C^d \bmod N$.
     - The server then applies the OAEP decoding scheme to $P'$ to recover the original plaintext $R'$. This involves reversing the encoding process to remove the padding and retrieve the original plaintext.
     - The server truncates $R'$ to its least significant 1024 bits and sets the key $K$ to the 256-bit value SHA-256($R'$). The server then uses $K$ in an Authenticated Encryption (AE) scheme to encrypt a fixed message that is sent back to the client.

3. **Security Analysis:**
   - By incorporating OAEP, the protocol becomes secure against chosen ciphertext attacks. The OAEP padding scheme ensures that the ciphertexts are random and do not reveal any information about the plaintexts, even if an adversary can manipulate the ciphertexts.
   - The use of a hash function in the OAEP scheme provides additional security by breaking up algebraic relationships that could be exploited by an adversary.
   - The protocol remains minimally invasive because the modifications are limited to the padding scheme used before and after encryption. The overall structure of the protocol, including the use of RSA and the session key derivation process, remains unchanged.

### Conclusion

Incorporating the OAEP padding scheme into the developer's protocol is a minimally invasive way to make it secure. This modification ensures that the ciphertexts are random and resistant to chosen ciphertext attacks, while maintaining the overall structure and efficiency of the protocol. The use of OAEP provides a robust security guarantee, making the protocol suitable for transporting sensitive session keys over a network.