**MAC construction using a hash function**

Let  

* \(F : \{0,1\}^{k}\times\mathcal{X}\rightarrow \mathcal{T}\) be a PRF, and  
* \(H : \mathcal{X}'\rightarrow \mathcal{X}\) be a hash function.

Define the MAC for messages in \(\mathcal{X}'\) as follows.

| Algorithm | Description |
|-----------|-------------|
| **Key generation** \(\text{KeyGen}()\) | Choose a random key \(K\in\{0,1\}^{k}\) and output \(K\). |
| **Tag** \(\text{Tag}(K,M')\) | Compute \(x = H(M')\in\mathcal{X}\) and output \(\tau = F(K,x)\). |
| **Verify** \(\text{Ver}(K,M',\tau)\) | Compute \(x = H(M')\); accept iff \(\tau = F(K,x)\). |

Thus the tag for a message \(M'\in\mathcal{X}'\) is simply the PRF output on the hash of the message.

---

### Required property of the hash function

For the resulting scheme to be **strongly unforgeable**, the hash function \(H\) must be **collision‑resistant** (i.e. it is computationally infeasible to find distinct messages \(M_{1}',M_{2}'\in\mathcal{X}'\) such that \(H(M_{1}') = H(M_{2}')\)).  

*Why collision resistance is needed.*  
A strong‑unforgeability attack can succeed in two ways:

1. **New‑message forgery.** The adversary outputs a fresh message \(M^{*'}\) together with a tag \(\tau^{*}\) that verifies. Because the underlying PRF‑based MAC on \(\mathcal{X}\) is strongly unforgeable, this would break the PRF security unless the adversary has already seen a tag for the same hash value \(H(M^{*'})\).

2. **Existing‑message, new‑tag forgery.** Since the tag algorithm is deterministic, the only way to produce a *different* valid tag for a previously queried message \(M'\) is to find another message \(M^{\dagger'}\neq M'\) with the same hash value, i.e. a collision \(H(M') = H(M^{\dagger'})\). If such a collision can be found, the adversary can replay the tag belonging to \(M'\) as a valid tag for the new message \(M^{\dagger'}\).

Therefore, if \(H\) is collision‑resistant, the second type of forgery is infeasible, and any successful forgery must break the PRF security of \(F\). Consequently the composed scheme inherits strong unforgeability from the PRF construction.

---

**Summary.**  

*Construction:*  \(\displaystyle \text{Tag}(K,M') = F\bigl(K, H(M')\bigr).\)  
*Required hash property:*  **Collision resistance** (or an equivalent second‑preimage resistance guarantee) on \(H\). With this property and the PRF security of \(F\), the composed MAC is strongly unforgeable for messages in \(\mathcal{X}'.\)
