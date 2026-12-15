### Problem 3: RSA Encryption

#### Question A: Components of a Public Key Encryption Scheme

A public key encryption (PKE) scheme is composed of three main algorithms: Key Generation (KGen), Encryption (Enc), and Decryption (Dec). Each of these algorithms plays a crucial role in the security and functionality of the scheme.

1. **Key Generation (KGen)**:
   - **Function**: The KGen algorithm is responsible for generating a pair of keys: a public key and a private key. The public key is used for encryption, while the private key is used for decryption. This algorithm ensures that the keys are mathematically related in such a way that the private key can only be derived from the public key with an infeasible amount of computational effort.
   - **Explanation**: In the context of RSA, KGen involves selecting two large prime numbers, computing their product to form the modulus, and then choosing an encryption exponent that is coprime with the totient of the modulus. The private key is derived from the public key using modular arithmetic.

2. **Encryption (Enc)**:
   - **Function**: The Enc algorithm takes a plaintext message and the recipient's public key as inputs and produces a ciphertext. The ciphertext is intended to be unreadable without the corresponding private key.
   - **Explanation**: In RSA, the encryption process involves converting the plaintext into a numerical representation and then raising this number to the power of the public exponent, modulo the modulus. This ensures that the resulting ciphertext is secure and can only be decrypted with the private key.

3. **Decryption (Dec)**:
   - **Function**: The Dec algorithm takes a ciphertext and the corresponding private key as inputs and produces the original plaintext message.
   - **Explanation**: In RSA, decryption involves raising the ciphertext to the power of the private exponent, modulo the modulus. This reverses the encryption process and retrieves the original plaintext.

#### Correctness of a PKE Scheme

The correctness of a PKE scheme refers to the guarantee that a message encrypted with the public key can be correctly decrypted with the corresponding private key. This means that for any plaintext message `m`, the following must hold:

```
Dec(private_key, Enc(public_key, m)) = m
```

In other words, the decryption of the encryption of a message should yield the original message. This property is essential for the reliability and security of the encryption scheme. It ensures that the intended recipient can always retrieve the original message as long as they possess the correct private key.

By ensuring the correctness of these algorithms, a PKE scheme provides a robust and secure method for encrypting and decrypting messages, making it suitable for various applications in cryptography and secure communication.