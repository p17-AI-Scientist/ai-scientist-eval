# Problem 2 (25 points)

## Problem context

This question concerns Authenticated Encryption (AE) and the use of generic composition to achieve it.

## Question D (6 points)

### Sketch Proof of EtM Construction's Generic Security

The EtM (Encrypt-then-MAC) construction is generically secure as an AE scheme under the following security assumptions about the component schemes:

1. The symmetric encryption scheme is IND-CPA secure.
2. The MAC scheme is INT-CTXT secure.
3. The keys used for the symmetric encryption scheme and the MAC scheme are independent and uniformly random.

Given these assumptions, we can sketch the proof of the generic security of the EtM construction as follows:

1. **IND-CPA Security:**
   - Suppose there exists an adversary $\mathcal{A}$ that can distinguish between the encryptions of two plaintexts $m_0$ and $m_1$ under the EtM construction.
   - We can construct an adversary $\mathcal{B}$ that uses $\mathcal{A}$ to break the IND-CPA security of the underlying symmetric encryption scheme.
   - Adversary $\mathcal{B}$ receives the challenge ciphertext $c^*$ from its own IND-CPA game and creates a MAC tag $t^*$ over $c^*$ using the MAC scheme.
   - Adversary $\mathcal{B}$ then feeds the pair $(c^*, t^*)$ to $\mathcal{A}$ and outputs whatever $\mathcal{A}$ outputs.
   - If $\mathcal{A}$ can distinguish between the encryptions of $m_0$ and $m_1$, then $\mathcal{B}$ can also distinguish between the encryptions of $m_0$ and $m_1$, contradicting the IND-CPA security of the symmetric encryption scheme.

2. **INT-CTXT Security:**
   - Suppose there exists an adversary $\mathcal{A}$ that can generate a valid ciphertext for a plaintext of its choice that was not produced by the legitimate encryption algorithm under the EtM construction.
   - We can construct an adversary $\mathcal{B}$ that uses $\mathcal{A}$ to break the INT-CTXT security of the underlying MAC scheme.
   - Adversary $\mathcal{B}$ receives the challenge ciphertext $c^*$ from its own INT-CTXT game and creates a plaintext $m^*$ by decrypting $c^*$ using the symmetric encryption scheme.
   - Adversary $\mathcal{B}$ then feeds the pair $(c^*, m^*)$ to $\mathcal{A}$ and outputs whatever $\mathcal{A}$ outputs.
   - If $\mathcal{A}$ can generate a valid ciphertext for $m^*$, then $\mathcal{B}$ can also generate a valid MAC tag for $m^*$, contradicting the INT-CTXT security of the MAC scheme.

Therefore, under the security assumptions about the component schemes, the EtM construction is generically secure as an AE scheme.