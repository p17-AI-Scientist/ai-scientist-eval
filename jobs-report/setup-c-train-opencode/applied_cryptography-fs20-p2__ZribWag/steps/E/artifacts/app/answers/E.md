# Problem 2, Question E: EtM Construction with Shared Key and Its Security Implications

## Introduction

In this example, we will demonstrate that the Encrypt-then-Mac (EtM) construction can fail to provide Authenticated Encryption (AE) security if the same key is used in both the symmetric encryption and MAC scheme components. We will use CBC-mode encryption and CBC-MAC as our component schemes and consider a restricted message space. We will show that this EtM example fails to achieve both confidentiality and integrity, providing details of attacks and adversarial advantages against both notions.

## Component Schemes

### Symmetric Encryption Scheme: CBC-mode Encryption

1. **Key Generation (KGen_E):**
   - Generate a random key K ∈ {0,1}^n
   - Generate a random initialization vector IV ∈ {0,1}^n
   - The key is KE = (K, IV)

2. **Encryption (Enc):**
   - Split the plaintext P into n-bit blocks: P = P1 || P2 || ... || Pm
   - Compute the ciphertext blocks:
     - C1 = IV ⊕ P1
     - Ci = E_K(Ci-1) ⊕ Pi for i = 2, ..., m
   - The ciphertext is C = C1 || C2 || ... || Cm

3. **Decryption (Dec):**
   - Compute the plaintext blocks:
     - P1 = IV ⊕ C1
     - Pi = E_K(Ci-1) ⊕ Ci for i = 2, ..., m
   - The plaintext is P = P1 || P2 || ... || Pm

### Message Authentication Code (MAC) Scheme: CBC-MAC

1. **Key Generation (KGen_M):**
   - Generate a random key K ∈ {0,1}^n
   - The key is KM = K

2. **Tag Generation (Tag):**
   - Split the message M into n-bit blocks: M = M1 || M2 || ... || Mm
   - Compute the intermediate values:
     - T1 = M1
     - Ti = E_K(Ti-1) ⊕ Mi for i = 2, ..., m
   - The tag is T = E_K(Tm)

3. **Tag Verification (Vfy):**
   - Compute the intermediate values as in Tag generation
   - Compute the tag T' = E_K(Tm)
   - Output 1 if T' = T, and 0 otherwise

## EtM Construction with Shared Key

In this example, we will use the same key K for both the symmetric encryption and MAC scheme components. The key for the EtM construction is K = (K, IV), where K is the shared key and IV is the initialization vector for the encryption scheme.

### Encryption (EtM_Enc):

1. Generate a random initialization vector IV
   - IV ← {0,1}^n
2. Encrypt the plaintext P using CBC-mode encryption with key K and IV:
   - C ← Enc(K, IV, P)
3. Generate a MAC tag for the ciphertext C using CBC-MAC with key K:
   - T ← Tag(K, C)
4. The ciphertext is the pair (C, T)

### Decryption (EtM_Dec):

1. Verify the MAC tag T using CBC-MAC with key K:
   - Vfy(K, C, T)
   - If the verification fails, output ⊥ (indicating an invalid ciphertext)
2. Decrypt the ciphertext C using CBC-mode encryption with key K and IV:
   - P ← Dec(K, IV, C)
3. Output the plaintext P

## Message Space

In this example, we consider a restricted message space consisting of two n-bit blocks. That is, the plaintext P is of the form P = P1 || P2, where P1, P2 ∈ {0,1}^n. This restriction allows us to demonstrate the security implications of using the same key in both component schemes.

## Security Implications

### Failure to Achieve Confidentiality

Using the same key in both the symmetric encryption and MAC scheme components can lead to a loss of confidentiality. Here's an example attack:

1. An adversary A observes two ciphertexts (C, T) and (C', T') that were generated using the same key K and IV.
2. The adversary computes the XOR of the ciphertexts: C ⊕ C' = (C1 ⊕ C1') || (C2 ⊕ C2')
3. The adversary computes the XOR of the MAC tags: T ⊕ T' = E_K(Tm) ⊕ E_K(T'm)
4. Since the same key K is used for both encryption and MAC generation, the adversary can infer information about the plaintexts P and P' by analyzing the XOR results.
5. In particular, if C1 = C1', then P1 ⊕ P1' = 0, which means that the first blocks of the plaintexts are equal. This information can be used to infer the contents of the plaintexts, compromising the confidentiality of the encrypted messages.

The adversarial advantage in this attack is non-negligible, as the adversary can infer information about the plaintexts with a significant probability.

### Failure to Achieve Integrity

Using the same key in both the symmetric encryption and MAC scheme components can also lead to a loss of integrity. Here's an example attack:

1. An adversary A observes a ciphertext (C, T) that was generated using key K and IV.
2. The adversary computes the XOR of the ciphertext blocks: C1 ⊕ C2 = (IV ⊕ P1) ⊕ (E_K(C1) ⊕ P2)
3. The adversary computes the XOR of the MAC tag and the last ciphertext block: T ⊕ Cm = E_K(Tm) ⊕ E_K(Cm)
4. Since the same key K is used for both encryption and MAC generation, the adversary can infer information about the plaintext P by analyzing the XOR results.
5. In particular, if C1 = C2, then IV ⊕ P1 = E_K(C1) ⊕ P2, which means that the adversary can compute the XOR of the plaintext blocks. This information can be used to forge a valid ciphertext that decrypts to a different plaintext, compromising the integrity of the encrypted messages.

The adversarial advantage in this attack is non-negligible, as the adversary can forge a valid ciphertext with a significant probability.

## Conclusion

In this example, we have demonstrated that the EtM construction can fail to provide AE security if the same key is used in both the symmetric encryption and MAC scheme components. We have shown that this EtM example fails to achieve both confidentiality and integrity, providing details of attacks and adversarial advantages against both notions. It is essential to use distinct keys for the component schemes to ensure the security of the overall AE scheme.