# Problem 1 – Question G

## Setting
* **PRF part** – the tag originally should have been `F(K₁,N) + H(K₂,M)` (addition in the group `𝒯`).
* **Implemented (wrong) tag** – the developer concatenates the two values:
  ```
  Tag(N,M) =  F(K₁,N) ‖ Hₓpoly(K₂, M)
  ```
  where `‖` denotes bit‑wise (or byte‑wise) concatenation.
* **Verification** – the verifier simply splits the received string into the first `|𝒯|` bits and the remaining bits and checks equality of each component with the recomputed values.

Because the two components are *independent* after concatenation, an attacker can treat the PRF part and the DUHF part separately.  The PRF part is still a pseudorandom function, but the DUHF part is now exposed: the attacker receives the *exact* value of `Hₓpoly(K₂,·)` for any message it asks the oracle to tag.

## The DUHF `Hₓpoly`
For a field `𝔽` and a message vector `a = (a₁,…,a_v) ∈ 𝔽^v` the hash is
\[
H_{\text{xpoly}}(K, a) = K^{v+1} + a_1 K^{v} + a_2 K^{v-1} + \dots + a_v K.
\]
Let us write this as
\[
H_{\text{xpoly}}(K, a) = K^{v+1} + \sum_{i=1}^{v} a_i K^{v+1-i}.
\]
For a *fixed* secret key `K` the function is a degree‑`(v+1)` polynomial in `K` whose coefficients are (affine) functions of the message components.

## Attack outline (two oracle queries suffice)
1. **Choose a nonce** `N₀` (any value) and two *distinct* messages
   \(M^{(1)} = (a^{(1)}_1,\dots,a^{(1)}_v)\) and
   \(M^{(2)} = (a^{(2)}_1,\dots,a^{(2)}_v)\).
   The attacker queries the Tag oracle on the two pairs `(N₀,M^{(1)})` and `(N₀,M^{(2)})`.
2. **Parse the responses.**  Each response consists of two parts:
   * `F₁ = F(K₁,N₀)` – the same value in both replies because the nonce is identical.
   * `H₁ = H_{\text{xpoly}}(K₂, M^{(1)})` and `H₂ = H_{\text{xpoly}}(K₂, M^{(2)})` – the two *different* DUHF outputs.
   The attacker easily isolates `H₁` and `H₂` by cutting the concatenated string at the known length of the PRF output.
3. **Eliminate the unknown `F` value.**  Subtract the two tags (or just the two DUHF parts) to obtain
   \[
   Δ = H₁ - H₂ = \bigl(K^{v+1} + \sum_{i} a^{(1)}_i K^{v+1-i}\bigr) - \bigl(K^{v+1} + \sum_{i} a^{(2)}_i K^{v+1-i}\bigr)
   = \sum_{i=1}^{v} (a^{(1)}_i - a^{(2)}_i)\, K^{v+1-i}.
   \]
   The constant term `K^{v+1}` cancels, leaving a *pure* degree‑`v` polynomial in `K` whose coefficients are *known* numbers (the differences of the two message vectors).
4. **Recover the secret key `K₂`.**  The attacker now knows the value `Δ` and the polynomial
   \[
   P(K) = \sum_{i=1}^{v} c_i K^{v+1-i}, \quad c_i = a^{(1)}_i - a^{(2)}_i.
   \]
   Solving the equation `P(K) = Δ` over the field `𝔽` yields the secret `K₂`.  Since the degree is at most `v`, this can be done in polynomial time (e.g., by factoring, Berlekamp's algorithm, or simply trying all field elements when `|𝔽|` is not astronomically large – the attack is *easy* compared with the security claim of the MAC).
5. **Forge tags for arbitrary messages.**  Once `K₂` is known the attacker can compute
   \[
   H_{\text{xpoly}}(K₂, M)\quad\text{for any } M\in𝔽^{v}.
   \]
   To produce a tag for a *new* message `M*` under the *same* nonce `N₀` the attacker re‑uses the previously observed PRF part `F₁ = F(K₁,N₀)`.  The forged tag is
   \[
   T^{*} = F₁ \;‖\; H_{\text{xpoly}}(K₂, M^{*}).
   \]
   The verifier, when given `(N₀, M*, T*)`, recomputes `F(K₁,N₀)` (obtaining the same `F₁`) and `H_{\text{xpoly}}(K₂,M*)` (which the attacker now knows), and therefore accepts the forged tag.

   If the attacker wishes to forge a tag for a *different* nonce `N'`, the same trick works by first requesting a tag for `N'` with any message (say `M^{(1)}`) to learn `F(K₁,N')`; the DUHF part is irrelevant for that purpose.

## Why the scheme breaks
* The concatenation leaks the raw DUHF output for every queried message.
* With only two queries (same nonce, distinct messages) the attacker can eliminate the PRF term and obtain a polynomial equation that uniquely determines the secret key `K₂` of the DUHF.
* Knowing `K₂` gives the attacker the ability to compute the DUHF value for **any** message, and the PRF part can be copied from an existing tag for the same nonce, yielding a valid tag for a *new* message.
* This violates strong unforgeability: the adversary produces a fresh‑message tag that verifies, having made only two oracle queries.

Hence the mis‑implementation completely destroys the security guarantee of the Carter‑Wegman construction.
