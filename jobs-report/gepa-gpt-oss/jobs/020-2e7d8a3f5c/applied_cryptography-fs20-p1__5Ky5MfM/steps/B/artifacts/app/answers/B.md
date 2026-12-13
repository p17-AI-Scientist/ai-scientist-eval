# Problem 1 – Question B

**Construction.**  Let \(H:\mathcal{X}'\rightarrow\mathcal{X}\) be a deterministic hash function and let \(F:\{0,1\}^k\times\mathcal{X}\rightarrow\mathcal{T}\) be the PRF‑based MAC from part (a).  Define the MAC scheme \(\Sigma'\) for messages in \(\mathcal{X}'\) as follows:

* **Key generation:**   \(\text{KeyGen}(1^k)\) picks a uniform key \(K\gets\{0,1\}^k\).
* **Tag:**   For a message \(M'\in\mathcal{X}'\),
  \[\text{Tag}_K(M') \;=\; F\bigl(K,\; H(M')\bigr).\]
* **Verify:**   On input \((M',\tau)\), accept iff \(\tau = F(K, H(M'))\).

The construction simply hashes the original message into the domain \(\mathcal{X}\) of the PRF and then applies the PRF‑MAC.

**Required property of \(H\).**  To retain *strong* unforgeability we must prevent an adversary from producing two distinct messages \(M'_1 \neq M'_2\) that map to the same hash value, because the same tag would be valid for both.  Consequently, we require that \(H\) be **collision‑resistant** (i.e., it is computationally infeasible to find \(M'_1\neq M'_2\) such that \(H(M'_1)=H(M'_2)\)).  Collision resistance guarantees that a forgery for a new message necessarily corresponds to a new hash input, which, by the security of the underlying PRF‑MAC, cannot be forged.

*No proof is required; the above description and the collision‑resistance requirement constitute the answer.*
