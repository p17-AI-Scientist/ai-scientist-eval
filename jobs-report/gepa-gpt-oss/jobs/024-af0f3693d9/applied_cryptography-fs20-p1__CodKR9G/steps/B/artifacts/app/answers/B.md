# Problem 1 – Question B

**Construction.**
Let \(F : \{0,1\}^k \times \mathcal{X} \to \mathcal{T}\) be the PRF‑based MAC from part (a) and let \(H : \mathcal{X}' \to \mathcal{X}\) be a hash function.
Define the MAC on messages \(M \in \mathcal{X}'\) as follows:

* **KeyGen** – as before, output a random \(K \in \{0,1\}^k\).
* **Tag** – on input \(M \in \mathcal{X}'\) compute the tag
  \[\tau = \text{Tag}_K(M) \;:=\; F\bigl(K,\; H(M)\bigr).
* **Vrfy** – on input \((M,\tau)\) output 1 iff
  \[\tau = F\bigl(K,\; H(M)\bigr)\] 
  and 0 otherwise.

In words, we first hash the original message into the domain \(\mathcal{X}\) of the PRF, then apply the PRF‑based MAC to the hash value.

---

**Required property of \(H\).**
To preserve strong unforgeability we must prevent an adversary from finding two *distinct* messages \(M_1 \neq M_2\) such that \(H(M_1)=H(M_2)\).  If such a collision existed, the adversary could query a tag on one of the messages and reuse the same tag as a valid forgery on the other, violating strong unforgeability.
Therefore we require \(H\) to be **collision‑resistant** (i.e., computationally infeasible for any PPT adversary to output a pair \((M_1,M_2)\) with \(M_1\neq M_2\) and \(H(M_1)=H(M_2)\)).  Collision resistance is sufficient; a weaker property such as mere second‑preimage resistance would not rule out the adversary deliberately crafting a new message that collides with a previously queried hash.

---

Thus, the MAC for messages in \(\mathcal{X}'\) is obtained by hashing the message with a collision‑resistant hash \(H\) and then applying the PRF‑based tag.  The resulting scheme inherits strong unforgeability from the PRF security of \(F\) together with the collision resistance of \(H\).