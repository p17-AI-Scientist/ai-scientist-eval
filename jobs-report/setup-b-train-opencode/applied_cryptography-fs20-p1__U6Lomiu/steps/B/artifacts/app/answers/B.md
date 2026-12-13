# Problem 1 – Question B

**Construction.**  Let
- \(H : \mathcal{X}' \rightarrow \mathcal{X}\) be a deterministic hash function, and
- \(F : \{0,1\}^k \times \mathcal{X} \rightarrow \mathcal{T}\) be a pseudorandom function (the PRF from part A).

Define the MAC scheme \(\mathsf{MAC}' = (\mathsf{KeyGen},\mathsf{Tag},\mathsf{Verify})\) for messages in \(\mathcal{X}'\) as follows:

1. **Key generation** – identical to part A:
   \[\mathsf{KeyGen}(1^k) :\; K \xleftarrow{\$} \{0,1\}^k.\]
2. **Tagging** – first hash the message, then apply the PRF:
   \[\mathsf{Tag}_K(M') \;=\; F\bigl(K,\; H(M')\bigr),\qquad M' \in \mathcal{X}'.\]
3. **Verification** – recompute the hash and compare the tag:
   \[\mathsf{Verify}_K(M',T) \;=\;\begin{cases}
      \text{accept} & \text{if } T = F\bigl(K, H(M')\bigr),\\[4pt]
      \text{reject} & \text{otherwise.}
   \end{cases}\]

**Required property of \(H\).**
The MAC must remain *strongly unforgeable*.  The only way an adversary could create a new valid pair \((M^{'*},T^*)\) without having obtained it from the tagging oracle is to output a message \(M^{'*}\) that was **not** queried to the oracle but for which the tag equals a previously observed tag.  This can happen only if the adversary finds two distinct messages \(M'_1 \neq M'_2\) such that
\[H(M'_1) = H(M'_2).
\]
Therefore we require the hash function \(H\) to be **collision‑resistant** (i.e., computationally infeasible to find any pair of distinct inputs that map to the same output).  Collision‑resistance guarantees that, with overwhelming probability, any new message will produce a fresh hash value, so the only way to forge a tag is to guess a fresh PRF output, which is already covered by the PRF security argument from part A.

*No further proof is needed; the construction and the collision‑resistance requirement fully specify the strongly‑unforgeable MAC for messages in \(\mathcal{X}'\).*