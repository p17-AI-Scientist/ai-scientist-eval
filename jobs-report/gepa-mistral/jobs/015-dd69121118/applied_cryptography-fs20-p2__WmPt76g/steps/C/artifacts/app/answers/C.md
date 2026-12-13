# Problem 2, Question C

## Generic Security

In the context of Authenticated Encryption (AE) schemes, *generic security* refers to the security of a scheme when it is composed from other cryptographic primitives (such as symmetric encryption and MAC schemes) in a way that is secure under standard assumptions about those primitives. A generically secure AE scheme should provide both confidentiality and integrity, and its security should not rely on any additional assumptions beyond the security of the underlying primitives.

## E&M is Not Generically Secure

The E&M (Encrypt-and-MAC) option is not generically secure. This is because E&M does not provide integrity in a way that is secure under standard assumptions. Specifically, E&M encrypts the plaintext and then generates a MAC of the plaintext. This means that the MAC is not computed over the ciphertext, but rather over the plaintext itself.

One of the main issues with E&M is that it is vulnerable to certain types of attacks, such as the *key-recovery attack*. In this attack, an adversary can use the MAC to recover the encryption key. This is because the adversary can choose a plaintext, obtain the corresponding ciphertext and MAC, and then use the MAC to recover the encryption key.

Another issue with E&M is that it does not provide *malleability resistance*. Malleability resistance is the property that prevents an adversary from modifying a ciphertext in a way that results in a predictable change to the plaintext. E&M does not provide this property because an adversary can modify the ciphertext and then compute a valid MAC for the modified plaintext.

In summary, E&M is not generically secure because it is vulnerable to key-recovery attacks and does not provide malleability resistance. These vulnerabilities arise from the fact that the MAC is computed over the plaintext rather than the ciphertext.