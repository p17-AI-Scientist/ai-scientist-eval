# Problem 1 – Question B

**Construction.**
Let \(H:\mathcal{X}'\to\mathcal{X}\) be a hash function and let \(F:\{0,1\}^k\times\mathcal{X}\to\mathcal{T}\) be the PRF from part (a). Define the MAC for messages \(M'\in\mathcal{X}'\) as:

- **Key generation:** choose \(K\gets\{0,1\}^k\).
- **Tag generation:** output \(\text{Tag}(K,M') = F(K, H(M'))\).
- **Verification:** accept \((M',\tau)\) iff \(\tau = F(K, H(M'))\).

**Required property of \(H\).**
To obtain strong unforgeability we need that an adversary cannot find two distinct messages with the same hash value; otherwise a tag for one would be a valid tag for the other. Therefore we require \(H\) to be **collision‑resistant** (a CRHF). If \(H\) were only pre‑image resistant but allowed easy collisions, the MAC would be breakable.

Thus the combination of a collision‑resistant hash \(H\) and the PRF‑based MAC yields a strongly unforgeable MAC for the larger message space \(\mathcal{X}'\).