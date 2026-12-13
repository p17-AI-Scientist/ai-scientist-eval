# Problem 3 – Question C (2 points)

### Why a deterministic encryption algorithm cannot be IND‑CCA secure

Assume a public‑key encryption scheme `Π = (KGen, Enc, Dec)` where the encryption algorithm `Enc(pk,·)` is **deterministic**: for a fixed public key `pk` and a message `m` there is exactly one ciphertext `c = Enc(pk,m)`.

#### 1. Breaking IND‑CCA with a trivial adversary
Consider the standard IND‑CCA game. After receiving the public key `pk` the adversary proceeds as follows:
1. It chooses two distinct messages `m₀ , m₁` of equal length and sends them to the challenger.
2. The challenger returns the challenge ciphertext `c* = Enc(pk, m_b)` for a secret bit `b`.
3. Because `Enc` is deterministic, the adversary can locally compute `c₀ = Enc(pk, m₀)` and `c₁ = Enc(pk, m₁)` (the encryption algorithm is public).  It then simply compares `c*` with `c₀` and `c₁`:
   - If `c* = c₀` output `b' = 0`.
   - If `c* = c₁` output `b' = 1`.
   - Otherwise it aborts (this situation never occurs because `c*` must equal one of the two).

Since the encryption is deterministic, `c*` is **exactly** the encryption of the chosen message, and the comparison succeeds with probability 1.  Hence the adversary’s advantage is
\[
\mathrm{Adv}^{\mathrm{IND\mbox{-}CCA}}_{Π}(𝔄) = |1 - 1/2| = 1/2,
\]
which is non‑negligible.  Therefore the scheme cannot satisfy the IND‑CCA definition (which requires the advantage to be negligible for all polynomial‑time adversaries).

#### 2. Connection with chosen‑ciphertext attacks
Even if the adversary were not allowed to encrypt messages itself, the deterministic nature still leaks equality of ciphertexts.  An attacker that observes two ciphertexts can immediately tell whether the underlying plaintexts are equal, violating the indistinguishability requirement.  Moreover, in the IND‑CCA game the adversary has access to a decryption oracle; with deterministic encryption it can submit any freshly‑crafted ciphertext (including encryptions of chosen messages) to the oracle and directly learn the corresponding plaintext, trivialising the game.

#### 3. Formal conclusion
A PKE scheme whose encryption algorithm is deterministic fails to provide *semantic security* (IND‑CPA) and consequently cannot be IND‑CCA secure, because an efficient adversary can always distinguish the encryption of two chosen messages with overwhelming probability.  Hence randomness (or at least non‑deterministic padding) in `Enc` is a necessary condition for CCA security.
