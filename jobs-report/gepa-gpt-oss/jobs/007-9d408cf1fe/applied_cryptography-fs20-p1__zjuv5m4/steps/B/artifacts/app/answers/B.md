# Problem 1 – Question B

**Construction.**  Let \(H : \mathcal{X}' \rightarrow \mathcal{X}\) be a hash function and let \(F : \{0,1\}^k \times \mathcal{X} \rightarrow \mathcal{T}\) be the PRF used in part (a).  Define a MAC scheme \(\Pi' = (\text{Tag}',\text{Ver}')\) for messages drawn from \(\mathcal{X}'\) as follows:

* **Key generation:**   Choose a uniform key \(K \in \{0,1\}^k\).  The secret key is \(K\).
* **Tag algorithm:**
  \[ \text{Tag}'(K, M') = F\bigl(K,\, H(M')\bigr) ,\qquad M' \in \mathcal{X}'. \]
* **Verification algorithm:**
  \[ \text{Ver}'(K, M', T) = \begin{cases}1 & \text{if } T = F\bigl(K, H(M')\bigr)\\0 & \text{otherwise}\end{cases}. \]

**Required property of \(H\).**
To preserve strong unforgeability of the resulting MAC we need that an adversary cannot find two distinct messages \(M'_1 \neq M'_2\) such that \(H(M'_1)=H(M'_2)\).  In other words, \(H\) must be **collision‑resistant** (or at least second‑preimage resistant) on the domain \(\mathcal{X}'\).  If collisions were feasible, an adversary could request a tag on \(M'_1\) and then output the pair \((M'_2,\,\text{Tag}'(K,M'_1))\), which would be a valid strong forgery because the tag would verify for a new message.

Hence, assuming \(F\) is a secure PRF (as proved in part (a)) and \(H\) is collision‑resistant, the composed scheme \(\Pi'\) is strongly unforgeable for messages in \(\mathcal{X}'.\)