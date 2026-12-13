# Problem D – RSA Encryption

## Question D.2 (2 points)

### Security of textbook RSA and the integer‑factorisation problem

The textbook RSA encryption scheme consists of a public key \((N,e)\) and a private key \(d\) where \(N = p q\) is the product of two unknown, large, secret primes.  The private exponent satisfies
\[
    e d \equiv 1 \pmod{\varphi(N)}\quad\text{with}\quad \varphi(N) = (p-1)(q-1).
\]
The security claim is that **recovering the plaintext from a ciphertext without the secret key is computationally as hard as factoring \(N\)**.  The precise relationship can be stated in two directions.

---

### 1. Factoring ⇒ breaking RSA (easy direction)

If an adversary can factor \(N\) into its prime components \(p\) and \(q\), then it can compute \(\varphi(N) = (p-1)(q-1)\) and subsequently the secret exponent \(d\) as the modular inverse of \(e\) modulo \(\varphi(N)\):
\[
    d = e^{-1} \bmod \varphi(N).
\]
Having \(d\) allows the adversary to decrypt any ciphertext \(C\) by computing \(C^{d}\bmod N\).  Thus a polynomial‑time factorisation algorithm immediately yields a polynomial‑time decryption algorithm, i.e. the RSA scheme would be insecure.

---

### 2. Breaking RSA ⇒ factoring (hard direction)

The converse is not known to hold in full generality, but the best known reductions show that **any algorithm that can invert the RSA function on a non‑negligible fraction of inputs can be turned into a factorisation algorithm** with comparable runtime.

A standard reduction (the *RSA‑inversion to factoring* reduction) works as follows for a given modulus \(N\) and public exponent \(e\):
1. Assume there exists a PPT algorithm \(\mathcal{A}\) that, given a random ciphertext \(C = M^{e}\bmod N\), outputs the corresponding plaintext \(M\) with probability at least \(\epsilon\) (where \(\epsilon\) is non‑negligible).
2. Pick a random integer \(x \in \mathbb{Z}_N^{*}\) and compute \(C' = x^{e}\bmod N\).
3. Feed \(C'\) to \(\mathcal{A}\).  With probability \(\epsilon\) the algorithm returns \(M' = x\).
4. With the recovered \(x\) we can compute a non‑trivial greatest common divisor:
   \[ g = \gcd(x - M', N). \]
   If \(x \neq M'\) (which occurs when \(\mathcal{A}\) fails), the gcd reveals a factor of \(N\) with probability related to \(\epsilon\).  Repeating the process a polynomial number of times amplifies the success probability to overwhelming.

More formally, **if RSA is not one‑way** (i.e., there exists an efficient algorithm that inverts the RSA permutation on a noticeable fraction of inputs), then we can construct a polynomial‑time algorithm that factors \(N\) with comparable success probability.  This reduction is the basis of the widely‑accepted assumption that *RSA hardness* is **at least as hard as integer factorisation**.

---

### 3. Cryptographic implication

Because of the reduction above, the prevailing security assumption for RSA is:
> *The RSA function \(f_{N,e}(M)=M^{e}\bmod N\) is a one‑way permutation whenever the modulus \(N\) is the product of two large, unknown primes.*

Consequently, the **security of textbook RSA is tied to the difficulty of factoring**.  If a breakthrough algorithm were discovered that could factor integers of the size used for RSA (e.g., 2048‑bit numbers) in polynomial time, the RSA scheme would become entirely insecure.  Conversely, as long as factoring remains computationally infeasible for the chosen key size, the RSA encryption scheme is believed to be secure against any adversary that does not have access to the factorisation of \(N\).

---

### 4. Caveats

* The reduction works for **random‑oracle‑free** textbook RSA where the plaintext space is the full set \(\mathbb{Z}_N^{*}\).  In practice, RSA is usually padded (OAEP, PKCS#1 v2.2) to thwart attacks that exploit deterministic structure.
* The exact equivalence is *not* known: there could exist an algorithm that breaks RSA without fully factoring \(N\) (e.g., using partial information or special‑case attacks).  Nevertheless, no such algorithm is known, and the best known attacks on RSA ultimately reduce to factoring.

**In summary:** The security of textbook RSA rests on the hardness of integer factorisation: factoring directly yields the secret key, and an efficient inverter for RSA can be transformed into a factorisation algorithm.  Therefore, the difficulty of factoring large semiprimes underpins the confidence we have in RSA’s confidentiality.
