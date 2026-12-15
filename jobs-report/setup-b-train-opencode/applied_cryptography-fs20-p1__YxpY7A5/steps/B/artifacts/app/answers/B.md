# Problem 1 – Question B

**Construction.**
Let
* \(F : \{0,1\}^k \times \mathcal{X} \rightarrow \mathcal{T}\) be the PRF used in part (a).
* \(H : \mathcal{X}' \rightarrow \mathcal{X}\) be a deterministic hash function.

Define a MAC scheme \(\Pi' = (\text{KeyGen},\text{Tag},\text{Vrfy})\) for messages in \(\mathcal{X}'\) as follows:

* **Key generation** – identical to part (a): choose \(K \leftarrow \{0,1\}^k\).
* **Tagging** – for a message \(M' \in \mathcal{X}'\), compute
  \[\text{Tag}_K(M') = F\bigl(K,\; H(M')\bigr).\]
* **Verification** – on input \((M',T)\) accept iff
  \[T = F\bigl(K,\; H(M')\bigr).\]

In words, we first hash the arbitrary‑length message \(M'\) down to the domain \(\mathcal{X}\) of the PRF, then apply the PRF‑based MAC from part (a).

**Required property of \(H\).**
For the resulting scheme to be *strongly* unforgeable we must prevent an adversary from producing a *new* message \(M'_2\neq M'_1\) that yields a valid tag after having queried the tag on \(M'_1\).  This is impossible precisely when the hash function is **collision‑resistant** (or, equivalently, second‑preimage resistant) on the set \(\mathcal{X}'\):

*If an adversary could find \(M'_1 \neq M'_2\) with \(H(M'_1)=H(M'_2)\), then after obtaining the tag \(T = F(K, H(M'_1))\) on the first message it could output the pair \((M'_2, T)\), which is a fresh‑message forgery.*

Thus we require that **no polynomial‑time adversary can find two distinct inputs in \(\mathcal{X}'\) that hash to the same value in \(\mathcal{X}\) with non‑negligible probability** – i.e., \(H\) must be collision‑resistant (or at least second‑preimage resistant).  Under this assumption, any successful forgery against \(\Pi'\) would yield a forgery against the underlying PRF‑based MAC, and the security proof of part (a) carries over.

No further proof is needed for this exam question.