```markdown
# Answer to Question E

## Message Space

For this example, we consider the message space $\mathcal{M} = \{0,1\}^4$, i.e., all 4-bit strings.

## Construction Details

We use CBC-mode encryption and CBC-MAC with the same key $K$ for both components.

1. **Encryption (CBC-mode)**:
   - IV: $IV = 0^b$ (all zeros)
   - Block cipher: $E_K$ (a secure block cipher with block size $b = 4$)
   - Encryption: $C = E_K(M_1 \oplus IV) \parallel E_K(M_2 \oplus C_1) \parallel \dots \parallel E_K(M_n \oplus C_{n-1})$

2. **MAC (CBC-MAC)**:
   - IV: $IV = 0^b$ (all zeros)
   - Block cipher: $E_K$ (same as above)
   - MAC: $\text{Tag}(M) = E_K(M_n \oplus E_K(\dots \oplus E_K(M_1 \oplus IV) \dots))$

## Attacks

### Confidentiality Attack

**Adversary's Advantage**:
- The adversary can distinguish between two messages $M_0$ and $M_1$ by observing the ciphertext $C$.
- Since the IV is all zeros and the same key is used for both encryption and MAC, the adversary can compute the MAC of both messages and compare it with the given ciphertext.

**Attack Details**:
1. Adversary chooses two messages $M_0$ and $M_1$ such that $M_0 \oplus M_1 \neq 0^b$.
2. Adversary sends $M_0$ and $M_1$ to the encryption oracle and receives the ciphertexts $C_0$ and $C_1$.
3. Adversary computes $\text{Tag}(M_0)$ and $\text{Tag}(M_1)$.
4. Adversary compares $\text{Tag}(M_0)$ with the first block of $C_0$ and $\text{Tag}(M_1)$ with the first block of $C_1$.
5. If $\text{Tag}(M_0) = C_0[1]$, then the adversary concludes that $M_0$ was encrypted; otherwise, $M_1$ was encrypted.

**Adversary's Advantage**:
- The adversary can distinguish between $M_0$ and $M_1$ with probability 1, i.e., $\text{Adv}_{\text{EtM}}^{\text{ind-cpa}}(A) = 1$.

### Integrity Attack

**Adversary's Advantage**:
- The adversary can forge a valid ciphertext for a message $M$ that was not previously seen.

**Attack Details**:
1. Adversary chooses a message $M$ and sends it to the encryption oracle to receive the ciphertext $C$.
2. Adversary computes $\text{Tag}(M)$.
3. Adversary creates a new ciphertext $C'$ by replacing the first block of $C$ with $\text{Tag}(M)$.
4. Adversary sends $C'$ to the decryption oracle.
5. Since $\text{Tag}(M) = C[1] \oplus (M_1 \oplus IV)$, the decryption oracle will accept $C'$ as a valid ciphertext for $M$.

**Adversary's Advantage**:
- The adversary can forge a valid ciphertext with probability 1, i.e., $\text{Adv}_{\text{EtM}}^{\text{int-ctxt}}(A) = 1$.

## Conclusion

The EtM construction using CBC-mode encryption and CBC-MAC with the same key fails to provide AE security. The adversary can achieve perfect advantage in both confidentiality and integrity attacks.
```
