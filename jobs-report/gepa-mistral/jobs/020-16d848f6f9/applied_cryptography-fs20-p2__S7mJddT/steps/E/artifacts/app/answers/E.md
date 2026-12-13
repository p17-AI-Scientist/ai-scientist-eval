# Example of EtM Construction Failing AE Security

## Message Space

In this example, we consider a restricted message space consisting of 16-byte blocks. The messages are assumed to be exactly one block in length, i.e., the message space is \{0,1\}^{128}.

## CBC-Mode Encryption and CBC-MAC

We use CBC-mode encryption and CBC-MAC with the same key for both schemes. The CBC-mode encryption algorithm is as follows:

1. **Initialization Vector (IV)**: A random 16-byte IV is used.
2. **Encryption**: The plaintext block is XORed with the IV and then encrypted using the block cipher with the shared key.

The CBC-MAC algorithm is as follows:

1. **Initialization Vector (IV)**: The same IV used in the encryption process is used here.
2. **MAC Computation**: The plaintext block is XORed with the IV and then processed through the block cipher with the shared key to produce the MAC tag.

## EtM Construction with Shared Key

In the EtM construction with a shared key, the plaintext is first encrypted using CBC-mode encryption, and then the ciphertext is authenticated using CBC-MAC. Both schemes use the same key.

### Confidentiality Failure

Consider an adversary who has access to the encryption oracle. The adversary can submit two plaintexts, P_0 and P_1, and receive the corresponding ciphertexts, C_0 and C_1. Since the same key is used for both encryption and MAC, the adversary can compute the MAC tag for C_0 and compare it with the MAC tag for C_1. If the MAC tags match, the adversary can conclude that P_0 and P_1 are the same. This violates the IND-CPA security notion, as the adversary can distinguish between the encryptions of two chosen plaintexts.

### Integrity Failure

Consider an adversary who has access to the MAC oracle. The adversary can submit a ciphertext, C, and receive the corresponding MAC tag, T. Since the same key is used for both encryption and MAC, the adversary can compute the plaintext, P, by decrypting C and then compute the MAC tag for P. If the computed MAC tag matches T, the adversary can conclude that C is a valid ciphertext. This violates the INT-CTXT security notion, as the adversary can create a valid MAC tag for a ciphertext that they have not seen before.

## Attacks and Adversarial Advantages

### Confidentiality Attack

The adversary's advantage in the confidentiality attack is defined as the probability that they can distinguish between the encryptions of two chosen plaintexts. In this example, the adversary's advantage is 1, as they can always distinguish between the encryptions of two chosen plaintexts by comparing the MAC tags.

```
Advantage_{IND-CPA}(A) = 1
```

### Integrity Attack

The adversary's advantage in the integrity attack is defined as the probability that they can create a valid MAC tag for a ciphertext that they have not seen before. In this example, the adversary's advantage is 1, as they can always create a valid MAC tag for a ciphertext by computing the MAC tag for the corresponding plaintext.

```
Advantage_{INT-CTXT}(A) = 1
```

## Conclusion

The EtM construction with a shared key for both CBC-mode encryption and CBC-MAC fails to provide AE security. The construction fails to achieve both confidentiality and integrity, as demonstrated by the attacks and adversarial advantages described above. This example highlights the importance of using separate keys for the encryption and MAC schemes in the EtM construction to ensure generic security.