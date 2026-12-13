### Question A: PKE Scheme Components and Correctness

A public key encryption (PKE) scheme consists of three main algorithms:

1. **Key Generation (KGen)**:
   - Function: This algorithm generates a pair of keys - a public key and a private key.
   - Input: Security parameter (typically determines the key size)
   - Output: (pk, sk) where pk is the public key and sk is the private key
   - In RSA, this involves selecting two large prime numbers p and q, computing n = pq, and choosing e and d such that ed ≡ 1 mod φ(n)

2. **Encryption (Enc)**:
   - Function: This algorithm transforms a plaintext message into a ciphertext using the recipient's public key.
   - Input: Public key pk and plaintext message m
   - Output: Ciphertext c
   - In RSA, this is typically done by computing c = m^e mod n

3. **Decryption (Dec)**:
   - Function: This algorithm transforms a ciphertext back into the original plaintext using the recipient's private key.
   - Input: Private key sk and ciphertext c
   - Output: Plaintext message m
   - In RSA, this is done by computing m = c^d mod n

**Correctness of a PKE Scheme**:
A PKE scheme is correct if for all security parameters λ, for all (pk, sk) output by KGen(λ), and for all messages m in the message space:
Dec(sk, Enc(pk, m)) = m

This means that when you encrypt a message with the public key and then decrypt the resulting ciphertext with the corresponding private key, you should get back the original message. In the context of RSA, this property holds because the encryption and decryption operations are mathematical inverses of each other, based on the properties of modular arithmetic and the relationship between e and d.