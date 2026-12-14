# Problem 2: Authenticated Encryption (AE) and Generic Composition

## Question C: Generic Security of E&M

### What is Generic Security?

Generic security in the context of authenticated encryption (AE) refers to the ability of a cryptographic scheme to maintain its security properties regardless of the specific details of the underlying primitives used. In other words, a generically secure AE scheme should be secure as long as the underlying encryption and MAC schemes are secure, without relying on any additional assumptions or properties specific to those schemes.

### Why E&M is Not Generically Secure

The E&M (Encrypt-and-MAC) construction, while providing both confidentiality and integrity, is not generically secure. This is due to several reasons:

1. ** Lack of Independence Between Encryption and Authentication**: In the E&M construction, the plaintext is both encrypted and authenticated in parallel. This lack of independence can lead to security vulnerabilities. For example, an adversary might be able to manipulate the ciphertext in a way that affects both the encryption and the MAC, potentially leading to successful attacks.

2. **Vulnerability to Certain Attacks**: The E&M construction may be vulnerable to certain types of attacks, such as the "slide" attack, where an adversary can exploit the parallel nature of the encryption and authentication processes to forge valid ciphertexts. This vulnerability arises because the encryption and authentication processes are not tightly coupled, allowing an adversary to manipulate the inputs to both processes independently.

3. **Dependence on Underlying Primitives**: The security of the E&M construction can depend on the specific properties of the underlying encryption and MAC schemes. For instance, if the encryption scheme is not secure against chosen plaintext attacks (IND-CPA), or if the MAC scheme is not secure against existential forgery (INT-CTXT), the overall security of the E&M construction may be compromised. This dependence on the specific properties of the underlying primitives means that the E&M construction is not generically secure.

### Conclusion

While the E&M construction provides a straightforward way to achieve authenticated encryption, it is not generically secure due to its lack of independence between encryption and authentication, vulnerability to certain attacks, and dependence on the specific properties of the underlying primitives. As a result, other constructions such as Encrypt-then-MAC (EtM) are often preferred for their stronger security guarantees.