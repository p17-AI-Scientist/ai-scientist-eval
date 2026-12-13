# Definitions of IND-CPA and INT-CTXT Security

## IND-CPA Security

IND-CPA (Indistinguishability under Chosen Plaintext Attacks) security ensures that an adversary cannot distinguish between the encryptions of two chosen plaintexts. The adversary’s advantage is defined as the probability that they can guess which plaintext was encrypted given two ciphertexts.

```
Advantage_{IND-CPA}(A) = |Pr[A(E_k(x_0)) = 1] - Pr[A(E_k(x_1)) = 1]| 
```

Where:
- E_k is the encryption function under key k.
- x_0 and x_1 are the two plaintexts.
- A is the adversary.

An AE scheme is secure under IND-CPA if the adversary’s advantage is negligible, meaning it requires significant resources (time, computational power) to achieve a non-negligible advantage.

## INT-CTXT Security

INT-CTXT (Integrity of Ciphertexts) security ensures that an adversary cannot modify a ciphertext in a way that results in a valid plaintext. The adversary’s advantage is defined as the probability that they can create a valid ciphertext that decrypts to a meaningful plaintext.

```
Advantage_{INT-CTXT}(A) = Pr[V_k(A(E_k(x))) = 1] 
```

Where:
- V_k is the verification function under key k.
- A is the adversary.
- E_k(x) is the encryption of plaintext x.

An AE scheme is secure under INT-CTXT if the adversary’s advantage is negligible, meaning it requires significant resources (time, computational power) to achieve a non-negligible advantage.

## Combined Security for AE Schemes

An AE scheme is considered secure if it provides both IND-CPA and INT-CTXT security. This means that the adversary’s advantage in both cases must be negligible, ensuring that the scheme is both confidential and integrity-preserving.

```
Security_{AE}(A) = Security_{IND-CPA}(A) ∧ Security_{INT-CTXT}(A)
```

Where ∧ denotes the logical AND operation, indicating that both security notions must be satisfied simultaneously.

By combining these two security notions, an AE scheme ensures that the encrypted data remains confidential and that any tampering with the ciphertext can be detected, providing a robust security guarantee.

