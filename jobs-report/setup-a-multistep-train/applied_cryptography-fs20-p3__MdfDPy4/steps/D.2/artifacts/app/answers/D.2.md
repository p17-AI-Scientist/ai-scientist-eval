# Problem D – Question D.2  

## How the security of textbook RSA is linked to the integer‑factorisation problem  

### 1.  What it means to “break’’ the scheme  

For textbook RSA the natural security goal is **semantic security** (or IND‑CPA/IND‑CCA).  Formally, an adversary \(\mathcal{A}\) breaks the scheme if it can, with non‑negligible advantage, recover the plaintext \(M\) from a given ciphertext  

\[
C = M^{e}\bmod N,
\]

or, equivalently, compute the private exponent \(d\) from the public key \((N,e)\).

We denote this computational problem as the **RSA problem**:

\[
\text{RSA}_N(e) : \text{ given } (N,e,C),\; \text{output } M \text{ such that } C\equiv M^{e}\pmod N .
\]

### 2.  Reduction from factorisation to RSA  

Suppose we possess an oracle \(\mathcal{F}\) that, on input \(N\), outputs the prime factorisation \(N=pq\) (or any non‑trivial factor of \(N\)).  Using \(\mathcal{F}\) we can efficiently compute the private key and therefore decrypt any ciphertext:

1. Run \(\mathcal{F}(N)\) to obtain \(p\) and \(q\).  
2. Compute \(\phi(N)=(p-1)(q-1)\).  
3. Compute the modular inverse \(d = e^{-1}\bmod \phi(N)\) (via the extended Euclidean algorithm).  
4. Decrypt any ciphertext by \(M = C^{d}\bmod N\).

All steps run in time polynomial in \(\log N\).  Consequently, **if integer factorisation is easy, then RSA is easy**.  Formally we have a **polynomial‑time many‑to‑one reduction**

\[
\text{Factoring } \leq_{\text{P}} \text{ RSA}.
\]

Thus the *hardness* of factoring \(N\) is a *sufficient* condition for the hardness of the RSA problem.

### 3.  Converse direction – is RSA as hard as factoring?  

The reverse reduction (RSA \(\leq_{\text{P}}\) Factoring) is *not* known.  There exist algorithms that solve the RSA problem without explicitly factoring \(N\) (e.g. the *oracle* model of the “RSA problem’’ may be easier than factoring in some artificial constructions), but no polynomial‑time reduction from RSA to factoring is known in the standard model.  Consequently:

- **Factoring \(\Rightarrow\) breaking RSA** (proved above).  
- **Breaking RSA \(\Rightarrow\) factoring** – *unproven*; it is an open problem whether the two problems are computationally equivalent.

In practice, the best known generic attacks on textbook RSA are precisely factorisation algorithms (e.g. the General Number Field Sieve).  No attack substantially faster than the best factoring algorithm is known for the RSA problem, which is why the community *conjectures* that the RSA problem is computationally equivalent to integer factorisation for appropriately chosen parameters (large, random, safe primes).

### 4.  Security statement  

Hence the security of textbook RSA **relies on** the conjectured hardness of the integer‑factorisation problem:

\[
\boxed{\text{If } N=pq \text{ is a product of two large random primes, then any PPT adversary that can break RSA would also be able to factor } N.}
\]

More precisely, under the widely‑used **RSA‑Factoring Assumption**:

> *Given a modulus \(N\) (product of two unknown primes) and a public exponent \(e\) that is coprime to \(\phi(N)\), no probabilistic polynomial‑time algorithm can compute the corresponding private exponent \(d\) (or decrypt a random ciphertext) with non‑negligible probability.*

Because a polynomial‑time factorisation algorithm would immediately yield \(d\), the assumption that factoring is hard is the **foundation** upon which the presumed confidentiality of textbook RSA rests.  

---  

**Summary**

- Factoring \(N\) → we can compute \(\phi(N)\) → compute \(d\) → decrypt ⇒ factoring is a *sufficient* condition for breaking RSA.  
- No known reduction in the opposite direction; security of RSA is therefore *conjecturally* equivalent to the difficulty of factoring.  
- Consequently, the textbook RSA scheme is considered secure only as long as integer factorisation of a suitably sized modulus remains infeasible for polynomial‑time adversaries.
