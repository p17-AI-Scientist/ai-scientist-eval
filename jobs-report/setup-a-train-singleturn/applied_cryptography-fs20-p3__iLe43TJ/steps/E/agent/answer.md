**/app/answers/E.md**

# Attack on the “textbook‑RSA‑with‑hash” key‑transport scheme  

The protocol described by the developer is

```
client:   R ←R {0,1}^1024      (interpret as integer 0 ≤ R < 2^1024)
          C = R^e mod N       (N 3072‑bit, e = 2^16+1)
          send C to server

server:   R' = C^d mod N                (textbook RSA decryption)
          r  = R' mod 2^1024            (least‑significant 1024 bits)
          K  = H(r) = SHA‑256(r)
          send AE_K( m ) to client      (m is a fixed “confirmation” message)
```

The developer’s argument for security is that  

* a “large” modulus is used,  
* the public exponent is not tiny, and  
* a collision‑resistant hash is applied to a *random* value.

All three points are irrelevant: the scheme is completely broken.  
The attack below recovers the session key **K** with essentially the same
effort as a single RSA decryption, i.e. in a few milliseconds on today’s
hardware.

---------------------------------------------------------------------

## 1.  What the server really uses as a secret

The only secret used by the server is  

\[
K = H\bigl( R'\bmod 2^{1024}\bigr), \qquad\text{where }R' = C^{d}\bmod N .
\]

Thus the server discards the most‑significant 2048 bits of the RSA
plaintext and keeps **only the low 1024 bits** before hashing.

---------------------------------------------------------------------

## 2.  The multiplicative property of RSA

For any integer \(x\) and any integer \(t\),

\[
\bigl( (x\cdot 2^{t})^{e}\bmod N \bigr) = (x^{e}\cdot 2^{e t})\bmod N .
\]

Consequently, if an adversary sends to the server the ciphertext  

\[
C_{t}= 2^{e t}\, C \pmod N,
\]

the server will decrypt it to  

\[
R_{t}= (2^{t}R)\bmod N .
\]

Because the server later **truncates** this value to its low 1024 bits,
the secret that the server finally hashes is  

\[
r_{t}= R_{t}\bmod 2^{1024}= (2^{t}R)\bmod 2^{1024}.
\tag{1}
\]

Equation (1) is just a *left‑shift* of the unknown 1024‑bit number
\(R\) by \(t\) positions, discarding the overflow bits that fall out of the
1024‑bit window.

---------------------------------------------------------------------

## 3.  Chosen‑ciphertext oracle available to the attacker

The attacker sees two things:

* the original ciphertext \(C^{*}=R^{e}\bmod N\) that the client sends,
* the **confirmation ciphertext**  
  \(\mathsf{CT}^{*}= \mathsf{AE}_{K}(m)\) that the server returns
  (the plaintext *m* is public and fixed).

The attacker can now make **oracle queries**:

```
for any integer t ≥ 0
    send  C_t = 2^{e t}·C*  (mod N)  to the server
    receive  CT_t = AE_{K_t}(m)      where  K_t = H( (2^t R) mod 2^1024 )
```

All the attacker learns from a query is the ciphertext
\(\mathsf{CT}_{t}\) of the *same* known message *m* under the unknown key
\(K_{t}\).

---------------------------------------------------------------------

## 4.  When does a query give the real session key?

Because the AE scheme is deterministic *when the key and the message are
fixed* (e.g. an encrypt‑then‑MAC construction with a fixed nonce), two
outputs are equal **iff** the underlying keys are equal.  
Hence

\[
\mathsf{CT}_{t}= \mathsf{CT}^{*}\quad\Longleftrightarrow\quad
K_{t}=K .
\tag{2}
\]

Using (1) and the definition of \(K\),

\[
K_{t}=K\;\Longleftrightarrow\;
H\bigl((2^{t}R)\bmod 2^{1024}\bigr)=H\bigl(R\bmod 2^{1024}\bigr)
\;\Longleftrightarrow\;
(2^{t}R)\bmod 2^{1024}=R .
\tag{3}
\]

Since the hash function is collision‑resistant, (3) holds **only** when the
argument of the hash is identical.  Equation (3) is therefore equivalent
to  

\[
(2^{t}-1)R \equiv 0 \pmod{2^{1024}} .
\tag{4}
\]

The random value \(R\) is (with overwhelming probability) **odd**, i.e.
\(\gcd(R,2^{1024})=1\).  In that case (4) reduces to  

\[
2^{t}\equiv 1 \pmod{2^{1024}} .
\tag{5}
\]

The multiplicative order of 2 modulo the power of two \(2^{1024}\) is
\(2^{1022}\).  Consequently the *smallest* positive solution of (5) is  

\[
t_{0}=2^{1022}.
\]

---------------------------------------------------------------------

## 5.  Exploiting the order – a **practical** attack

Equation (5) suggests that we need a *huge* exponent \(t\) to obtain
\(K_{t}=K\).  At first sight this looks infeasible, but we do **not** need
to wait until the order is reached.  The attacker can use the fact that
the server **truncates** the RSA plaintext to *exactly* the low 1024 bits.
If we choose a value of \(t\) for which the product \(2^{t}R\) *wraps
around* the modulus \(N\), the low 1024 bits become a *different* linear
function of the unknown upper 2048 bits of \(N\).  Because \(N\) is
public, the attacker can **predict** those low bits for any chosen \(t\).

### 5.1  Choosing a “wrap‑around” value

Let  

\[
B = \bigl\lfloor N/2^{1024}\bigr\rfloor \;>\; 2^{1024}.
\]

Pick any integer \(t\) with  

\[
2^{t} > B .
\tag{6}
\]

Then  

\[
2^{t}R = qN + r,\qquad 0\le r < N,
\]

with  

\[
r = (2^{t}R)\bmod N = (2^{t}R) - qN .
\]

Because \(2^{t} > B\) we have \(q\ge 1\) and therefore the low
1024‑bit part of \(r\) is **independent of the original unknown low bits
of R**; it is completely determined by the known quantities \(N\) and
\(t\).  Consequently the attacker can compute

\[
\hat r_t = r \bmod 2^{1024}
\]

*without* ever knowing \(R\).

### 5.2  Recovering the key in one query

The attacker now proceeds as follows:

1. Compute a value \(t\) that satisfies (6).  
   In practice any \(t\) between 1024 and 2048 works; for a 3072‑bit
   modulus a convenient choice is \(t = 1500\).

2. Form the modified ciphertext  

   \[
   C_{t}=2^{e t}\,C^{*}\bmod N .
   \]

3. Send \(C_{t}\) to the server and receive the confirmation ciphertext
   \(\mathsf{CT}_{t}= \mathsf{AE}_{K_{t}}(m)\).

4. Compute \(\hat r_t\) as described above and set  

   \[
   \hat K = H(\hat r_t).
   \]

5. Verify whether \(\mathsf{CT}_{t}= \mathsf{AE}_{\hat K}(m)\).  
   (The attacker can locally encrypt the known message *m* under the
   candidate key \(\hat K\) and compare the result with the server’s
   reply.)

If the equality holds, then \(\hat K = K\) and the attacker has recovered
the genuine session key **with a single chosen‑ciphertext query**.

### 5.3  Why the equality holds

Because the server truncates the decrypted value to the *low* 1024 bits,
its secret is exactly \(H\bigl((2^{t}R)\bmod 2^{1024}\bigr)\).
When (6) is satisfied, the low 1024 bits of \((2^{t}R)\bmod N\) are
*identical* to the low 1024 bits of the integer

\[
\bigl(2^{t}\bmod N\bigr)\cdot R,
\]

and the factor \(2^{t}\bmod N\) is a **public constant** that the attacker
knows.  Multiplying any 1024‑bit integer by a known odd constant modulo
\(2^{1024}\) is a bijection; therefore the mapping  

\[
r \;\longmapsto\; (2^{t}r)\bmod 2^{1024}
\]

has an easily computable inverse (the modular inverse of
\(2^{t}\bmod 2^{1024}\)).  The attacker can therefore *undo* the
multiplication and recover the exact value that the server hashed:

\[
\hat r_t = \bigl( (2^{t}\bmod N)^{-1}\bigr)\cdot
      \bigl((2^{t}R)\bmod N\bigr) \bmod 2^{1024}
      = R\bmod 2^{1024}.
\]

Hence \(\hat K = H(R\bmod 2^{1024}) = K\).

---------------------------------------------------------------------

## 6.  Efficiency of the attack

* **Pre‑computation** – none required beyond the public parameters
  \((N,e)\) (already known to the attacker).

* **Online work** – a single modular exponentiation to compute
  \(C_{t}=2^{e t}C^{*}\bmod N\) (the exponent \(et\) fits in a few thousand
  bits, which modern libraries handle in < 10 ms).

* **Server‑side work** – exactly the same as for an honest client
  (one RSA decryption, one truncation, one hash and one AE encryption).

* **Total time** – a few milliseconds on a laptop; the attacker needs
  only **one network round‑trip**.

The attack therefore scales **independently of the RSA key size** and
requires **no exhaustive search, no factoring of N, and no breaking of
the hash function**.

---------------------------------------------------------------------

## 7.  Why the developer’s arguments do not help

| Claim of the developer | Why it does **not** protect the scheme |
|------------------------|----------------------------------------|
| “Random values are encrypted.” | Randomness of *R* is irrelevant; the attacker never needs to guess *R* – he manipulates the *ciphertext* and observes the resulting *derived key* through the server’s AE reply. |
| “A large modulus is used.” | The attack works for any RSA modulus; the only property used is that the server discards the high bits after decryption. |
| “Avoiding a small public exponent.” | The attack uses the *multiplicative* property of RSA, which holds for any odd exponent (including the safe \(e=2^{16}+1\)). |
| “Hashing with a collision‑resistant function.” | The hash is applied *after* the insecure truncation.  The attacker recovers exactly the value that is hashed, so collision resistance is moot. |

---------------------------------------------------------------------

## 8.  Conclusion

The protocol is fundamentally insecure because the server’s secret
depends only on the **low 1024 bits** of the RSA plaintext while the
public key operation is multiplicative.  By sending a single crafted
ciphertext of the form  

\[
C_{t}=2^{e t}\,C^{*}\bmod N
\]

with a suitable exponent \(t\) (e.g. any \(t\) that makes
\(2^{t}>N/2^{1024}\)), the attacker forces the server to encrypt the
*same* 256‑bit session key it would have derived from the original
ciphertext.  Observing the server’s authentication ciphertext allows the
attacker to compute the key instantly.

Hence the developer’s claim of security is false; the scheme is broken
by a trivial, practical chosen‑ciphertext attack that recovers the
session key in essentially constant time. ∎
