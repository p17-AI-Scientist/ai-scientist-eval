# Problem 1 – Question D

## Nonce‑based MAC syntax
A *nonce‑based message authentication code* (MAC) is a triple of probabilistic polynomial‑time algorithms
\[\Pi = (\text{KGen},\;\text{Tag},\;\text{Vfy})\]
operating over the following public parameters:
* Security parameter \(k\) (the length of the secret key).
* Message space \(\mathcal{M}\) (any finite set, e.g. \(\{0,1\}^*\)).
* Nonce space \(\mathcal{N}\) (typically \(\{0,1\}^n\) for some \(n\ge 1\)).
* Tag space \(\mathcal{T}\) (the set of possible MAC tags).

### Algorithms
1. **Key generation** \(\text{KGen}(1^k)\):
   *Input*: security parameter \(k\).
   *Output*: a secret key \(K \in \{0,1\}^k\).
   The algorithm samples \(K\) uniformly at random.

2. **Tag generation** \(\text{Tag}_K(M,\,N)\):
   *Input*: secret key \(K\), a message \(M \in \mathcal{M}\), and a nonce \(N \in \mathcal{N}\).
   *Output*: a tag \(T \in \mathcal{T}\).
   The algorithm may be deterministic or randomized, but the *only* source of randomness that may change the output for a fixed \((M,N)\) is the secret key; the nonce \(N\) itself must be supplied by the caller and is required to be **fresh** (i.e. never used with the same key in a previous Tag call).

3. **Verification** \(\text{Vfy}_K(M,\,N,\,T)\):
   *Input*: secret key \(K\), a message \(M\), a nonce \(N\), and a tag \(T\).
   *Output*: a bit \(b \in \{0,1\}\) where \(b=1\) denotes *accept* and \(b=0\) denotes *reject*.
   The algorithm returns \(1\) iff \(T\) equals the tag that a correct Tag algorithm would output on the same inputs.

The public API therefore requires the caller to keep track of the nonce and guarantee that each nonce is used at most once with a given key.

---

## Correctness (functionality) requirement
The scheme must satisfy the *completeness* property:

> **Completeness.** For every security parameter \(k\), for every key \(K \leftarrow \text{KGen}(1^k)\), for every message \(M \in \mathcal{M}\) and every nonce \(N \in \mathcal{N}\),
> \[\text{Vfy}_K(M,N,\text{Tag}_K(M,N)) = 1.\]
>
>In other words, a tag computed by the honest Tag algorithm is always accepted by the verification algorithm.

If the Tag algorithm is deterministic, the equality is literal; if it is randomized the verifier must accept any tag that could have been produced by Tag with the same key, message and nonce.

---

## Security (strong unforgeability) requirement for a nonce‑based MAC
We work in the **SUF‑CMA with nonce freshness** game.

* **Setup.**  The challenger runs \(K \leftarrow \text{KGen}(1^k)\) and gives \(K\) to the adversary.
* **Tag queries.**  The adversary may adaptively request tags on any pair \((M_i,N_i)\).  The challenger must enforce that each queried nonce \(N_i\) is *fresh*: no previously queried pair may contain the same nonce with the same key.  The challenger returns \(T_i = \text{Tag}_K(M_i,N_i)\).
* **Forge attempt.**  After at most \(q\) queries, the adversary outputs a tuple \((M^*,N^*,T^*)\).
* **Winning condition.**  The adversary wins if **both** of the following hold:
  1. \(N^*\) was never used in any Tag query (freshness of the forged nonce), and
  2. \(\text{Vfy}_K(M^*,N^*,T^*) = 1\) (the tag is valid).
  The stronger *strong* version also allows the adversary to win when the nonce was used before but the tag is *different* from the one previously returned; this is captured by requiring that \((M^*,N^*,T^*)\) is not identical to any previously issued triple.

The **advantage** of an adversary \(\mathcal{A}\) is the probability that it wins the above game.  The scheme is **strongly unforgeable** if for every PPT adversary \(\mathcal{A}\) making at most \(q\) queries, the advantage is negligible in \(k\).

---

### Summary of the definition
A nonce‑based MAC consists of \((\text{KGen},\text{Tag},\text{Vfy})\) as described, obeys the completeness equation, and is secure if no feasible adversary can produce a fresh‑nonce valid tag that it has not already obtained from the Tag oracle.
