**Answer for `/app/answers/D.2.md`**

---  

### Relationship between the security of textbook RSA and the integer‑factorisation problem  

Let  

* \(N=pq\) be the RSA modulus, where \(p\) and \(q\) are distinct large primes,  
* \((N,e)\) the public key, and  
* \(d\) the private key satisfying \(ed\equiv 1\pmod{\varphi(N)}\) with \(\varphi(N)=(p-1)(q-1)\).  

The textbook RSA encryption of a message \(M\in\{0,\dots ,N-1\}\) is  

\[
C \;=\; \operatorname{Enc}_{(N,e)}(M)=M^{e}\bmod N .
\]

The security of this scheme is tied to the **RSA problem**:

> **RSA problem.** Given \((N,e)\) and a ciphertext \(C\), compute an
>  \(e\)-th root of \(C\) modulo \(N\), i.e. find some \(M'\) such that  
>  \(M'^{\,e}\equiv C\pmod N\).

The RSA problem is *believed* to be computationally as hard as the **integer‑factorisation problem**:

> **Factorisation problem.** Given only \(N\), output its (non‑trivial) prime
>  factors \(p\) and \(q\).

The relationship is captured by two polynomial‑time reductions.

---

#### 1.  Factoring ⇒ Breaking RSA  

If an adversary can factor \(N\) it can trivially break the encryption scheme:

1. From the factorisation we compute \(\varphi(N)=(p-1)(q-1)\).  
2. Compute the private exponent \(d\equiv e^{-1}\pmod{\varphi(N)}\).  
3. Decrypt any ciphertext by \(M=C^{d}\bmod N\).

Hence, **any algorithm that solves the factorisation problem yields a
polynomial‑time algorithm that inverts RSA (and therefore defeats any
notion of IND‑CCA security).**  

Consequently, the security of textbook RSA **cannot be stronger** than the
hardness of factoring.

---

#### 2.  RSA inversion ⇒ Factoring (reduction)

Conversely, suppose there exists a probabilistic polynomial‑time (PPT)
adversary \(\mathcal{A}\) that, on input \((N,e,C)\), returns an
\(e\)-th root \(M'\) of \(C\) with non‑negligible success probability
\(\epsilon\).  Using \(\mathcal{A}\) we can factor \(N\) with comparable
probability.  The standard reduction works as follows.

```
Factoring‑From‑RSA‑Inverter(N, e):
    repeat poly(λ) times
        1. Pick a random x ∈ Z_N^* and compute C = x^e mod N.
        2. Run M' = 𝔄(N, e, C).
        3. If M' ≠ x then
               g = gcd(x−M', N)
               if 1 < g < N return g   // a non‑trivial factor
    return “failure”
```

*Correctness of the reduction.*  

* Because \(\mathcal{A}\) succeeds with probability \(\epsilon\),
  \(\Pr[M'^e \equiv C]\ge \epsilon\).  When it succeeds, \(M'\) is a legitimate
  \(e\)-th root of \(C = x^{e}\).  The equation  

  \[
  M'^{\,e}\equiv x^{e}\pmod N
  \]

  implies \((M' - x)\bigl(M'^{e-1}+M'^{e-2}x+\dots +x^{e-1}\bigr)\equiv 0\pmod N\).
  Since \(x\) was chosen uniformly from \(\mathbb Z_N^{*}\) and
  \(e\ge 2\), the two factors are unlikely to be both multiples of \(N\); 
  with probability at least \(1/2\) the first factor \(M'-x\) is a
  non‑trivial multiple of \(p\) or \(q\).  Computing 
  \(g=\gcd(M'-x,N)\) therefore yields a proper divisor of \(N\) with
  non‑negligible probability.

*Running time.* The algorithm makes a polynomial number of calls to
\(\mathcal{A}\) and each call is polynomial, so the whole reduction runs
in expected polynomial time.

Thus **any PPT adversary that inverts RSA on a non‑negligible fraction of
ciphertexts can be turned into a PPT factoriser of \(N\).**  

---

#### 3.  Consequences for IND‑CCA security  

* **IND‑CCA security** requires that no PPT adversary can distinguish
encryptions of chosen plaintexts even when it is allowed to query a
decryption oracle (except on the challenge ciphertext).  If an adversary
could break IND‑CCA for textbook RSA, it would in particular be able to
recover the underlying plaintext of a ciphertext, i.e. solve the RSA
inversion problem.  By the reduction above this would give a factoriser,
contradicting the assumed hardness of factoring.

* Conversely, if factoring were easy, an adversary could compute the
private key and trivially attain IND‑CCA advantage 1.  

Therefore the **IND‑CCA security of textbook RSA is at most as hard as
integer factorisation**; the prevailing security assumption in the RSA
literature is the **RSA assumption**—that factoring \(N\) is computationally
infeasible, which in turn is taken to imply that RSA inversion (and hence
any meaningful IND‑CCA security) is infeasible.

---

### Summary  

* Factoring \(N\) yields the private exponent \(d\) and immediately breaks
  RSA encryption.  
* An algorithm that can invert RSA on a noticeable fraction of ciphertexts
  can be transformed (via a standard reduction using random self‑reducibility
  and the Euclidean algorithm) into an algorithm that factors \(N\).  
* Consequently, the security of the textbook RSA scheme is **exactly
  equivalent (up to polynomial‑time reductions)** to the hardness of the
  integer‑factorisation problem.  Under the widely‑believed assumption that
  factoring large RSA moduli is infeasible, RSA encryption is believed to be
  secure; if factoring were easy, RSA would be completely broken.  

---  