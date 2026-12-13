# Answer to Problem 1 (D)

## Syntax of a nonce‑based MAC scheme
A **nonce‑based message authentication code (MAC)** is a triple of PPT algorithms

```
KGen   : 1^λ → (K)                     // key generation
Tag    : K × N × M → T                // tagging (nonce, message) → tag
Vfy    : K × N × M × T → {0,1}        // verification predicate
```
where
* `λ` is the security parameter,
* `K ∈ 𝒦` is a secret key drawn from the keyspace `𝒦`,
* `N` is the nonce space (e.g. `{0,1}^n` for some fixed length `n`),
* `M` is the message space (any finite set, often `{0,1}^*`),
* `T` is the tag space (typically a fixed‑length string, e.g. `{0,1}^t`).

The algorithms are required to satisfy the following **syntactic constraints**:
1. `KGen(1^λ)` outputs a key `K` uniformly at random from `𝒦`.
2. `Tag(K, N, M)` is deterministic given the three inputs; it may be implemented as a PRF/PRP evaluated on the pair `(N‖M)` or as `F(K, N‖M)` where `F` is a PRF.
3. `Vfy(K, N, M, T)` returns `1` (accept) iff `T = Tag(K, N, M)` and returns `0` otherwise.  In other words, `Vfy` must be the exact inverse of `Tag` on the honest pair of inputs.

The **nonce requirement** is that, for a fixed key `K`, any two distinct executions of `Tag` must use **different nonces**:
```
∀ (N₁,M₁) ≠ (N₂,M₂) : N₁ ≠ N₂   (or at least (N₁,M₁) ≠ (N₂,M₂) whenever N₁ = N₂)
```
In practice the security model enforces that an adversary never sees two tags generated with the same nonce under the same key.  This can be achieved by a counter, a timestamp, or a fresh random value of sufficient size.

---

## Correctness (functionality) requirement
A nonce‑based MAC scheme is **correct** if any honest user who generates a tag with `Tag` and then verifies it with `Vfy` always accepts. Formally, for every security parameter `λ`, for every key `K ← KGen(1^λ)`, for every nonce `N ∈ N`, and for every message `M ∈ M`:

```
Pr[ Vfy(K, N, M, Tag(K, N, M)) = 1 ] = 1.
```
The probability is taken over the randomness of `KGen` (and any internal randomness of `Tag` if it is not deterministic).  This is the **functional correctness** condition.

---

## Security (strong unforgeability) – brief statement
Although the prompt only asks for syntax and correctness, the usual security notion for a nonce‑based MAC is **strong unforgeability under chosen‑message attacks with nonce freshness**.  Informally, for any PPT adversary `A` that obtains polynomially many tags `(N_i, M_i, T_i)` where all nonces `N_i` are distinct, the probability that `A` outputs a new pair `(N^*, M^*, T^*)` such that `Vfy(K, N^*, M^*, T^*) = 1` and `(N^*, M^*)` was never queried is negligible.

---

**Summary** – A nonce‑based MAC is defined by the three algorithms `KGen`, `Tag`, and `Vfy`.  The syntax mandates a unique nonce per tagging operation and that verification checks equality with the generated tag.  Correctness guarantees that an honestly generated tag always verifies successfully.  These definitions provide the foundation for the security reductions proved in the earlier parts of the exam.
