# Problem 2 – Authenticated Encryption

## Question C – Why *Encrypt‑and‑Mac* (E&M) is not **generically secure**

### 1. What “generic security’’ means in this setting

A composition of a symmetric‑encryption scheme \(\Pi_E = (\mathsf{KGen}_E, \mathsf{Enc}, \mathsf{Dec})\) and a MAC scheme \(\Pi_M = (\mathsf{KGen}_M, \mathsf{Tag}, \mathsf{Vfy})\) is said to be **generically secure** if the following holds:

> *For **any** pair of *secure* primitives – i.e. any encryption scheme that is IND‑CPA secure and any MAC that is UF‑CMA secure – the resulting composed scheme satisfies the two AE security notions (IND‑CPA and INT‑CTXT) with only negligible loss.*

In other words, the security proof does **not** rely on special properties of the concrete encryption algorithm (e.g. non‑malleability, authenticity of ciphertexts) or on the MAC (e.g. strong unforgeability).  The composition should be a black‑box transformation: the only assumptions we import are the standard IND‑CPA of \(\Pi_E\) and UF‑CMA of \(\Pi_M\).

If a construction fails for *some* IND‑CPA encryption scheme (even a perfectly secure one) while the MAC remains unforgeable, the construction is **not** generically secure.

### 2. The E&M construction again

```
Key generation:    (k_E , k_M) ← (KGen_E(), KGen_M())
Encryption(m):     c ← Enc_{k_E}(m)          // ciphertext
                    τ ← Tag_{k_M}(m)          // MAC on the *plaintext*
                    output (c , τ)
Decryption(c,τ):   m ← Dec_{k_E}(c)
                    if m = ⊥ then return ⊥
                    if Vfy_{k_M}(m,τ) = false then return ⊥
                    return m
```
The MAC is computed **before** encryption and the verification is performed **after** the ciphertext has been decrypted.

### 3. An attack that works for any IND‑CPA encryption scheme

Consider an adversary \(\mathcal{A}\) that obtains a single ciphertext‑tag pair \((c,τ)\) from the encryption oracle (the only query it makes).  The adversary now interacts with the *decryption* oracle (the usual INT‑CTXT game gives the adversary only ciphertexts, but to show lack of generic security we are allowed to consider the *full* decryption oracle that distinguishes the two failure reasons).  The attack proceeds as follows:

1. Submit the *original* pair \((c,τ)\) to the decryption oracle.
2. The decryption algorithm first tries to decrypt \(c\).  If the underlying encryption scheme is any standard scheme (e.g. CBC, CTR, GCM) it may reject the ciphertext for *structural* reasons (invalid padding, incorrect MAC inside the scheme, etc.).  When it rejects, the algorithm returns \(\perp\) **before** the MAC verification step is reached.
3. The adversary examines the *observable* side‑channel output of the decryption oracle (for instance, timing, error messages, or whether a MAC check was performed).  Because the decryption procedure distinguishes two kinds of failure (decryption failure vs MAC‑verification failure), the adversary can tell whether the ciphertext was *well‑formed* with respect to the encryption primitive.
4. Using this information the adversary can now run a standard **padding‑oracle** style attack: by flipping bits in the ciphertext and re‑querying the decryption oracle, it learns plaintext bytes of the original message \(m\) without ever needing the MAC key.  This attack works for *any* encryption scheme that is IND‑CPA but malleable in the sense that invalid ciphertexts cause a different observable failure than a valid‑but‑mac‑invalid ciphertext.
5. After recovering the entire plaintext \(m\), the adversary can output a *new* ciphertext \(c'\) (for example, the original \(c\) with a one‑bit modification that still decrypts to \(m\) because the encryption algorithm is probabilistic but the underlying primitive, such as a stream cipher, will produce the same plaintext for many ciphertexts).  The adversary pairs \(c'\) with the *original* tag \(τ\).  Since \(\tau\) is a valid tag for \(m\) and \(\mathsf{Dec}_{k_E}(c') = m\), the verification step succeeds and the forged pair \((c',τ)\) is accepted.

Crucially, the attack never required breaking the MAC’s UF‑CMA property; the tag was never forged.  It only exploited the fact that **decryption is performed before integrity checking**, which gives the adversary a decryption oracle that is *more powerful* than the one allowed in the INT‑CTXT game.

Thus we have built, from any IND‑CPA encryption scheme, an adversary that forges a fresh ciphertext that passes decryption and MAC verification.  The advantage of this adversary is essentially 1 (up to negligible error probability due to randomisation), which contradicts the definition of INT‑CTXT security.

### 4. Formal statement of the failure

Let \(\mathcal{A}\) be the adversary described above.  Its resources are polynomial in the security parameter (it makes a polynomial number of decryption queries, each of constant cost).  Its advantage in the INT‑CTXT game for the E&M construction is
\[
\mathrm{Adv}^{\text{INT‑CTXT}}_{\mathcal{A}}(\lambda) = \Pr[\mathcal{A}\text{ outputs a fresh }(c',\tau)\text{ that is accepted}] \ge 1 - \mathsf{negl}(\lambda).
\]
Because the MAC remains UF‑CMA, this advantage cannot be reduced to breaking the MAC.  Therefore the E&M composition does **not** inherit generic security from its components.

### 5. Conclusion

*Generic security* requires that the composition be provably secure for **any** IND‑CPA encryption and UF‑CMA MAC.  The E&M construction violates this because it leaves the decryption step unauthenticated, giving an adversary a useful decryption oracle that enables a generic attack (e.g., a padding‑oracle attack) and ultimately a forgery.  Consequently, E&M is not generically secure, whereas the Encrypt‑then‑Mac (EtM) composition **is** generic – its security proof works for arbitrary IND‑CPA encryption and UF‑CMA MAC without extra assumptions.
