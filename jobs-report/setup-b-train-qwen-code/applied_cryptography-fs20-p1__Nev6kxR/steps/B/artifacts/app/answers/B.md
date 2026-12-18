# Problem 1 – Question B

**Construction**

Let \(F : \{0,1\}^k \times \mathcal{X} \rightarrow \mathcal{T}\) be the PRF used in part (a) and let \(H : \mathcal{X}' \rightarrow \mathcal{X}\) be a hash function.  Define the MAC scheme \(\Pi'\) for messages in \(\mathcal{X}'\) as follows:

- **Key generation**: sample \(K \leftarrow \{0,1\}^k\).
- **Tag**: for a message \(M' \in \mathcal{X}'\), compute
  \[\text{Tag}_{K}(M') \;=\; F\bigl(K,\, H(M')\bigr).\]
- **Verify**: on input \((M',\tau)\), accept iff \(\tau = F(K, H(M'))\).

**Required property of \(H\)**

To preserve strong‑unforgeability of the underlying MAC, the hash function \(H\) must be **collision‑resistant** (i.e., it is computationally infeasible to find two distinct messages \(M_1', M_2' \in \mathcal{X}'\) such that \(H(M_1') = H(M_2')\)).

*Why*: If an adversary could find a collision \(M_1' \neq M_2'\) with the same hash value, it could request a tag for one of them, say \(\text{Tag}_K(M_1') = F(K, H(M_1'))\), and subsequently output the pair \((M_2', \text{Tag}_K(M_1'))\) as a new valid MAC on a fresh message. This would constitute a successful strong forgery. Hence, collision resistance of \(H\) eliminates this attack vector and ensures that a forgery against \(\Pi'\) would imply a forgery against the original PRF‑based MAC, which is strongly unforgeable.

No additional properties (e.g., pre‑image resistance) are needed for the security reduction; collision resistance suffices.
