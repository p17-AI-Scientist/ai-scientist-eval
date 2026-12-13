# Problem 1 – Question E

## Security notion for a nonce‑based MAC
We define **strong unforgeability under a chosen‑message and chosen‑nonce (SUF‑CMA‑N) experiment**.  The definition is a direct analogue of the usual SUF‑CMA game, but the adversary is also allowed to request a fresh nonce for each tagging query.

---

### Experiment `Exp^nuf-cma_N_𝒜(λ)`
1. **Key generation** – The challenger runs `(K,st) ← KGen(1^λ)` and gives `K` (or keeps it secret) to the environment.
2. **Tag oracle** – The adversary `𝒜` may adaptively invoke a tagging oracle `TagOracle`.  A query consists of a pair `(M, N)` where `M ∈ 𝓜` and `N ∈ 𝓝_λ`.  The oracle checks that `N` has not been used in any previous query (freshness).  If the check fails, the oracle aborts (or returns ⊥).  Otherwise it returns a tag `T ← Tag_K(M,N,st)` and updates the internal state `st`.
3. **Forgery output** – After at most `q` queries the adversary outputs a triple `(M^*, N^*, T^*)`.
4. **Winning condition** – `𝒜` wins iff
   - `Verify_K(M^*, N^*, T^*) = 1`, and
   - the pair `(M^*, N^*)` was **never** supplied to the Tag oracle (i.e., the forged tag is new).  The nonce `N^*` may be fresh or may coincide with a previously used nonce **only** if the associated message is different; in that case the pair `(M^*, N^*)` is still new, satisfying the strong‑unforgeability requirement.

The **advantage** of `𝒜` is
\[\operatorname{Adv}^{\text{SUF‑CMA‑N}}_{\mathsf{MAC}}(𝒜) \;=\; \Pr[\text{𝒜 wins } Exp^{nuf\!\!\! -\!cma}_N(𝒜,\lambda)].\]

---

### Discussion of the definition
* **Freshness of nonces** – The oracle enforces that each query is accompanied by a *new* nonce.  This models the typical usage where a protocol generates a per‑message nonce (counter or random) and never re‑uses it.
* **Strong unforgeability** – The adversary must produce a *new* `(message, nonce)` pair.  Producing a previously‑seen tag for a previously‑seen pair does **not** count as a win, even if the adversary changes the order of queries.
* **Comparison with standard MAC** – If the nonce space is a singleton (i.e., no nonce), the experiment collapses to the usual SUF‑CMA definition.  Hence `SUF‑CMA‑N` is a strict generalisation.
* **Computational assumption** – The definition is purely game‑theoretic; a scheme is said to be secure if for every PPT adversary `𝒜` the advantage is negligible in the security parameter `λ`.

---

## Formal statement of security
A nonce‑based MAC `𝔐 = (KGen, Tag, Vfy)` **satisfies SUF‑CMA‑N security** if for every probabilistic polynomial‑time adversary `𝒜` there exists a negligible function `negl(·)` such that
\[\operatorname{Adv}^{\text{SUF‑CMA‑N}}_{𝔐}(𝒜,\lambda) \leq \text{negl}(\lambda)\]
for all sufficiently large security parameters `λ`.

This captures the intuition that, even when an attacker can obtain arbitrarily many valid tags on messages of his choice together with fresh nonces, he cannot produce a fresh valid tag on a new `(message, nonce)` pair.

---

**Hence the appropriate security notion for nonce‑based MAC schemes is strong unforgeability under chosen‑message and chosen‑nonce attacks (SUF‑CMA‑N).**
