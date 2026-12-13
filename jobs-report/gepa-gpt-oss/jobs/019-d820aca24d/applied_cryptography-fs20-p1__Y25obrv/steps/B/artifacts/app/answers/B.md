# Question B – MAC for \(\mathcal{X}'\) via a hash pre‑processing

**Construction.**  Let
* \(F : \{0,1\}^k \times \mathcal{X} \to \mathcal{T}\) be the PRF used in part (a), and
* \(H : \mathcal{X}' \to \mathcal{X}\) be a deterministic hash function.

Define the MAC algorithms as follows:

* **Key generation.**  Sample a key \(K \gets \{0,1\}^k\) (exactly as in part (a)).
* **Tag.**  On input a message \(M' \in \mathcal{X}'\), output
  \[\text{Tag}(K, M') \;:=\; F\bigl(K,\; H(M')\bigr).\]
* **Verify.**  On input \((M',t)\), accept iff \(t = F(K, H(M'))\).

The scheme is identical to the one from part (a) except that the message is first compressed by \(H\).

---

**Required property of \(H\).**

To retain *strong* unforgeability we must guarantee that an adversary cannot obtain two *different* messages \(M'_1 \neq M'_2\) such that they map to the same value under \(H\).  If such a collision were possible, the adversary could request a tag on \(M'_1\) (receiving \(t = F(K, H(M'_1))\)) and then output the pair \((M'_2, t)\); this would be a valid strong forgery because the tag matches but the message is new.

Hence we require **collision resistance** of the hash function:

> **Definition (Collision‑resistant hash).**  A function \(H : \mathcal{X}' \to \mathcal{X}\) is collision‑resistant if no PPT adversary can find distinct \(M'_1, M'_2 \in \mathcal{X}'\) with \(H(M'_1)=H(M'_2)\) except with negligible probability.

Collision resistance is sufficient (and essentially necessary) for strong unforgeability of the composed MAC.  No other property (e.g., pre‑image resistance) is needed for the security proof, because the underlying PRF already guarantees that tags on *distinct* inputs to \(H\) are indistinguishable from random and unforgeable.

---

**Summary.**  The MAC for messages of type \(\mathcal{X}'\) is obtained by hashing the message with a collision‑resistant \(H\) and then applying the PRF‑based tag algorithm from part (a).  Collision resistance of \(H\) ensures that the strong‑unforgeability of the original PRF‑based MAC lifts unchanged to the new message space.
