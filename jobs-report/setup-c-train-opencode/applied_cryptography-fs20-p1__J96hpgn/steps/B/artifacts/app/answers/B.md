# Problem 1 – Question B

**Construction.**
Let \(H : \mathcal{X}' \rightarrow \mathcal{X}\) be a hash function and let \(F : \{0,1\}^k \times \mathcal{X} \rightarrow \mathcal{T}\) be the PRF‑based MAC from part (a).  Define a MAC scheme \(\Pi' = (\text{KeyGen},\text{Tag}',\text{Ver}')\) for messages drawn from \(\mathcal{X}'\) as follows:

- \(\text{KeyGen}(1^k)\) – identical to part (a): sample a secret key \(K \gets \{0,1\}^k\).
- \(\text{Tag}'_K(M') \;=\; F\bigl(K,\; H(M')\bigr) \quad\text{for } M' \in \mathcal{X}'.\)
- \(\text{Ver}'_K(M',T)\) – accept iff \(T = F\bigl(K, H(M')\bigr)\).

**Required property of \(H\).**
To preserve strong unforgeability we must ensure that the adversary cannot exploit collisions of \(H\) to produce a new valid tag for a previously‑tagged message.
Therefore \(H\) must be **collision‑resistant** (i.e., it is computationally infeasible to find distinct \(M'_0, M'_1 \in \mathcal{X}'\) such that \(H(M'_0)=H(M'_1)\)).  Collision resistance guarantees that two different messages never map to the same PRF input, so any successful forgery against \(\Pi'\) would imply a forgery against the underlying MAC \(\Pi\) (or break the PRF), preserving strong unforgeability.

*No proof is required.*
