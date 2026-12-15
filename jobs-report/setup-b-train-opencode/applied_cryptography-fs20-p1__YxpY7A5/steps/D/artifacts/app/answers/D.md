# Problem 1 – Question D

## Syntax of a nonce‑based MAC
A **nonce‑based MAC scheme** \(\Pi = (\text{KGen},\text{Tag},\text{Vfy})\) consists of three probabilistic (or deterministic) algorithms.

| Algorithm | Input | Output | Description |
|-----------|-------|--------|-------------|
| **KGen**  | Security parameter \(1^\lambda\) | Secret key \(K \in \mathcal{K}\) | Generates a uniformly random key for the underlying PRF/hash/MAC primitive. |
| **Tag**   | Key \(K\), message \(M \in \mathcal{M}\), nonce \(N \in \mathcal{N}\) | Tag \(T \in \mathcal{T}\) | Deterministically computes a tag that authenticates the *pair* \((M,N)\) under key \(K\).  The algorithm may be defined as a composition, e.g. \(T = F(K, H(N\|M))\) or \(T = F(K, N\|M)\). |
| **Vfy**   | Key \(K\), message \(M\), nonce \(N\), tag \(T\) | Bit \(b \in \{0,1\}\) | Returns \(1\) (accept) iff \(T\) is a valid tag for \((M,N)\) under \(K\); otherwise returns \(0\). |

The **nonce space** \(\mathcal{N}\) is a set of values that must be *fresh* for each invocation of **Tag** with the same key.  Freshness is a requirement of the protocol using the MAC; the algorithms themselves do not enforce it, but security proofs assume that two distinct Tag calls never receive the same nonce under the same key.

## Correctness property
A nonce‑based MAC is **correct** if every honestly generated tag is always accepted by the verification algorithm.  Formally, for all security parameters \(\lambda\), for all keys \(K \leftarrow \text{KGen}(1^\lambda)\), for all messages \(M \in \mathcal{M}\) and for all nonces \(N \in \mathcal{N}\):

\[
\text{Vfy}\bigl(K, M, N, \text{Tag}(K, M, N)\bigr) \;=\; 1.
\]

Equivalently, the verification algorithm must be *sound* with respect to the tagging algorithm:
\[
\forall K, M, N, T:\; \text{Vfy}(K,M,N,T)=1 \Longleftrightarrow T = \text{Tag}(K,M,N).
\]

When the scheme is instantiated with a PRF (or a collision‑resistant hash) the above equality holds by construction, because the tag is a deterministic function of \((K, N, M)\) and Vfy simply recomputes that function.

---

### Remarks on the nonce requirement
* **Uniqueness:** The security definition for a nonce‑based MAC (e.g., strong unforgeability) is stated under the assumption that the adversary never re‑uses a nonce it has previously supplied to the Tag oracle.  If a nonce repeats, the scheme may become insecure (e.g., tags clash, replay attacks become possible).
* **Optional unpredictability:** Some constructions (e.g., GCM) also demand that the nonce be unpredictable to an adaptive adversary; in such cases the nonce generator must be a pseudorandom function or a true random source.

The syntax and correctness definition above capture the essential structure required for a nonce‑based MAC in a cryptographic exam setting.
