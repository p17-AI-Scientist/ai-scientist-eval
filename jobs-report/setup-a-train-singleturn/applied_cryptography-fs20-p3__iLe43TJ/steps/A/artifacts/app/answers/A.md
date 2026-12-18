# Problem 3 – Question A  

## Public‑key encryption (PKE) scheme  

A public‑key encryption scheme is a triple of probabilistic polynomial‑time algorithms  

\[
\Pi = (\mathsf{KGen},\; \mathsf{Enc},\; \mathsf{Dec}) .
\]

### 1.  Key generation – \(\mathsf{KGen}\)

*Input:* a security parameter \(1^{\lambda}\) (where \(\lambda\) denotes the desired bit‑security).  

*Output:* a pair of keys \((\mathsf{pk},\mathsf{sk})\).  

*Function:* \(\mathsf{KGen}\) samples randomness according to the distribution prescribed by the scheme (e.g. chooses two large primes for RSA, computes the modulus, etc.) and derives a **public key** \(\mathsf{pk}\) that may be published and a **secret key** \(\mathsf{sk}\) that must be kept confidential.  The algorithm is required to run in time polynomial in \(\lambda\).

### 2.  Encryption – \(\mathsf{Enc}\)

*Input:* a public key \(\mathsf{pk}\) and a plaintext message \(m\) belonging to the message space \(\mathcal{M}_\lambda\).  

*Output:* a ciphertext \(c\in \mathcal{C}_\lambda\).  

*Function:* \(\mathsf{Enc}_{\mathsf{pk}}(m;r)\) (where \(r\) denotes the internal randomness) computes a ciphertext that hides all information about \(m\) from anyone who does not know \(\mathsf{sk}\).  The randomness guarantees that encrypting the same message twice (with the same \(\mathsf{pk}\)) yields independent ciphertexts, which is essential for semantic security.

### 3.  Decryption – \(\mathsf{Dec}\)

*Input:* a secret key \(\mathsf{sk}\) and a ciphertext \(c\).  

*Output:* a plaintext \(m' \in \mathcal{M}_\lambda\) (or a distinguished failure symbol \(\bot\) if \(c\) is malformed).  

*Function:* \(\mathsf{Dec}_{\mathsf{sk}}(c)\) reverses the encryption operation.  Using the secret information, it recovers the original message with overwhelming probability and rejects invalid ciphertexts.

---

## Correctness of a PKE scheme  

A PKE scheme is **correct** if, for every security parameter \(\lambda\), for every key pair \((\mathsf{pk},\mathsf{sk})\) output by \(\mathsf{KGen}(1^{\lambda})\), and for every plaintext \(m\in\mathcal{M}_\lambda\),

\[
\Pr\big[\,\mathsf{Dec}_{\mathsf{sk}}(\mathsf{Enc}_{\mathsf{pk}}(m;r)) = m \,\big] \ge 1 - \text{negl}(\lambda),
\]

where the probability is taken over the randomness \(r\) used by \(\mathsf{Enc}\) (and any randomness used by \(\mathsf{KGen}\)), and \(\text{negl}(\lambda)\) denotes a negligible function in \(\lambda\).  

Intuitively, this means that encrypting a message with the public key and then decrypting the resulting ciphertext with the corresponding secret key yields the original message except with a probability that is smaller than any inverse polynomial in the security parameter.  In an exam setting one typically argues that the RSA scheme (with proper padding) satisfies this property because modular exponentiation is a bijection on the set of admissible ciphertexts, and the padding ensures that illegal ciphertexts are rejected rather than mapped to a valid plaintext.

Thus, the three algorithms together define a functional public‑key encryption system, and the correctness condition guarantees that honest users can communicate reliably.
