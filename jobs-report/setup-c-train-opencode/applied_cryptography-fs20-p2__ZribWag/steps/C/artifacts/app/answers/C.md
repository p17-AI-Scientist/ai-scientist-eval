# Problem 2, Question C: Generic Security and E&M Composition

## Generic Security in Authenticated Encryption

**Definition:**

Generic security in the context of Authenticated Encryption (AE) refers to the security guarantees provided by a composition of a symmetric encryption scheme and a Message Authentication Code (MAC) scheme, without relying on any specific properties or assumptions about the underlying primitives beyond their own security definitions. In other words, generic security means that the composition should be secure as long as the individual components (encryption and MAC schemes) are secure.

**Importance:**

Generic security is crucial because it allows us to reason about the security of the overall AE scheme based on the security of its components. It provides a modular approach to building secure AE schemes by combining well-established primitives.

## E&M Composition and Generic Security

**Description of E&M:**

The Encrypt-and-Mac (E&M) composition involves first encrypting the plaintext using a symmetric encryption scheme and then generating a MAC tag for the plaintext (not the ciphertext). The algorithms for E&M are as follows:

1. Key Generation:
   - Generate a key for encryption, KE ← KGen_E(1^n)
   - Generate a key for MAC, KM ← KGen_M(1^n)
   - The combined key is K = (KE, KM)

2. Encryption:
   - Encrypt the plaintext P using the encryption key KE: C ← Enc(KE, P)
   - Generate a MAC tag for the plaintext P using the MAC key KM: T ← Tag(KM, P)
   - The ciphertext is the pair (C, T)

3. Decryption:
   - Decrypt the ciphertext C using the encryption key KE: P ← Dec(KE, C)
   - Verify the MAC tag T using the MAC key KM: Vfy(KM, P, T)
   - If the verification fails, output ⊥ (indicating an invalid ciphertext)
   - Otherwise, output the plaintext P

**Why E&M is Not Generically Secure:**

The E&M composition is not generically secure because it does not provide integrity protection for the ciphertext. Here's why:

1. **Lack of Ciphertext Integrity:**
   - In E&M, the MAC tag is generated for the plaintext, not the ciphertext. This means that the integrity of the ciphertext is not protected. An adversary can modify the ciphertext without detection, as the MAC tag will still be valid for the original plaintext.
   - This lack of ciphertext integrity can lead to security vulnerabilities, such as chosen ciphertext attacks (CCA), where an adversary can manipulate ciphertexts to gain information about the plaintexts or forge valid ciphertexts.

2. **Vulnerability to Plaintext Checking Attacks:**
   - E&M is vulnerable to plaintext checking attacks. In this type of attack, an adversary can submit ciphertexts to the decryption oracle and observe whether the decryption process outputs a valid plaintext or an error message.
   - By exploiting the lack of ciphertext integrity, the adversary can infer information about the plaintexts based on the decryption oracle's responses. This can compromise the confidentiality of the encrypted messages.

3. **No Protection Against Malicious Modifications:**
   - Since the MAC tag in E&M is generated for the plaintext, it does not protect against malicious modifications to the ciphertext. An adversary can alter the ciphertext in a way that changes the plaintext during decryption, without invalidating the MAC tag.
   - This can lead to unauthorized changes in the decrypted plaintext, which can have serious consequences depending on the application context.

## Conclusion

The E&M composition is not generically secure because it fails to provide integrity protection for the ciphertext. This lack of ciphertext integrity can lead to security vulnerabilities, such as chosen ciphertext attacks and plaintext checking attacks. To achieve generic security in AE, it is essential to use compositions that provide both confidentiality and integrity protections, such as EtM or MtE.