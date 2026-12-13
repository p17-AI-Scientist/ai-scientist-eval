# Problem 2 (25 points)

## Problem context

This question concerns Authenticated Encryption (AE) and the use of generic composition to achieve it.

## Question C (2 points)

### Generic Security

Generic security in the context of Authenticated Encryption (AE) refers to the security of a construction that holds for any underlying symmetric encryption scheme and MAC scheme used in the composition. In other words, the security of the AE scheme should not rely on any specific properties of the individual components beyond their basic security guarantees (e.g., IND-CPA security for the encryption scheme and INT-CTXT security for the MAC scheme).

### E&M Construction and Generic Security

The E&M (Encrypt-and-MAC) construction is not generically secure. This is because its security relies on the specific properties of the underlying symmetric encryption scheme and MAC scheme. In particular, the E&M construction assumes that the encryption scheme provides semantic security (IND-CPA) and that the MAC scheme provides integrity (INT-CTXT). However, the security of the E&M construction can be broken if the underlying components do not satisfy these assumptions or if there are interactions between the components that are not accounted for.

For example, consider the following attack on the E&M construction:

1. The adversary chooses two plaintexts $m_0$ and $m_1$ of equal length.
2. The adversary encrypts $m_0$ using the symmetric encryption scheme to get the ciphertext $c_0$.
3. The adversary computes the MAC tag $t_0$ over $m_0$ using the MAC scheme.
4. The adversary then flips a random bit $b \xleftarrow{\$}\\\{0,1\\\}$ and creates a new ciphertext $c_b$ by encrypting $m_b$ using the symmetric encryption scheme.
5. The adversary then creates a new MAC tag $t_b$ over $m_b$ using the MAC scheme.
6. The adversary sends the pair $(c_b, t_0)$ to the decryption oracle.
7. If the decryption oracle accepts the pair $(c_b, t_0)$, the adversary outputs $b' = b$. Otherwise, the adversary outputs $b' = 1 - b$.

In this attack, the adversary is able to distinguish between the encryptions of $m_0$ and $m_1$ by exploiting the fact that the MAC tag is computed over the plaintext rather than the ciphertext. This attack demonstrates that the E&M construction is not generically secure, as its security relies on the specific properties of the underlying components.