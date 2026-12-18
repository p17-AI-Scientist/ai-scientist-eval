**/app/answers/E.md**  

# Security notion for a nonce‑based MAC  

Let a **nonce‑based MAC** be a triple of PPT algorithms  

| Algorithm | Description |
|-----------|-------------|
| `KGen(1^λ) → K` | on security parameter `λ` outputs a secret key `K`. |
| `Tag_K(N,M) → τ` | on input a *public* nonce `N ∈ 𝒩` (chosen by the caller) and a message `M ∈ 𝓜`, outputs a tag `τ`. |
| `Vfy_K(N,M,τ) → {0,1}` | deterministic verifier; outputs `1` iff `τ` is a valid tag for `(N,M)` under key `K`. |

Correctness requires that for every `K ← KGen(1^λ)`, every nonce `N ∈ 𝒩` and every message `M ∈ 𝓜`  

\[
\Pr\big[ Vfy_K(N,M,\,Tag_K(N,M)) = 1 \big] = 1 .
\]

---

## 3‑step unforgeability game (nonce‑EUF‑CMA)

The security notion is **strong existential unforgeability under chosen‑message attacks with public nonces** (nonce‑EUF‑CMA).  
A PPT adversary `𝒜` interacts with a challenger as follows:

1. **Setup.**  
   The challenger runs `K ← KGen(1^λ)` and gives `𝒜` oracle access to `Tag_K(·,·)`.  
   The adversary may adaptively query the oracle on *any* pairs `(N_i , M_i)` it wishes, **with the only restriction that the same nonce may be reused** (the definition does *not* require nonces to be fresh; they are publicly chosen). The oracle returns `τ_i ← Tag_K(N_i,M_i)`.

2. **Forgery attempt.**  
   After a polynomial number of queries, `𝒜` outputs a triple `(N^*, M^*, τ^*)`.

3. **Winning condition.**  
   `𝒜` wins if **both** of the following hold:

   * **Validity:** `Vfy_K(N^*, M^*, τ^*) = 1`.  
   * **Freshness:** the pair `(N^*,M^*)` was never queried to the `Tag` oracle (i.e. for all `i` we have `¬(N_i = N^* ∧ M_i = M^*)`).  

   Note that `τ^*` may be equal to a tag that the adversary saw for the *same* nonce but a *different* message; this captures *strong* unforgeability.

The **advantage** of `𝒜` is  

\[
\operatorname{Adv}^{\text{nonce‑EUF‑CMA}}_{F,\lambda}(\mathcal A)
   := \Pr\big[ \text{𝒜 wins the above game} \big] .
\]

A MAC scheme is **secure** (nonce‑EUF‑CMA) if for every PPT adversary `𝒜` there exists a negligible function `negl(·)` such that  

\[
\operatorname{Adv}^{\text{nonce‑EUF‑CMA}}_{F,\lambda}(\mathcal A) \le \operatorname{negl}(\lambda).
\]

---

### Remarks  

* The game permits the adversary to reuse a nonce arbitrarily; security must hold even when the same nonce is used with many distinct messages.  
* The definition is a direct analogue of the classical **strong EUF‑CMA** notion, with the additional public parameter `N` that the adversary controls.  
* If the MAC algorithm requires the nonce to be **fresh** (i.e. never used before by the honest sender), the game can be restricted to queries where all `N_i` are distinct. In that variant the freshness condition in the winning condition is unchanged: the forged pair `(N^*,M^*)` must not have appeared among the oracle queries.  

This completes the definition of a suitable security notion for nonce‑based MAC schemes.
