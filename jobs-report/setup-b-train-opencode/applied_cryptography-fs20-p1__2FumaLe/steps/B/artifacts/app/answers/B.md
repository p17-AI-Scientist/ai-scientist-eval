# Problem 1 – Question B

**Construction.**
Let \(H : \mathcal{X}' \to \mathcal{X}\) be a hash function and let \(F : \{0,1\}^k \times \mathcal{X} \to \mathcal{T}\) be the PRF used in part (a).  Define a MAC scheme \(\Pi' = (\text{KeyGen}',\text{Tag}',\text{Ver}')\) for messages drawn from \(\mathcal{X}'\) as follows:

* \(\text{KeyGen}'(1^k)\) runs the original \(\text{KeyGen}\) and outputs a secret key \(K\in\{0,1\}^k\).
* \(\text{Tag}'_K(M') \:=\; F\bigl(K,\,H(M')\bigr)\) for any \(M'\in\mathcal{X}'\).
* \(\text{Ver}'_K(M',T)\) outputs \(1\) iff \(T = F(K, H(M'))\).

In words, we first hash the message into the domain \(\mathcal{X}\) of the PRF and then apply the same PRF‑based tag algorithm as in part (a).

**Required property of \(H\).**
The resulting MAC is strongly unforgeable provided that \(H\) is **collision‑resistant** (i.e., it is infeasible for any PPT adversary to find distinct \(M_1',M_2'\in\mathcal{X}'\) such that \(H(M_1') = H(M_2')\)).

*Why collision‑resistance is needed.*
If an adversary could produce a collision \(M_1'\neq M_2'\) with \(H(M_1') = H(M_2')\), it could query the Tag oracle on one message (say \(M_1'\)) and obtain the tag \(T = F(K,H(M_1'))\).  Because the hash values coincide, the same tag would be a valid tag for \(M_2'\), giving a strong forgery without breaking the underlying PRF.  Hence, to prevent this attack we must assume that finding such collisions is computationally hard.

With a collision‑resistant \(H\) and the PRF security of \(F\) proved in part (a), the composed scheme inherits strong unforgeability.
